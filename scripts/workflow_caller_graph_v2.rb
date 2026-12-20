#!/usr/bin/env ruby
# frozen_string_literal: true

require "json"
require "yaml"
require "date"
require "time"
require "pathname"
require "digest"
require "open3"
require "find"
require "fileutils"
require "shellwords"

SCHEMA = "HCM_WORKFLOW_CALLER_GRAPH_V2"
STATUSES = %w[RESOLVED UNRESOLVED DYNAMIC UNSUPPORTED].freeze
EXCLUDED_DIRS = %w[.git node_modules vendor .venv venv].freeze
SCRIPT_EXTENSIONS = %w[.sh .bash .py .js .mjs .cjs .rb].freeze
INTERPRETERS = /\A(?:python(?:3(?:\.\d+)?)?|pypy(?:3)?|node|ruby|bash|sh)\z/

# GitHub Actions YAML commonly parses the key `on` as boolean true under YAML 1.1.
def normalize_yaml(value)
  case value
  when Hash
    value.each_with_object({}) do |(key, child), out|
      out[key == true ? "on" : key] = normalize_yaml(child)
    end
  when Array
    value.map { |child| normalize_yaml(child) }
  else
    value
  end
end

def git(root, *args)
  out, err, status = Open3.capture3("git", "-C", root, *args)
  raise "git #{args.join(' ')} failed: #{err.strip}" unless status.success?
  out.strip
end

def rel(root, path)
  Pathname.new(path).relative_path_from(Pathname.new(root)).to_s.tr("\\", "/")
end

def sha256(path)
  Digest::SHA256.file(path).hexdigest
end

def parse_yaml(path)
  parsed = YAML.safe_load(File.read(path, encoding: "UTF-8"), permitted_classes: [Date, Time], aliases: true)
  { "status" => "PARSED", "data" => normalize_yaml(parsed || {}) }
rescue StandardError => e
  { "status" => "PARSE_FAILED", "error" => "#{e.class}: #{e.message}" }
end

def workflow_files(root)
  dir = File.join(root, ".github", "workflows")
  return [] unless Dir.exist?(dir)
  Dir.glob(File.join(dir, "*")).select { |p| File.file?(p) && %w[.yml .yaml].include?(File.extname(p)) }.sort
end

def action_files(root)
  found = []
  Find.find(root) do |path|
    next if path == root
    if File.directory?(path)
      EXCLUDED_DIRS.include?(File.basename(path)) ? Find.prune : next
    end
    found << path if File.file?(path) && %w[action.yml action.yaml].include?(File.basename(path))
  end
  found.sort
end

def edge(from:, to:, kind:, status:, reason:, detail: nil, line: nil)
  { "from" => from, "to" => to, "kind" => kind, "status" => status,
    "reason" => reason, "detail" => detail, "line" => line }
end

