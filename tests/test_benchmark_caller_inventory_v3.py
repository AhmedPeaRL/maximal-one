import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.benchmark_caller_inventory_v3 import (
    AliasScanner,
    TARGETS,
    build_inventory,
    scan_python,
    target_for,
    resolve_branch_name,
)

TARGET = "analysis/real_lorenz_benchmark.py"


class BenchmarkCallerInventoryV3Tests(unittest.TestCase):
    def scan(self, source):
        return scan_python("fixture.py", source)

    def test_exact_target_resolution(self):
        self.assertEqual(target_for("analysis.real_lorenz_benchmark"), TARGET)
        self.assertEqual(target_for(TARGET), TARGET)

    def test_import_subprocess_as_alias(self):
        m, u, e = self.scan("import subprocess as sp\nsp.run(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_from_import_run_as_alias(self):
        m, u, e = self.scan("from subprocess import run as execute\nexecute(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_simple_function_assignment_alias(self):
        m, u, e = self.scan("import subprocess as sp\nrunner = sp.run\nrunner(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_alias_resolution_preserves_chains(self):
        scanner = AliasScanner("fixture.py")
        scanner.aliases = {
            "runner": "sp.run",
            "sp": "subprocess",
        }

        self.assertEqual(
            scanner.resolve("runner"),
            "subprocess.run",
        )

    def test_datetime_from_import_alias_terminates(self):
        source = (
            "from datetime import datetime, timezone\n"
            "stamp = datetime.now(timezone.utc)\n"
            "offset = timezone.utc.utcoffset(None)\n"
        )

        script = (
            "from scripts.benchmark_caller_inventory_v3 import scan_python\n"
            f"matches, unresolved, error = scan_python('fixture.py', {source!r})\n"
            "assert error is None, error\n"
            "assert not matches, matches\n"
            "assert not unresolved, unresolved\n"
        )

        subprocess.run(
            [sys.executable, "-c", script],
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
        )

    def test_getattr_alias(self):
        m, u, e = self.scan("import subprocess as sp\nrunner = getattr(sp, 'run')\nrunner(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_importlib_module_alias(self):
        m, u, e = self.scan("import importlib as il\nil.import_module('analysis.real_lorenz_benchmark')\n")
        self.assertTrue(any(x["kind"] == "literal_dynamic_import" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_from_importlib_alias(self):
        m, u, e = self.scan("from importlib import import_module as load\nload('analysis.real_lorenz_benchmark')\n")
        self.assertTrue(any(x["kind"] == "literal_dynamic_import" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_runpy_module_alias(self):
        m, u, e = self.scan("import runpy as rp\nrp.run_path('analysis/real_lorenz_benchmark.py')\n")
        self.assertTrue(any(x["kind"] == "runpy_execution_reference" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_os_system_alias(self):
        m, u, e = self.scan("import os as operating_system\noperating_system.system('python analysis/real_lorenz_benchmark.py')\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_module_assignment_alias(self):
        m, u, e = self.scan("import subprocess\nsp = subprocess\nsp.run(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_builtin_import_alias(self):
        m, u, e = self.scan("from builtins import __import__ as load\nload('analysis.real_lorenz_benchmark')\n")
        self.assertTrue(any(x["kind"] == "literal_dynamic_import" for x in m))
        self.assertFalse(u)
        self.assertIsNone(e)

    def test_unresolved_dynamic_process_argument_retained(self):
        m, u, e = self.scan("import subprocess as sp\ncommand = make_command()\nsp.run(command)\n")
        self.assertTrue(any(x["kind"] == "dynamic_process_command" for x in u))
        self.assertIsNone(e)

    def test_unresolved_dynamic_import_argument_retained(self):
        m, u, e = self.scan("import importlib\nname = choose_module()\nimportlib.import_module(name)\n")
        self.assertTrue(any(x["kind"] == "dynamic_import_argument" for x in u))
        self.assertIsNone(e)

    def test_eval_exec_dynamic_code_retained(self):
        m, u, e = self.scan("code = load_code()\nexec(code)\n")
        self.assertTrue(any(x["kind"] == "dynamic_code_execution" for x in u))
        self.assertIsNone(e)

    def test_syntax_error_reported(self):
        m, u, e = self.scan("def broken(:\n pass\n")
        self.assertIsNotNone(e)

    def test_textual_reference_is_not_executable_caller(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(
                "See analysis/real_lorenz_benchmark.py for historical context\n",
                encoding="utf-8",
            )
            payload, code = build_inventory(
                root, ["README.md"], head="abc", branch="review/test",
                max_seconds=30, output_path=root / "inventory.json", progress=None,
            )
            self.assertEqual(code, 0)
            self.assertEqual([x["kind"] for x in payload["matches"]], ["textual_reference"])
            self.assertEqual(payload["unresolved_dynamic_sites_count"], 0)

    def test_total_byte_budget_writes_incomplete_json_and_nonzero(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.txt").write_text("12345", encoding="utf-8")
            (root / "b.txt").write_text("67890", encoding="utf-8")
            output = root / "evidence" / "inventory.json"
            payload, code = build_inventory(
                root, ["a.txt", "b.txt"], head="abc", branch="review/test",
                max_total_bytes=5, max_seconds=30, output_path=output, progress=None,
            )
            self.assertEqual(code, 3)
            self.assertTrue(output.is_file())
            saved = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(saved, payload)
            self.assertEqual(payload["completeness_status"], "INCOMPLETE_BUDGET_EXHAUSTED")
            self.assertTrue(payload["budget_exhausted"])
            self.assertEqual(payload["budget_reason"], "total_byte_budget_exhausted")
            self.assertEqual(payload["processed_paths"], ["a.txt"])
            self.assertEqual(payload["remaining_paths"], ["b.txt"])

    def test_elapsed_time_budget_writes_incomplete_json_and_nonzero(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.txt").write_text("content", encoding="utf-8")
            output = root / "inventory.json"
            payload, code = build_inventory(
                root, ["a.txt"], head="abc", branch="review/test",
                max_seconds=0, output_path=output, progress=None,
            )
            self.assertEqual(code, 3)
            self.assertTrue(output.is_file())
            self.assertEqual(payload["budget_reason"], "elapsed_time_budget_exhausted")
            self.assertEqual(payload["remaining_paths"], ["a.txt"])

    def test_per_file_limit_is_explicitly_incomplete(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "large.txt").write_text("123456", encoding="utf-8")
            output = root / "inventory.json"
            payload, code = build_inventory(
                root, ["large.txt"], head="abc", branch="review/test",
                max_file_bytes=3, max_seconds=30, output_path=output, progress=None,
            )
            self.assertEqual(code, 2)
            self.assertEqual(payload["completeness_status"], "INCOMPLETE_FILE_ERRORS")
            self.assertEqual(payload["skipped_files"][0]["reason"], "over_per_file_byte_limit")

    def test_unresolved_dynamic_site_prevents_complete_disposition(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "caller.py").write_text("import subprocess\nsubprocess.run(make_command())\n", encoding="utf-8")
            output = root / "inventory.json"
            payload, code = build_inventory(
                root, ["caller.py"], head="abc", branch="review/test",
                max_seconds=30, output_path=output, progress=None,
            )
            self.assertEqual(code, 2)
            self.assertEqual(payload["completeness_status"], "INCOMPLETE_DYNAMIC_EXECUTION")
            self.assertGreater(payload["unresolved_dynamic_sites_count"], 0)

    def test_symlink_is_not_followed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "root"
            outside = Path(tmp) / "outside.txt"
            root.mkdir()
            outside.write_text("analysis/real_lorenz_benchmark.py", encoding="utf-8")
            link = root / "linked.txt"
            try:
                link.symlink_to(outside)
            except (OSError, NotImplementedError) as exc:
                self.skipTest(f"Symlinks unavailable: {exc}")
            payload, code = build_inventory(
                root, ["linked.txt"], head="abc", branch="review/test",
                max_seconds=30, output_path=root / "inventory.json", progress=None,
            )
            self.assertEqual(code, 2)
            self.assertEqual(payload["skipped_files"][0]["reason"], "symlink_not_followed")
            self.assertEqual(payload["match_count"], 0)

    def test_binary_and_non_utf8_files_are_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "binary.bin").write_bytes(b"\x00\x01\x02")
            (root / "bad.txt").write_bytes(b"\xff\xfe")
            payload, code = build_inventory(
                root, ["binary.bin", "bad.txt"], head="abc", branch="review/test",
                max_seconds=30, output_path=root / "inventory.json", progress=None,
            )
            self.assertEqual(code, 2)
            self.assertEqual(
                [item["reason"] for item in payload["skipped_files"]],
                ["binary_content", "non_utf8"],
            )

    def test_missing_tracked_path_is_recorded_as_incomplete(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payload, code = build_inventory(
                root, ["missing.py"], head="abc", branch="review/test",
                max_seconds=30, output_path=root / "inventory.json", progress=None,
            )
            self.assertEqual(code, 2)
            self.assertEqual(payload["skipped_files"][0]["reason"], "missing_file")

    def test_target_source_is_parsed_but_never_executed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target_path = root / TARGET
            target_path.parent.mkdir(parents=True)
            target_path.write_text("raise RuntimeError('must not execute')\n", encoding="utf-8")
            payload, code = build_inventory(
                root, [TARGET], head="abc", branch="review/test",
                max_seconds=30, output_path=root / "inventory.json", progress=None,
            )
            self.assertEqual(code, 0)
            self.assertIn(TARGET, payload["target_file_sha256"])
            self.assertEqual(payload["parse_errors"], [])

    def test_progress_is_emitted_for_each_processed_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.txt").write_text("plain text", encoding="utf-8")
            messages = []
            build_inventory(
                root, ["a.txt"], head="abc", branch="review/test",
                max_seconds=30, output_path=root / "inventory.json", progress=messages.append,
            )
            self.assertTrue(any("START path=a.txt" in item for item in messages))
            self.assertTrue(any("DONE path=a.txt" in item for item in messages))

    def test_elapsed_budget_inside_file_preserves_partial_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.txt").write_text(
                "ordinary text\n" * 300,
                encoding="utf-8",
            )

            class TickClock:
                def __init__(self):
                    self.value = 0.0

                def __call__(self):
                    self.value += 0.01
                    return self.value

            output = root / "inventory.json"

            payload, code = build_inventory(
                root,
                ["a.txt"],
                head="abc",
                branch="review/test",
                max_seconds=0.015,
                output_path=output,
                progress=None,
                clock=TickClock(),
            )

            self.assertEqual(code, 3)
            self.assertTrue(output.is_file())
            self.assertEqual(
                payload["completeness_status"],
                "INCOMPLETE_BUDGET_EXHAUSTED",
            )
            self.assertEqual(payload["partial_path"], "a.txt")
            self.assertEqual(payload["partial_line"], 1)

            saved = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(saved, payload)
            
    def test_all_targets_are_fixed_and_nonempty(self):
        self.assertEqual(len(TARGETS), 6)
        self.assertTrue(all(target.endswith(".py") for target in TARGETS))
    
    def test_keyword_args_preserves_target_and_dynamic_argument(self):
        source = (
            "import subprocess\n"
            "subprocess.run(args=["
            "'python', "
            "'analysis/real_lorenz_benchmark.py', "
            "dynamic_arg\n"
            "])\n"
        )
        matches, unresolved, error = self.scan(source)
        self.assertIsNone(error)
        self.assertTrue(any(
            item["kind"] == "process_execution_reference"
            for item in matches
        ))
        dynamic = next(
            item for item in unresolved
            if item["kind"] == "dynamic_process_command"
        )
        self.assertEqual(
            dynamic["dynamic_arguments"],
            [{"index": 2, "expression_type": "Name"}],
        )

    def test_keyword_command_dynamic_value_remains_unresolved(self):
        source = (
            "import subprocess\n"
            "subprocess.run(args=make_command())\n"
        )
        matches, unresolved, error = self.scan(source)
        self.assertIsNone(error)
        self.assertFalse(matches)
        self.assertTrue(any(
            item["kind"] == "dynamic_process_command"
            for item in unresolved
        ))

    def test_dynamic_shell_mode_remains_unresolved(self):
        source = (
            "import subprocess\n"
            "subprocess.run("
            "args=['python', 'analysis/real_lorenz_benchmark.py'], "
            "shell=get_shell_mode()\n"
            ")\n"
        )
        matches, unresolved, error = self.scan(source)
        self.assertIsNone(error)
        self.assertTrue(any(
            item["kind"] == "process_execution_reference"
            for item in matches
        ))
        self.assertTrue(any(
            item["kind"] == "dynamic_process_shell_mode"
            for item in unresolved
        ))

    def test_kwargs_expansion_remains_unresolved(self):
        source = (
            "import subprocess\n"
            "subprocess.run(**options)\n"
        )
        matches, unresolved, error = self.scan(source)
        self.assertIsNone(error)
        self.assertTrue(any(
            item["kind"] == "dynamic_process_command"
            for item in unresolved
        ))

    def test_partial_argv_target_and_dynamic_argument_are_both_reported(self):
        source = (
            "import subprocess as sp\n"
            "mode = choose_mode()\n"
            "sp.run(['python', 'analysis/real_lorenz_benchmark.py', mode], shell=True)\n"
        )
        m, u, e = self.scan(source)
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m))
        site = next(x for x in u if x["kind"] == "dynamic_process_command")
        self.assertEqual(
            site["dynamic_arguments"],
            [{"index": 2, "expression_type": "Name"}],
        )
        self.assertIsNone(e)

    def test_partial_argv_without_target_remains_unresolved(self):
        source = (
            "import subprocess as sp\n"
            "script_name = choose_script()\n"
            "sp.run(['python', script_name])\n"
        )
        m, u, e = self.scan(source)
        self.assertFalse(any(x["kind"] == "process_execution_reference" for x in m))
        self.assertTrue(any(x["kind"] == "dynamic_process_command" for x in u))
        self.assertIsNone(e)

    def test_sys_executable_and_literal_target_are_both_reported(self):
        source = (
            "import subprocess\n"
            "import sys\n"
            "subprocess.run([sys.executable, 'analysis/real_lorenz_benchmark.py'])\n"
        )
        m, u, e = self.scan(source)
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m))
        site = next(x for x in u if x["kind"] == "dynamic_process_command")
        self.assertEqual(
            site["dynamic_arguments"],
            [{"index": 0, "expression_type": "Attribute"}],
        )
        self.assertIsNone(e)

    def test_shell_true_dynamic_command_remains_unresolved(self):
        source = (
            "import subprocess\n"
            "command = build_command()\n"
            "subprocess.run(command, shell=True)\n"
        )
        m, u, e = self.scan(source)
        self.assertTrue(any(x["kind"] == "dynamic_process_command" for x in u))
        self.assertIsNone(e)

    def test_temporary_path_argument_remains_unresolved(self):
        source = (
            "import subprocess\n"
            "subprocess.run(['python', str(temp_path / 'script.py')])\n"
        )
        m, u, e = self.scan(source)
        site = next(x for x in u if x["kind"] == "dynamic_process_command")
        self.assertEqual(
            site["dynamic_arguments"],
            [{"index": 1, "expression_type": "Call"}],
        )
        self.assertIsNone(e)

    def test_inline_c_code_argument_remains_unresolved(self):
        source = (
            "import subprocess\n"
            "import sys\n"
            "code = build_code()\n"
            "subprocess.run([sys.executable, '-c', code])\n"
        )
        m, u, e = self.scan(source)
        site = next(x for x in u if x["kind"] == "dynamic_process_command")
        self.assertEqual(
            site["dynamic_arguments"],
            [
                {"index": 0, "expression_type": "Attribute"},
                {"index": 2, "expression_type": "Name"},
            ],
        )
        self.assertIsNone(e)

    def test_keyword_args_partial_argv_target_and_dynamic_argument_are_both_reported(self):
        source = (
            "import subprocess\n"
            "mode = choose_mode()\n"
            "subprocess.run(args=['python', "
            "'analysis/real_lorenz_benchmark.py', mode])\n"
        )
        matches, unresolved, error = self.scan(source)

        self.assertTrue(
            any(x["kind"] == "process_execution_reference" for x in matches)
        )
        site = next(
            x for x in unresolved
            if x["kind"] == "dynamic_process_command"
        )
        self.assertEqual(
            site["dynamic_arguments"],
            [{"index": 2, "expression_type": "Name"}],
        )
        self.assertIsNone(error)

    def test_dynamic_shell_mode_is_reported(self):
        source = (
            "import subprocess\n"
            "use_shell = choose_shell_mode()\n"
            "subprocess.run("
            "args=['python', 'analysis/real_lorenz_benchmark.py'], "
            "shell=use_shell)\n"
        )
        matches, unresolved, error = self.scan(source)

        self.assertTrue(
            any(x["kind"] == "process_execution_reference" for x in matches)
        )
        self.assertTrue(
            any(x["kind"] == "dynamic_process_shell_mode" for x in unresolved)
        )
        self.assertFalse(
            any(x["kind"] == "dynamic_process_command" for x in unresolved)
        )
        self.assertIsNone(error)

    
    def test_branch_name_comes_from_github_head_ref(self):
        self.assertEqual(
            resolve_branch_name(
                "refs/heads/review/benchmark-evidence-quarantine-20261228",
                "review/benchmark-evidence-quarantine-20261228",
                "",
            ),
            "review/benchmark-evidence-quarantine-20261228",
        )

    def test_mismatched_github_ref_name_is_not_trusted(self):
        self.assertEqual(
            resolve_branch_name(
                "refs/heads/review/expected",
                "review/different",
                "",
            ),
            "",
        )

    def test_tag_ref_is_not_reported_as_branch(self):
        self.assertEqual(
            resolve_branch_name(
                "refs/tags/v1.0.0",
                "v1.0.0",
                "",
            ),
            "",
        )

    def test_tag_ref_does_not_fall_back_to_local_branch(self):
        self.assertEqual(
            resolve_branch_name(
                "refs/tags/v1.0.0",
                "v1.0.0",
                "review/stale-local-branch",
            ),
            "",
        )

    def test_detached_checkout_without_branch_ref_stays_empty(self):
        self.assertEqual(
            resolve_branch_name("", "", ""),
            "",
        )

    def test_variadic_argv_expansion_remains_unresolved(self):
        source = (
            "import subprocess\n"
            "subprocess.run(['git', *args])\n"
        )
        m, u, e = self.scan(source)
        site = next(x for x in u if x["kind"] == "dynamic_process_command")
        self.assertEqual(
            site["dynamic_arguments"],
            [{"index": 1, "expression_type": "Starred"}],
        )
        self.assertIsNone(e)
         
if __name__ == "__main__":
    unittest.main()
