import unittest

from scripts.benchmark_caller_inventory_v2 import (
    TARGETS,
    scan_python_source,
    scan_text_references,
    target_for_value,
)


class BenchmarkCallerInventoryV2Tests(unittest.TestCase):

    def test_exact_six_targets(self):
        self.assertEqual(len(TARGETS), 6)

    def test_module_and_path_resolution(self):
        self.assertEqual(
            target_for_value("analysis.real_lorenz_benchmark"),
            "analysis/real_lorenz_benchmark.py",
        )
        self.assertEqual(
            target_for_value("analysis/real_lorenz_benchmark.py"),
            "analysis/real_lorenz_benchmark.py",
        )

    def test_static_import(self):
        source = "import analysis.real_lorenz_benchmark\n"
        matches, unresolved, error = scan_python_source(source, "caller.py")
        self.assertTrue(any(x["kind"] == "static_import" for x in matches))
        self.assertFalse(unresolved)
        self.assertIsNone(error)

    def test_from_import(self):
        source = "from analysis import real_lorenz_benchmark\n"
        matches, unresolved, error = scan_python_source(source, "caller.py")
        self.assertTrue(any(x["kind"] == "static_from_import" for x in matches))
        self.assertFalse(unresolved)
        self.assertIsNone(error)

    def test_literal_importlib(self):
        source = (
            "import importlib\n"
            "importlib.import_module('analysis.real_lorenz_benchmark')\n"
        )
        matches, unresolved, error = scan_python_source(source, "caller.py")
        self.assertTrue(any(x["kind"] == "literal_dynamic_import" for x in matches))
        self.assertFalse(unresolved)
        self.assertIsNone(error)

    def test_runpy_path(self):
        source = (
            "import runpy\n"
            "runpy.run_path('analysis/real_lorenz_benchmark.py')\n"
        )
        matches, unresolved, error = scan_python_source(source, "caller.py")
        self.assertTrue(any(x["kind"] == "runpy_execution_reference" for x in matches))
        self.assertFalse(unresolved)
        self.assertIsNone(error)

    def test_subprocess_script_reference(self):
        source = (
            "import subprocess\n"
            "subprocess.run(['python', "
            "'analysis/real_lorenz_benchmark.py'])\n"
        )
        matches, unresolved, error = scan_python_source(source, "caller.py")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in matches))
        self.assertFalse(unresolved)
        self.assertIsNone(error)

    def test_unresolved_dynamic_import_is_reported(self):
        source = "importlib.import_module(module_name)\n"
        matches, unresolved, error = scan_python_source(source, "caller.py")
        self.assertTrue(any(x["kind"] == "dynamic_import_argument" for x in unresolved))
        self.assertIsNone(error)

    def test_python_parse_error_is_reported(self):
        matches, unresolved, error = scan_python_source(
            "def broken(:\n",
            "broken.py",
        )
        self.assertEqual(error["reason"], "syntax_error")
  
    def test_relative_from_import(self):
        source = "from . import real_lorenz_benchmark\n"
        matches, unresolved, error = scan_python_source(
            source, "analysis/caller.py"
        )
        self.assertTrue(
            any(x["kind"] == "static_from_import" for x in matches)
        )
        self.assertFalse(unresolved)
        self.assertIsNone(error)

    def test_mixed_dynamic_subprocess_command_is_reported(self):
        source = (
            "import subprocess\n"
            "subprocess.run(['python', script_path])\n"
        )
        matches, unresolved, error = scan_python_source(
            source, "caller.py"
        )
        self.assertTrue(
            any(x["kind"] == "dynamic_process_command" for x in unresolved)
        )
        self.assertIsNone(error)

    def test_workflow_text_reference(self):
        matches = scan_text_references(
            "python analysis/real_lorenz_benchmark.py\n",
            ".github/workflows/example.yml",
        )
        self.assertTrue(any(x["category"] == "workflow" for x in matches))


if __name__ == "__main__":
    unittest.main()