def safe_repo_path(root, cwd, target)
  return ["DYNAMIC", nil, "DYNAMIC_SCRIPT_PATH"] if target.to_s.match?(/\$\{|\$[A-Za-z_]|`/)
  candidate = File.expand_path(target.to_s, cwd)
  root_abs = File.expand_path(root)
  return ["UNSUPPORTED", nil, "PATH_ESCAPES_REPOSITORY"] unless candidate == root_abs || candidate.start_with?(root_abs + File::SEPARATOR)
  return ["RESOLVED", rel(root, candidate), "LOCAL_FILE_EXISTS"] if File.file?(candidate)
  ["UNRESOLVED", rel(root, candidate), "LOCAL_TARGET_NOT_FOUND"]
end

def split_shell_segments(line)
  Shellwords.shellsplit(line).slice_before { |token| %w[&& || ; |].include?(token) }.flat_map do |segment|
    segment.reject { |token| %w[&& || ; |].include?(token) }
  end
rescue ArgumentError
  []
end

def command_segments(line)
  tokens = Shellwords.shellsplit(line)
  segments = [[]]
  tokens.each do |token|
    if %w[&& || ; |].include?(token)
      segments << []
    else
      segments.last << token
    end
  end
  segments
rescue ArgumentError
  []
end

def command_and_script(tokens)
  return nil if tokens.empty?
  tokens = tokens.dup
  tokens.shift while tokens.first&.match?(/\A[A-Za-z_][A-Za-z0-9_]*=.*/)
  tokens.shift while tokens.first == "env"
  return nil if tokens.empty?
  command = File.basename(tokens[0])
  if command.match?(INTERPRETERS)
    args = tokens.drop(1)
    args.shift while args.first&.start_with?("-")
    target = args.find { |arg| SCRIPT_EXTENSIONS.include?(File.extname(arg)) }
    return [command, target] if target
  elsif SCRIPT_EXTENSIONS.include?(File.extname(tokens[0])) && (tokens[0].start_with?("./", "../") || tokens[0].include?("/"))
    return ["direct", tokens[0]]
  end
  nil
end

def workspace_root_expression?(value)
  normalized = value.to_s.strip
  normalized.match?(/\A\$\{\{\s*github\.workspace\s*\}\}\z/) ||
    %w[$GITHUB_WORKSPACE ${GITHUB_WORKSPACE}].include?(normalized)
end

def python_unittest_discovery(tokens)
  return nil unless tokens.length >= 4
  return nil unless File.basename(tokens[0].to_s).match?(/\Apython(?:3(?:\.\d+)?)?\z/)
  return nil unless tokens[1, 3] == ["-m", "unittest", "discover"]

  start_dir = "."
  pattern = "test*.py"
  tokens.each_with_index do |token, index|
    next unless %w[-s --start-directory -p --pattern].include?(token)

    value = tokens[index + 1]
    next unless value

    if %w[-s --start-directory].include?(token)
      start_dir = value
    else
      pattern = value
    end
  end
  [start_dir, pattern]
end

def unittest_discovery_edge(root, from, cwd, dynamic_cwd, start_dir, pattern, detail, line)
  if dynamic_cwd
    return edge(from: from, to: start_dir, kind: "PYTHON_TEST_DISCOVERY",
                status: "DYNAMIC", reason: "WORKING_DIRECTORY_NOT_STATIC",
                detail: "#{detail};pattern=#{pattern}", line: line)
  end

  candidate = File.expand_path(start_dir, cwd)
  root_abs = File.expand_path(root)
  unless candidate == root_abs || candidate.start_with?(root_abs + File::SEPARATOR)
    return edge(from: from, to: start_dir, kind: "PYTHON_TEST_DISCOVERY",
                status: "UNSUPPORTED", reason: "PATH_ESCAPES_REPOSITORY",
                detail: "#{detail};pattern=#{pattern}", line: line)
  end

  unless pattern == File.basename(pattern) && !pattern.include?("..")
    return edge(from: from, to: rel(root, candidate), kind: "PYTHON_TEST_DISCOVERY",
                status: "UNSUPPORTED", reason: "UNSUPPORTED_TEST_DISCOVERY_PATTERN",
                detail: "#{detail};pattern=#{pattern}", line: line)
  end

  unless Dir.exist?(candidate)
    return edge(from: from, to: rel(root, candidate), kind: "PYTHON_TEST_DISCOVERY",
                status: "UNRESOLVED", reason: "TEST_DISCOVERY_DIRECTORY_NOT_FOUND",
                detail: "#{detail};pattern=#{pattern}", line: line)
  end

  matches = Dir.glob(File.join(candidate, pattern)).select { |path| File.file?(path) }
  status = matches.empty? ? "UNRESOLVED" : "RESOLVED"
  reason = matches.empty? ? "UNITTEST_DISCOVERY_NO_MATCHING_FILES" : "UNITTEST_DISCOVERY_MATCHES_FILES"
  edge(from: from, to: rel(root, candidate), kind: "PYTHON_TEST_DISCOVERY",
       status: status, reason: reason,
       detail: "#{detail};pattern=#{pattern};matches=#{matches.length}", line: line)
end

def logical_shell_lines(text)
  lines = []
  buffer = +""

  text.to_s.each_line do |raw|
    part = raw.chomp
    if buffer.empty?
      buffer = part
    else
      buffer << " " << part.lstrip
    end

    if buffer.rstrip.end_with?("\\")
      buffer = buffer.rstrip.sub(/\\\z/, " ")
    else
      lines << buffer
      buffer = +""
    end
  end

  lines << buffer unless buffer.empty?
  lines
end
    
def scan_run_block(root, from, run_text, initial_cwd, detail_prefix)
  edges = []
  cwd = initial_cwd
  dynamic_cwd = false
  logical_shell_lines(run_text).each_with_index(1) do |raw, line_no|
    line = raw.strip
    next if line.empty? || line.start_with?("#")
    command_segments(line).each do |tokens|
      next if tokens.empty?
      # Track literal `cd` commands within the same run block.
      first = tokens[0] == "env" ? tokens[1] : tokens[0]
      if File.basename(first.to_s) == "cd"
        dest = tokens[1] == "--" ? tokens[2] : tokens[1]
        if workspace_root_expression?(dest)
          cwd = File.expand_path(root)
          dynamic_cwd = false
        elsif dest.nil? || dest == "-" || dest.match?(/\$|\$\{|`/)
          dynamic_cwd = true
        else
          root_abs = File.expand_path(root)
          if Pathname.new(dest).absolute?
            candidate = File.expand_path(dest)
            if candidate == root_abs || candidate.start_with?(root_abs + File::SEPARATOR)
              cwd = candidate
              dynamic_cwd = false
            else
              dynamic_cwd = true
            end
          elsif !dynamic_cwd
            candidate = File.expand_path(dest, cwd)
            if candidate == root_abs || candidate.start_with?(root_abs + File::SEPARATOR)
              cwd = candidate
            else
              dynamic_cwd = true
            end
          end
        end
        next
      end
      if (discovery = python_unittest_discovery(tokens))
        start_dir, pattern = discovery
        edges << unittest_discovery_edge(
          root, from, cwd, dynamic_cwd, start_dir, pattern, detail_prefix, line_no
        )
        next
      end
      if File.basename(tokens[0].to_s) == "eval"
        edges << edge(
          from: from,
          to: tokens.drop(1).join(" "),
          kind: "SHELL_EVAL",
          status: "DYNAMIC",
          reason: "INDIRECT_SHELL_EVAL_NOT_RESOLVED",
          detail: detail_prefix,
          line: line_no
        )
        next
      end
      found = command_and_script(tokens)
      next unless found
      interpreter, target = found
      ext = File.extname(target).downcase
      kind = case ext
             when ".sh", ".bash" then "SHELL_SCRIPT_TARGET"
             when ".py" then "PYTHON_SOURCE_LINK"
             when ".rb" then "RUBY_SOURCE_LINK"
             else "JAVASCRIPT_SOURCE_LINK"
             end
      if dynamic_cwd
        edges << edge(from: from, to: target, kind: kind, status: "DYNAMIC",
                      reason: "WORKING_DIRECTORY_NOT_STATIC", detail: detail_prefix, line: line_no)
        next
      end
      status, resolved, reason = safe_repo_path(root, cwd, target)
      edges << edge(from: from, to: resolved || target, kind: kind, status: status,
                    reason: reason, detail: "#{detail_prefix};interpreter=#{interpreter}", line: line_no)
    end
  end
  edges
end

def action_or_workflow_edge(root, from, uses, detail, workflow: false)
  target = uses.to_s
  if target.include?("${{")
    return edge(from: from, to: target, kind: workflow ? "REUSABLE_WORKFLOW_CALL" : "ACTION_OR_WORKFLOW_CALL",
                status: "DYNAMIC", reason: "EXPRESSION_REFERENCE", detail: detail)
  end
  if target.start_with?("./")
    local = target.split("@", 2).first
    path = File.expand_path(local, root)
    root_abs = File.expand_path(root)
    unless path == root_abs || path.start_with?(root_abs + File::SEPARATOR)
      return edge(from: from, to: local, kind: workflow ? "REUSABLE_WORKFLOW_CALL" : "COMPOSITE_OR_LOCAL_ACTION",
                  status: "UNSUPPORTED", reason: "PATH_ESCAPES_REPOSITORY", detail: detail)
    end
    if workflow || local.start_with?("./.github/workflows/")
      exists = File.file?(path)
      return edge(from: from, to: exists ? rel(root, path) : local,
                  kind: "REUSABLE_WORKFLOW_CALL", status: exists ? "RESOLVED" : "UNRESOLVED",
                  reason: exists ? "LOCAL_REUSABLE_WORKFLOW_EXISTS" : "LOCAL_REUSABLE_WORKFLOW_NOT_FOUND", detail: detail)
    end
    metadata = %w[action.yml action.yaml].map { |name| File.join(path, name) }.find { |p| File.file?(p) }
    return edge(from: from, to: metadata ? rel(root, metadata) : local,
                kind: "COMPOSITE_OR_LOCAL_ACTION", status: metadata ? "RESOLVED" : "UNRESOLVED",
                reason: metadata ? "LOCAL_ACTION_METADATA_EXISTS" : "LOCAL_ACTION_METADATA_NOT_FOUND", detail: detail)
  end
  kind = target.include?(".github/workflows/") ? "EXTERNAL_REUSABLE_WORKFLOW" : "EXTERNAL_ACTION"
  pinned = target.match?(/@[0-9a-fA-F]{40}\z/)
  edge(from: from, to: target, kind: kind, status: "UNSUPPORTED",
       reason: "EXTERNAL_REFERENCE_NOT_FETCHED", detail: "#{detail};pinned_sha=#{pinned}")
end

def workflow_edges(root, file, data)
  from = rel(root, file)
  edges = []
  triggers = data["on"].is_a?(Hash) ? data["on"].keys.map(&:to_s) : Array(data["on"]).map(&:to_s)
  %w[workflow_call workflow_dispatch].each do |trigger|
    edges << edge(from: from, to: trigger, kind: "TRIGGER_DECLARATION", status: "RESOLVED", reason: "DECLARED_IN_WORKFLOW") if triggers.include?(trigger)
  end
  jobs = data["jobs"].is_a?(Hash) ? data["jobs"] : {}
  jobs.each do |job_id, job|
    next unless job.is_a?(Hash)
    if job["uses"]
      edges << action_or_workflow_edge(root, from, job["uses"], "job=#{job_id}", workflow: true)
    end
    default_wd = job.dig("defaults", "run", "working-directory") if job["defaults"].is_a?(Hash)
    steps = job["steps"].is_a?(Array) ? job["steps"] : []
    steps.each_with_index do |step, index|
      next unless step.is_a?(Hash)
      detail = "job=#{job_id};step=#{index}"
      edges << action_or_workflow_edge(root, from, step["uses"], detail) if step["uses"]
      next unless step["run"]
      wd = step["working-directory"] || default_wd || "."
      if !workspace_root_expression?(wd) && wd.to_s.match?(/\$\{|\$[A-Za-z_]|`/)
        initial = File.expand_path(".", root)
        edges << edge(from: from, to: wd.to_s, kind: "WORKING_DIRECTORY", status: "DYNAMIC", reason: "WORKING_DIRECTORY_EXPRESSION", detail: detail)
        # The run block still gets scanned, but its relative paths remain dynamic.
        scan_run_block(root, from, step["run"], initial, detail).each do |e|
          e["status"] = "DYNAMIC" if e["status"] != "UNSUPPORTED"
          e["reason"] = "WORKING_DIRECTORY_NOT_STATIC" if e["status"] == "DYNAMIC"
          edges << e
        end
      else
        initial = workspace_root_expression?(wd) ? File.expand_path(root) : File.expand_path(wd.to_s, root)
        root_abs = File.expand_path(root)
        if initial != root_abs && !initial.start_with?(root_abs + File::SEPARATOR)
          edges << edge(from: from, to: wd.to_s, kind: "WORKING_DIRECTORY", status: "UNSUPPORTED", reason: "WORKING_DIRECTORY_ESCAPES_REPOSITORY", detail: detail)
        else
          edges.concat(scan_run_block(root, from, step["run"], initial, detail))
        end
      end
    end
  end
  edges
end

def action_edges(root, file, data)
  runs = data["runs"]
  return [] unless runs.is_a?(Hash) && runs["using"].to_s == "composite"
  from = rel(root, file)
  edges = []
  Array(runs["steps"]).each_with_index do |step, index|
    next unless step.is_a?(Hash)
    detail = "composite_step=#{index}"
    edges << action_or_workflow_edge(root, from, step["uses"], detail) if step["uses"]
    edges.concat(scan_run_block(root, from, step["run"], File.expand_path(".", root), detail)) if step["run"]
  end
  edges
end

def build_report(root:, expected_commit: nil)
  root = File.expand_path(root)
  commit = git(root, "rev-parse", "HEAD")
  raise "Commit mismatch: expected #{expected_commit}, got #{commit}" if expected_commit && commit != expected_commit
  workflows = workflow_files(root)
  actions = action_files(root)
  documents = []
  edges = []
  (workflows + actions).uniq.sort.each do |file|
    parsed = parse_yaml(file)
    documents << { "path" => rel(root, file), "sha256" => sha256(file),
                   "document_type" => actions.include?(file) ? "ACTION_METADATA" : "WORKFLOW",
                   "parse_status" => parsed["status"], "parse_error" => parsed["error"] }
    if parsed["status"] != "PARSED"
      edges << edge(from: rel(root, file), to: nil, kind: "YAML_DOCUMENT", status: "UNSUPPORTED",
                    reason: "YAML_PARSE_FAILED", detail: parsed["error"])
      next
    end
    data = parsed["data"].is_a?(Hash) ? parsed["data"] : {}
    edges.concat(actions.include?(file) ? action_edges(root, file, data) : workflow_edges(root, file, data))
  end
  counts = STATUSES.to_h { |s| [s, edges.count { |e| e["status"] == s }] }
  {
    "schema" => SCHEMA, "repository" => "AhmedPeaRL/maximal-one", "source_commit" => commit,
    "scope" => { "workflow_files_scanned" => workflows.length, "action_metadata_files_scanned" => actions.length,
                 "documents" => documents.length, "runtime_execution_performed" => false,
                 "external_references_fetched" => false, "network_requests_performed_by_scanner" => false,
                 "static_cd_tracking" => true, "working_directory_tracking" => true },
    "documents" => documents, "edges" => edges, "edge_count" => edges.length,
    "status_counts" => counts, "issues" => edges.reject { |e| e["status"] == "RESOLVED" },
    "limitations" => ["Static YAML and shell-token inventory only; workflows and actions are not executed.",
      "External actions and reusable workflows remain UNSUPPORTED and are not fetched.",
      "Shell parsing is conservative; complex shell control flow, functions, eval, sourced files, and generated commands are not fully modeled.",
      "Dynamic working directories and expressions remain DYNAMIC or UNSUPPORTED.",
      "A resolved source reference does not prove runtime invocation, reachability, deployment, authentication, or authorization."],
    "scanner_sha256" => sha256(__FILE__)
  }
end

if $PROGRAM_NAME == __FILE__
  root = Dir.pwd
  expected = nil
  output = "artifacts/workflow_caller_graph_v2.json"
  ARGV.each_with_index do |arg, i|
    expected = ARGV[i + 1] if arg == "--expected-commit"
    output = ARGV[i + 1] if arg == "--json-out"
  end
  report = build_report(root: root, expected_commit: expected)
  FileUtils.mkdir_p(File.dirname(output))
  File.write(output, JSON.pretty_generate(report) + "\n")
  puts JSON.pretty_generate({ source_commit: report["source_commit"], scope: report["scope"],
    edge_count: report["edge_count"], status_counts: report["status_counts"], issues: report["issues"].length })
end
