# frozen_string_literal: true

require "minitest/autorun"
require "tmpdir"
require "fileutils"
require "open3"
require_relative "../scripts/workflow_caller_graph_v1"

class WorkflowCallerGraphV1Test < Minitest::Test
  def fixture(files)
    root = Dir.mktmpdir("hcm-workflow-graph-v1-")
    files.each do |name, content|
      path = File.join(root, name)
      FileUtils.mkdir_p(File.dirname(path))
      File.write(path, content)
    end
    Open3.capture3("git", "-C", root, "init", "-q")
    Open3.capture3("git", "-C", root, "config", "user.email", "fixture@example.invalid")
    Open3.capture3("git", "-C", root, "config", "user.name", "Fixture")
    Open3.capture3("git", "-C", root, "add", ".")
    Open3.capture3("git", "-C", root, "commit", "-qm", "fixture")
    root
  end

  def test_detects_workflow_call_and_dispatch
    root = fixture({
      ".github/workflows/reusable.yml" => "name: reusable\non:\n  workflow_call:\n  workflow_dispatch:\njobs: {}\n"
    })
    report = build_report(root: root)
    kinds = report["edges"].select { |e| e["kind"] == "TRIGGER_DECLARATION" }.map { |e| e["to"] }
    assert_equal %w[workflow_call workflow_dispatch], kinds.sort
  end

  def test_resolves_local_reusable_workflow
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  call:\n    uses: ./.github/workflows/reusable.yml\n",
      ".github/workflows/reusable.yml" => "on:\n  workflow_call:\njobs: {}\n"
    })
    edge = build_report(root: root)["edges"].find { |e| e["kind"] == "REUSABLE_WORKFLOW_CALL" }
    assert_equal "RESOLVED", edge["status"]
  end

  def test_keeps_expression_reference_dynamic
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  call:\n    uses: ${{ inputs.workflow }}\n"
    })
    edge = build_report(root: root)["edges"].find { |e| e["kind"] == "REUSABLE_WORKFLOW_CALL" }
    assert_equal "DYNAMIC", edge["status"]
  end

  def test_external_action_is_not_claimed_as_resolved
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  build:\n    steps:\n      - uses: actions/checkout@v4\n"
    })
    edge = build_report(root: root)["edges"].find { |e| e["kind"] == "EXTERNAL_ACTION" }
    assert_equal "UNSUPPORTED", edge["status"]
  end

  def test_resolves_composite_action_metadata
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  build:\n    steps:\n      - uses: ./.github/actions/demo\n",
      ".github/actions/demo/action.yml" => "name: demo\nruns:\n  using: composite\n  steps: []\n"
    })
    edge = build_report(root: root)["edges"].find { |e| e["kind"] == "COMPOSITE_OR_LOCAL_ACTION" }
    assert_equal "RESOLVED", edge["status"]
  end

  def test_extracts_shell_and_python_targets
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  build:\n    steps:\n      - run: |\n          bash scripts/check.sh\n          python scripts/check.py\n",
      "scripts/check.sh" => "echo ok\n",
      "scripts/check.py" => "print('ok')\n"
    })
    edges = build_report(root: root)["edges"]
    assert edges.any? { |e| e["kind"] == "SHELL_SCRIPT_TARGET" && e["status"] == "RESOLVED" }
    assert edges.any? { |e| e["kind"] == "PYTHON_SOURCE_LINK" && e["status"] == "RESOLVED" }
  end

  def test_missing_script_target_stays_unresolved
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  build:\n    steps:\n      - run: node scripts/missing.js\n"
    })
    edge = build_report(root: root)["edges"].find { |e| e["kind"] == "JAVASCRIPT_SOURCE_LINK" }
    assert_equal "UNRESOLVED", edge["status"]
  end

  def test_invalid_yaml_is_preserved_as_unsupported
    root = fixture({
      ".github/workflows/broken.yml" => "jobs:\n  x: [unclosed\n"
    })
    report = build_report(root: root)
    doc = report["documents"].find { |d| d["path"].end_with?("broken.yml") }
    assert_equal "PARSE_FAILED", doc["parse_status"]
    edge = report["edges"].find { |e| e["reason"] == "YAML_PARSE_FAILED" }
    assert_equal "UNSUPPORTED", edge["status"]
  end

  def test_yaml_on_key_is_normalized_from_yaml_11_boolean
    root = fixture({
      ".github/workflows/main.yml" => "on:\n  workflow_dispatch:\njobs: {}\n"
    })
    edge = build_report(root: root)["edges"].find { |e| e["to"] == "workflow_dispatch" }
    assert_equal "RESOLVED", edge["status"]
  end

  def test_exact_commit_guard
    root = fixture({ ".github/workflows/main.yml" => "jobs: {}\n" })
    head = Open3.capture2("git", "-C", root, "rev-parse", "HEAD").first.strip
    assert_equal head, build_report(root: root, expected_commit: head)["source_commit"]
    assert_raises(RuntimeError) { build_report(root: root, expected_commit: "0" * 40) }
  end
end
