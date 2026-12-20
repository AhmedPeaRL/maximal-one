# frozen_string_literal: true
require "minitest/autorun"
require "tmpdir"
require "fileutils"
require "open3"
require_relative "../scripts/workflow_caller_graph_v2"

class WorkflowCallerGraphV2Test < Minitest::Test
  def fixture(files)
    root = Dir.mktmpdir("hcm-wcg-v2-")
    files.each do |name, content|
      path = File.join(root, name)
      FileUtils.mkdir_p(File.dirname(path))
      File.write(path, content)
    end
    Open3.capture3("git", "-C", root, "init", "-q")
    Open3.capture3("git", "-C", root, "config", "user.email", "test@example.invalid")
    Open3.capture3("git", "-C", root, "config", "user.name", "Test")
    Open3.capture3("git", "-C", root, "add", ".")
    Open3.capture3("git", "-C", root, "commit", "-qm", "fixture")
    root
  end

  def test_tracks_cd_before_python_script
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - run: |\n          set -euo pipefail\n          cd experiments\n          python multi_seed_sweep.py\n",
      "experiments/multi_seed_sweep.py" => "print('ok')\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "RESOLVED", e["status"]
    assert_equal "experiments/multi_seed_sweep.py", e["to"]
  end

  def test_tracks_step_working_directory
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - working-directory: experiments\n        run: python run.py\n",
      "experiments/run.py" => "print('ok')\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "RESOLVED", e["status"]
    assert_equal "experiments/run.py", e["to"]
  end

  def test_tracks_job_default_working_directory
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    defaults:\n      run:\n        working-directory: experiments\n    steps:\n      - run: python run.py\n",
      "experiments/run.py" => "print('ok')\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "RESOLVED", e["status"]
  end

  def test_dynamic_cd_does_not_claim_resolution
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - run: |\n          cd ${{ inputs.directory }}\n          python run.py\n",
      "run.py" => "print('not enough')\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "DYNAMIC", e["status"]
    assert_equal "WORKING_DIRECTORY_NOT_STATIC", e["reason"]
  end

  def test_relative_cd_does_not_clear_prior_dynamic_directory
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - run: |\n          cd ${{ inputs.directory }}\n          cd experiments\n          python run.py\n",
      "experiments/run.py" => "print('must not be guessed')\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "DYNAMIC", e["status"]
    assert_equal "WORKING_DIRECTORY_NOT_STATIC", e["reason"]
  end

  def test_missing_script_remains_unresolved
    root = fixture({ ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - run: python scripts/missing.py\n" })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "UNRESOLVED", e["status"]
  end

  def test_workflow_call_dispatch_and_local_reusable_workflow
    root = fixture({
      ".github/workflows/main.yml" => "on:\n  workflow_dispatch:\njobs:\n  call:\n    uses: ./.github/workflows/reusable.yml\n",
      ".github/workflows/reusable.yml" => "on:\n  workflow_call:\njobs: {}\n"
    })
    report = build_report(root: root)
    assert report["edges"].any? { |e| e["to"] == "workflow_dispatch" && e["status"] == "RESOLVED" }
    assert report["edges"].any? { |e| e["to"] == "workflow_call" && e["status"] == "RESOLVED" }
    assert report["edges"].any? { |e| e["kind"] == "REUSABLE_WORKFLOW_CALL" && e["status"] == "RESOLVED" }
  end

  def test_external_action_is_unsupported_even_when_sha_pinned
    root = fixture({ ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - uses: actions/checkout@0123456789012345678901234567890123456789\n" })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "EXTERNAL_ACTION" }
    assert_equal "UNSUPPORTED", e["status"]
    assert_match(/pinned_sha=true/, e["detail"])
  end

  def test_local_action_path_cannot_escape_repository
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - uses: ./../../outside-action\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "COMPOSITE_OR_LOCAL_ACTION" }
    assert_equal "UNSUPPORTED", e["status"]
    assert_equal "PATH_ESCAPES_REPOSITORY", e["reason"]
  end

  def test_local_composite_action_metadata_is_scanned
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - uses: ./.github/actions/demo\n",
      ".github/actions/demo/action.yml" => "name: demo\nruns:\n  using: composite\n  steps: []\n"
    })
    report = build_report(root: root)
    assert_equal 1, report["scope"]["action_metadata_files_scanned"]
    assert report["edges"].any? { |e| e["status"] == "RESOLVED" && e["reason"] == "LOCAL_ACTION_METADATA_EXISTS" }
  end

  def test_exact_commit_guard
    root = fixture({ ".github/workflows/main.yml" => "jobs: {}\n" })
    head = Open3.capture2("git", "-C", root, "rev-parse", "HEAD").first.strip
    assert_equal head, build_report(root: root, expected_commit: head)["source_commit"]
    assert_raises(RuntimeError) { build_report(root: root, expected_commit: "0" * 40) }
  end

  def test_github_workspace_expression_resolves_to_repository_root
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - working-directory: ${{ github.workspace }}\n        run: python scripts/run.py\n",
      "scripts/run.py" => "print('ok')\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "RESOLVED", e["status"]
    assert_equal "scripts/run.py", e["to"]
  end

  def test_github_workspace_shell_cd_resolves_to_repository_root
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - run: |\n          cd \"$GITHUB_WORKSPACE\"\n          python scripts/run.py\n",
      "scripts/run.py" => "print('ok')\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "RESOLVED", e["status"]
    assert_equal "scripts/run.py", e["to"]
  end

  def test_unknown_working_directory_expression_remains_dynamic
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - working-directory: ${{ inputs.directory }}\n        run: python scripts/run.py\n",
      "scripts/run.py" => "print('must not be guessed')\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_SOURCE_LINK" }
    assert_equal "DYNAMIC", e["status"]
    assert_equal "WORKING_DIRECTORY_NOT_STATIC", e["reason"]
  end

  def test_unittest_discovery_pattern_is_not_a_direct_script_path
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - run: python -m unittest discover -s tests -p 'test_sample.py' -v\n",
      "tests/test_sample.py" => "import unittest\n"
    })
    report = build_report(root: root)
    e = report["edges"].find { |x| x["kind"] == "PYTHON_TEST_DISCOVERY" }
    assert_equal "RESOLVED", e["status"]
    assert_equal "UNITTEST_DISCOVERY_MATCHES_FILES", e["reason"]
    refute report["edges"].any? { |x| x["kind"] == "PYTHON_SOURCE_LINK" && x["to"].to_s.include?("test_sample.py") }
  end

  def test_unittest_discovery_without_matching_tests_remains_unresolved
    root = fixture({
      ".github/workflows/main.yml" => "jobs:\n  x:\n    steps:\n      - run: python -m unittest discover -s tests -p 'test_missing.py' -v\n",
      "tests/test_present.py" => "import unittest\n"
    })
    e = build_report(root: root)["edges"].find { |x| x["kind"] == "PYTHON_TEST_DISCOVERY" }
    assert_equal "UNRESOLVED", e["status"]
    assert_equal "UNITTEST_DISCOVERY_NO_MATCHING_FILES", e["reason"]
  end

  def test_backslash_continuation_resolves_script_target
    root = fixture({
      ".github/workflows/main.yml" =>
        "jobs:\n  x:\n    steps:\n      - run: |\n          python \\\n            scripts/run.py\n",
      "scripts/run.py" => "print('ok')\n"
    })

    e = build_report(root: root)["edges"].find do |edge|
      edge["kind"] == "PYTHON_SOURCE_LINK"
    end

    assert_equal "RESOLVED", e["status"]
    assert_equal "scripts/run.py", e["to"]
  end

  def test_eval_is_kept_dynamic
    root = fixture({
      ".github/workflows/main.yml" =>
        "jobs:\n  x:\n    steps:\n      - run: |\n          eval \"$COMMAND\"\n"
    })

    e = build_report(root: root)["edges"].find do |edge|
      edge["kind"] == "SHELL_EVAL"
    end

    refute_nil e
    assert_equal "DYNAMIC", e["status"]
    assert_equal "INDIRECT_SHELL_EVAL_NOT_RESOLVED", e["reason"]
  end

end
