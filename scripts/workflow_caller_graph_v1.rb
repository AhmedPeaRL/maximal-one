#!/usr/bin/env ruby
# frozen_string_literal: true

require "json"
require "yaml"
require "date"
require "pathname"
require "digest"
require "open3"
require "find"
require "fileutils"

SCHEMA = "HCM_WORKFLOW_CALLER_GRAPH_V1"
STATUSES = %w[RESOLVED UNRESOLVED DYNAMIC UNSUPPORTED].freeze
WORKFLOW_GLOBS = %w[.yml .yaml].freeze
EXCLUDED_DIRS = %w[.git node_modules vendor .venv venv].freeze

def git(root, *args)
  out, err, status = Open3.capture3("git", "-C", root, *args)
  raise "git #{args.join(' ')} failed: #{err.strip}" unless status.success?
  out.strip
end

def sha256(path)
  Digest::SHA256.file(path).hexdigest
end

def rel(root, path)
  Pathname.new(path).relative_path_from(Pathname.new(root)).to_s.tr("\\", "/")
end

def normalize_yaml(value)
  case value
  when Hash
    value.each_with_object({}) do |(key, child), out|
      normalized_key = key == true ? "on" : key
      out[normalized_key] = normalize_yaml(child)
    end
  when Array
    value.map { |child| normalize_yaml(child) }
  else
    value
  end
end

def parse_yaml(path)
  raw = File.read(path, encoding: "UTF-8")
  parsed = YAML.safe_load(raw, permitted_classes: [Date, Time], aliases: true)
  { "status" => "PARSED", "data" => normalize_yaml(parsed || {}) }
rescue StandardError => e
  { "status" => "PARSE_FAILED", "error" => "#{e.class}: #{e.message}" }
end

def all_metadata_files(root)
  found = []
  Find.find(root) do |path|
    next if path == root
    if File.directory?(path)
      if EXCLUDED_DIRS.include?(File.basename(path))
        Find.prune
      else
        next
      end
    end
    next unless File.file?(path)
    next unless %w[action.yml action.yaml].include?(File.basename(path))
    found << path
  end
  found.sort
end

def workflow_files(root)
  dir = File.join(root, ".github", "workflows")
  return [] unless Dir.exist?(dir)
  Dir.glob(File.join(dir, "*")).select do |p|
    File.file?(p) && WORKFLOW_GLOBS.include?(File.extname(p))
  end.sort
end

def status_edge(from:, to:, kind:, status:, reason:, line: nil, detail: nil)
  {
    "from" => from, "to" => to, "kind" => kind, "status" => status,
    "reason" => reason, "line" => line, "detail" => detail
  }
end

def locate_local_target(root, from_file, target)
  clean = target.to_s.sub(%r{\A\./}, "")
  base = File.expand_path(clean, root)
  root_abs = File.expand_path(root)
  return ["UNSUPPORTED", nil, "PATH_ESCAPES_REPOSITORY"] unless base == root_abs || base.start_with?(root_abs + File::SEPARATOR)
  return ["RESOLVED", rel(root, base), "LOCAL_FILE_EXISTS"] if File.file?(base)
  ["UNRESOLVED", nil, "LOCAL_TARGET_NOT_FOUND"]
end

