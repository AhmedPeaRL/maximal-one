import unittest

from scripts.benchmark_caller_inventory_v3 import scan_python, target_for

TARGET = "analysis/real_lorenz_benchmark.py"


class BenchmarkCallerInventoryV3Tests(unittest.TestCase):
    def scan(self, source):
        return scan_python("fixture.py", source)

    def test_exact_target_resolution(self):
        self.assertEqual(target_for("analysis.real_lorenz_benchmark"), TARGET)
        self.assertEqual(target_for(TARGET), TARGET)

    def test_import_subprocess_as_alias(self):
        m, u, e = self.scan("import subprocess as sp\nsp.run(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_from_import_run_as_alias(self):
        m, u, e = self.scan("from subprocess import run as execute\nexecute(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_simple_function_assignment_alias(self):
        m, u, e = self.scan("import subprocess as sp\nrunner = sp.run\nrunner(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_getattr_alias(self):
        m, u, e = self.scan("import subprocess as sp\nrunner = getattr(sp, 'run')\nrunner(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_importlib_module_alias(self):
        m, u, e = self.scan("import importlib as il\nil.import_module('analysis.real_lorenz_benchmark')\n")
        self.assertTrue(any(x["kind"] == "literal_dynamic_import" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_from_importlib_alias(self):
        m, u, e = self.scan("from importlib import import_module as load\nload('analysis.real_lorenz_benchmark')\n")
        self.assertTrue(any(x["kind"] == "literal_dynamic_import" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_runpy_module_alias(self):
        m, u, e = self.scan("import runpy as rp\nrp.run_path('analysis/real_lorenz_benchmark.py')\n")
        self.assertTrue(any(x["kind"] == "runpy_execution_reference" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_os_system_alias(self):
        m, u, e = self.scan("import os as operating_system\noperating_system.system('python analysis/real_lorenz_benchmark.py')\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_module_assignment_alias(self):
        m, u, e = self.scan("import subprocess\nsp = subprocess\nsp.run(['python', 'analysis/real_lorenz_benchmark.py'])\n")
        self.assertTrue(any(x["kind"] == "process_execution_reference" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_builtin_import_alias(self):
        m, u, e = self.scan("from builtins import __import__ as load\nload('analysis.real_lorenz_benchmark')\n")
        self.assertTrue(any(x["kind"] == "literal_dynamic_import" for x in m)); self.assertFalse(u); self.assertIsNone(e)

    def test_unresolved_dynamic_process_argument_retained(self):
        m, u, e = self.scan("import subprocess as sp\ncommand = make_command()\nsp.run(command)\n")
        self.assertTrue(any(x["kind"] == "dynamic_process_command" for x in u)); self.assertIsNone(e)

    def test_unresolved_dynamic_import_argument_retained(self):
        m, u, e = self.scan("import importlib\nname = choose_module()\nimportlib.import_module(name)\n")
        self.assertTrue(any(x["kind"] == "dynamic_import_argument" for x in u)); self.assertIsNone(e)

    def test_eval_exec_dynamic_code_retained(self):
        m, u, e = self.scan("code = load_code()\nexec(code)\n")
        self.assertTrue(any(x["kind"] == "dynamic_code_execution" for x in u)); self.assertIsNone(e)

    def test_syntax_error_reported(self):
        m, u, e = self.scan("def broken(:\n pass\n")
        self.assertIsNotNone(e)


if __name__ == "__main__":
    unittest.main()