def extract_script_targets(root, from_file, command)
  results = []
  # Explicit interpreter invocations and direct shell script invocations only.
  command.to_s.scan(/(?:^|[\s;&|])(?:bash|sh|python(?:3(?:\.\d+)?)?|node|ruby)\s+["']?([A-Za-z0-9_\.\/-]+\.(?:sh|bash|py|js|mjs|cjs))["']?/).each do |m|
    results << m[0]
  end
  command.to_s.scan(/(?:^|[\s;&|])(["']?\.{1,2}\/[A-Za-z0-9_\.\/-]+\.(?:sh|bash)["']?)/).each do |m|
    results << m[0].delete('"\'')
  end
  results.uniq.map do |target|
    status, resolved, reason = locate_local_target(root, from_file, target)
    kind = File.extname(target).downcase
    category = %w[.sh .bash].include?(kind) ? "SHELL_SCRIPT_TARGET" :
      (%w[.py].include?(kind) ? "PYTHON_SOURCE_LINK" : "JAVASCRIPT_SOURCE_LINK")
    status_edge(from: rel(root, from_file), to: resolved || target, kind: category,
                status: status, reason: reason, detail: "extracted_from_run")
  end
end

def declaration_edges(root, file, parsed)
  edges = []
  data = parsed["data"]
  unless data.is_a?(Hash)
    return [status_edge(from: rel(root, file), to: nil, kind: "WORKFLOW_DOCUMENT",
                        status: "UNSUPPORTED", reason: "YAML_ROOT_NOT_MAPPING")]
  end

  on_value = data["on"]
  triggers = on_value.is_a?(Hash) ? on_value.keys.map(&:to_s) : Array(on_value).map(&:to_s)
  %w[workflow_call workflow_dispatch].each do |trigger|
    if triggers.include?(trigger)
      edges << status_edge(from: rel(root, file), to: trigger, kind: "TRIGGER_DECLARATION",
                           status: "RESOLVED", reason: "DECLARED_IN_WORKFLOW")
    end
  end

  jobs = data["jobs"].is_a?(Hash) ? data["jobs"] : {}
  jobs.each do |job_id, job|
    next unless job.is_a?(Hash)
    # Reusable workflows are declared with jobs.<id>.uses (not steps[].uses).
    job_uses = job["uses"]
    if job_uses
      if job_uses.to_s.include?("${{")
        edges << status_edge(from: rel(root, file), to: job_uses.to_s, kind: "REUSABLE_WORKFLOW_CALL",
                             status: "DYNAMIC", reason: "EXPRESSION_REFERENCE", detail: "job=#{job_id}")
      elsif job_uses.to_s.start_with?("./.github/workflows/")
        target = job_uses.to_s.split("@", 2).first
        target_abs = File.expand_path(target, root)
        exists = File.file?(target_abs)
        edges << status_edge(from: rel(root, file), to: exists ? rel(root, target_abs) : target,
                             kind: "REUSABLE_WORKFLOW_CALL", status: exists ? "RESOLVED" : "UNRESOLVED",
                             reason: exists ? "LOCAL_REUSABLE_WORKFLOW_EXISTS" : "LOCAL_REUSABLE_WORKFLOW_NOT_FOUND",
                             detail: "job=#{job_id}")
      else
        edges << status_edge(from: rel(root, file), to: job_uses.to_s, kind: "EXTERNAL_REUSABLE_WORKFLOW",
                             status: "UNSUPPORTED", reason: "EXTERNAL_REFERENCE_NOT_FETCHED", detail: "job=#{job_id}")
      end
    end
    steps = job["steps"].is_a?(Array) ? job["steps"] : []
    steps.each_with_index do |step, index|
      next unless step.is_a?(Hash)
      uses = step["uses"]
      if uses
        if uses.to_s.include?("${{")
          edges << status_edge(from: rel(root, file), to: uses.to_s, kind: "ACTION_OR_WORKFLOW_CALL",
                               status: "DYNAMIC", reason: "EXPRESSION_REFERENCE",
                               detail: "job=#{job_id};step=#{index}")
        elsif uses.to_s.start_with?("./")
          target = uses.to_s.split("@", 2).first
          target_abs = File.expand_path(target, root)
          if target.start_with?("./.github/workflows/")
            if File.file?(target_abs)
              edges << status_edge(from: rel(root, file), to: rel(root, target_abs),
                                   kind: "REUSABLE_WORKFLOW_CALL", status: "RESOLVED",
                                   reason: "LOCAL_REUSABLE_WORKFLOW_EXISTS",
                                   detail: "job=#{job_id};step=#{index}")
            else
              edges << status_edge(from: rel(root, file), to: target,
                                   kind: "REUSABLE_WORKFLOW_CALL", status: "UNRESOLVED",
                                   reason: "LOCAL_REUSABLE_WORKFLOW_NOT_FOUND",
                                   detail: "job=#{job_id};step=#{index}")
            end
          else
            action_file = %w[action.yml action.yaml].map { |n| File.join(target_abs, n) }.find { |p| File.file?(p) }
            if action_file
              edges << status_edge(from: rel(root, file), to: rel(root, action_file),
                                   kind: "COMPOSITE_OR_LOCAL_ACTION", status: "RESOLVED",
                                   reason: "LOCAL_ACTION_METADATA_EXISTS",
                                   detail: "job=#{job_id};step=#{index}")
            else
              edges << status_edge(from: rel(root, file), to: target,
                                   kind: "COMPOSITE_OR_LOCAL_ACTION", status: "UNRESOLVED",
                                   reason: "LOCAL_ACTION_METADATA_NOT_FOUND",
                                   detail: "job=#{job_id};step=#{index}")
            end
          end
        else
          # External actions and reusable workflows are intentionally not fetched.
          kind = uses.to_s.include?(".github/workflows/") ? "EXTERNAL_REUSABLE_WORKFLOW" : "EXTERNAL_ACTION"
          edges << status_edge(from: rel(root, file), to: uses.to_s, kind: kind,
                               status: "UNSUPPORTED", reason: "EXTERNAL_REFERENCE_NOT_FETCHED",
                               detail: "job=#{job_id};step=#{index}")
        end
      end
      if step["run"]
        edges.concat(extract_script_targets(root, file, step["run"]))
      end
    end
  end
  edges
end

def action_edges(root, file, parsed)
  data = parsed["data"]
  return [] unless data.is_a?(Hash)
  return [] unless data["runs"].is_a?(Hash)
  runs = data["runs"]
  edges = []
  if runs["using"].to_s == "composite"
    Array(runs["steps"]).each_with_index do |step, index|
      next unless step.is_a?(Hash)
      uses = step["uses"]
      if uses
        if uses.to_s.start_with?("./")
          target = uses.to_s.split("@", 2).first
          target_abs = File.expand_path(target, root)
          metadata = %w[action.yml action.yaml].map { |n| File.join(target_abs, n) }.find { |p| File.file?(p) }
          edges << status_edge(from: rel(root, file), to: metadata ? rel(root, metadata) : target,
                               kind: "COMPOSITE_ACTION_CALL",
                               status: metadata ? "RESOLVED" : "UNRESOLVED",
                               reason: metadata ? "NESTED_LOCAL_ACTION_EXISTS" : "NESTED_LOCAL_ACTION_NOT_FOUND",
                               detail: "step=#{index}")
        else
          edges << status_edge(from: rel(root, file), to: uses.to_s, kind: "EXTERNAL_ACTION",
                               status: "UNSUPPORTED", reason: "EXTERNAL_REFERENCE_NOT_FETCHED",
                               detail: "step=#{index}")
        end
      end
      edges.concat(extract_script_targets(root, file, step["run"])) if step["run"]
    end
  end
  edges
end

def build_report(root:, expected_commit: nil)
  root = File.expand_path(root)
  commit = git(root, "rev-parse", "HEAD")
  if expected_commit && commit != expected_commit
    raise "Commit mismatch: expected #{expected_commit}, got #{commit}"
  end

  files = (workflow_files(root) + all_metadata_files(root)).uniq.sort
  edges = []
  documents = []
  files.each do |file|
    parsed = parse_yaml(file)
    documents << {
      "path" => rel(root, file),
      "sha256" => sha256(file),
      "document_type" => File.basename(file).start_with?("action.") ? "ACTION_METADATA" : "WORKFLOW",
      "parse_status" => parsed["status"],
      "parse_error" => parsed["error"]
    }
    if parsed["status"] != "PARSED"
      edges << status_edge(from: rel(root, file), to: nil, kind: "YAML_DOCUMENT",
                           status: "UNSUPPORTED", reason: "YAML_PARSE_FAILED",
                           detail: parsed["error"])
      next
    end
    if File.basename(file).start_with?("action.")
      edges.concat(action_edges(root, file, parsed))
    else
      edges.concat(declaration_edges(root, file, parsed))
    end
  end

  counts = STATUSES.to_h { |s| [s, edges.count { |e| e["status"] == s }] }
  issues = edges.select { |e| e["status"] != "RESOLVED" }
  {
    "schema" => SCHEMA,
    "repository" => "AhmedPeaRL/maximal-one",
    "source_commit" => commit,
    "scope" => {
      "workflow_files_scanned" => workflow_files(root).length,
      "action_metadata_files_scanned" => all_metadata_files(root).length,
      "documents" => documents.length,
      "runtime_execution_performed" => false,
      "external_references_fetched" => false,
      "network_requests_performed_by_scanner" => false
    },
    "documents" => documents,
    "edges" => edges,
    "edge_count" => edges.length,
    "status_counts" => counts,
    "issues" => issues,
    "limitations" => [
      "Static YAML inventory only; does not execute workflows or actions.",
      "External action and reusable-workflow references are not fetched or pinned by this scanner.",
      "Shell parsing is heuristic and only extracts explicit interpreter/script path patterns.",
      "Expressions and matrix-generated targets remain DYNAMIC or UNSUPPORTED unless statically grounded.",
      "A source link or workflow declaration does not prove invocation, reachability, deployment, authentication, or authorization."
    ],
    "scanner_sha256" => sha256(__FILE__)
  }
end

if $PROGRAM_NAME == __FILE__
  root = Dir.pwd
  expected = nil
  output = "artifacts/workflow_caller_graph_v1.json"
  ARGV.each_with_index do |arg, i|
    expected = ARGV[i + 1] if arg == "--expected-commit"
    output = ARGV[i + 1] if arg == "--json-out"
  end
  report = build_report(root: root, expected_commit: expected)
  FileUtils.mkdir_p(File.dirname(output))
  File.write(output, JSON.pretty_generate(report) + "\n")
  puts JSON.pretty_generate({
    source_commit: report["source_commit"],
    workflow_files_scanned: report["scope"]["workflow_files_scanned"],
    action_metadata_files_scanned: report["scope"]["action_metadata_files_scanned"],
    edge_count: report["edge_count"],
    status_counts: report["status_counts"],
    issues: report["issues"].length
  })
end
