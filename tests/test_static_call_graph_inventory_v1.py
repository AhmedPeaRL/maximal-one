import tempfile
import unittest
from pathlib import Path

from scripts.static_call_graph_inventory_v1 import (
    analyze_source,
    build_inventory,
)


class StaticCallGraphInventoryTests(unittest.TestCase):

    def test_transitive_local_imports(self):

        with tempfile.TemporaryDirectory() as tmp:

            root = Path(tmp)

            (root / "Dockerfile").write_text(
                'ENTRYPOINT ["python", "-m", "scripts.entry"]\n',
                encoding="utf-8"
            )

            (root / "scripts").mkdir()
            (root / "analysis").mkdir()

            (root / "scripts" / "__init__.py").write_text(
                "", encoding="utf-8"
            )

            (root / "analysis" / "__init__.py").write_text(
                "", encoding="utf-8"
            )

            (root / "scripts" / "entry.py").write_text(
                "from analysis.worker import run\n",
                encoding="utf-8"
            )

            (root / "analysis" / "worker.py").write_text(
                "import requests\n"
                "def run():\n"
                "    return requests.get('https://example.invalid')\n",
                encoding="utf-8"
            )

            result = build_inventory(
                root,
                "a" * 40
            )

            self.assertIn(
                "scripts.entry",
                result["modules"]
            )

            self.assertIn(
                "analysis.worker",
                result["modules"]
            )

            self.assertGreaterEqual(
                len(result["import_edges"]),
                1
            )

            self.assertGreaterEqual(
                len(result["network_capable_symbols"]),
                1
            )

    def test_dynamic_import_and_process_detection(self):

        source = (
            "import importlib\n"
            "import subprocess\n"
            "def execute(name):\n"
            "    importlib.import_module(name)\n"
            "    subprocess.run(['python', '-m', 'scripts.worker'])\n"
        )

        result = analyze_source(
            source,
            "scripts.example",
            {}
        )

        self.assertTrue(
            any(
                item["resolution"] == "UNRESOLVED_DYNAMIC_IMPORT"
                for item in result["dynamic_imports"]
            )
        )

        self.assertTrue(
            any(
                item["resolution"] == "SUBPROCESS_MODULE_LITERAL"
                for item in result["dynamic_imports"]
            )
        )

        self.assertEqual(
            len(result["process_operations"]),
            1
        )

    def test_file_operation_detection(self):

        source = (
            "from pathlib import Path\n"
            "def read_file():\n"
            "    return Path('input.csv').read_text()\n"
            "def write_file():\n"
            "    Path('output.csv').write_text('data')\n"
        )

        result = analyze_source(
            source,
            "scripts.reader",
            {}
        )

        detected = {
            item["call"]
            for item in result["file_operations"]
        }

        self.assertIn(
            "Path.read_text",
            detected
        )

        self.assertIn(
            "Path.write_text",
            detected
        )

    def test_subprocess_arguments_are_preserved(self):

        source = (
            "import subprocess\n"
            "import sys\n"
            "from pathlib import Path\n"
            "def prepare():\n"
            "    script = Path('scripts/prepare_canonical_inputs.py')\n"
            "    subprocess.run([sys.executable, str(script)], check=True)\n"
        )

        result = analyze_source(
            source,
            "scripts.example",
            {}
        )

        self.assertEqual(
            len(result["process_operations"]),
            1
        )

        operation = result["process_operations"][0]

        self.assertEqual(
            operation["call"],
            "subprocess.run"
        )

        self.assertIn(
            "str(script)",
            operation["arguments_ast"]
        )

        self.assertEqual(
            operation["resolved_targets"],
            [
                {
                    "kind": "script_path",
                    "target": "scripts/prepare_canonical_inputs.py"
                }
            ]
        )

        self.assertIn(
            "check",
            operation["keyword_names"]
        )

        self.assertIn(
            "scripts/prepare_canonical_inputs.py",
            result["script_path_literals"]
        )

    def test_subprocess_targets_are_traversed(self):

        with tempfile.TemporaryDirectory() as tmp:

            root = Path(tmp)

            (root / "scripts").mkdir()
            (root / "analysis").mkdir()

            (root / "Dockerfile").write_text(
                'ENTRYPOINT ["python", "-m", "scripts.entry"]\n',
                encoding="utf-8"
            )

            (root / "scripts" / "__init__.py").write_text(
                "",
                encoding="utf-8"
            )

            (root / "analysis" / "__init__.py").write_text(
                "",
                encoding="utf-8"
            )

            (root / "scripts" / "entry.py").write_text(
                "import subprocess\n"
                "import sys\n"
                "from pathlib import Path\n"
                "def run():\n"
                "    child = Path('scripts/child.py')\n"
                "    subprocess.run([sys.executable, '-m', "
                "'scripts.worker'], check=True)\n"
                "    subprocess.run([sys.executable, "
                "str(child)], check=True)\n",
                encoding="utf-8"
            )

            (root / "scripts" / "worker.py").write_text(
                "from analysis.leaf import value\n",
                encoding="utf-8"
            )

            (root / "scripts" / "child.py").write_text(
                "from analysis.leaf import value\n",
                encoding="utf-8"
            )

            (root / "analysis" / "leaf.py").write_text(
                "def value():\n"
                "    return 1\n",
                encoding="utf-8"
            )

            result = build_inventory(
                root,
                "c" * 40
            )

            self.assertIn(
                "scripts.worker",
                result["modules"]
            )

            self.assertIn(
                "scripts.child",
                result["modules"]
            )

            self.assertIn(
                "analysis.leaf",
                result["modules"]
            )

            targets = {
                (
                    item["target_kind"],
                    item["target"]
                )
                for item in result["subprocess_targets"]
            }

            self.assertIn(
                ("module", "scripts.worker"),
                targets
            )

            self.assertIn(
                ("script_path", "scripts/child.py"),
                targets
            )

            self.assertEqual(
                result["unresolved_process_targets"],
                []
            )

    def test_exact_sha_is_preserved(self):

        with tempfile.TemporaryDirectory() as tmp:

            root = Path(tmp)

            (root / "Dockerfile").write_text(
                'ENTRYPOINT ["python", "-m", "scripts.entry"]\n',
                encoding="utf-8"
            )

            (root / "scripts").mkdir()

            (root / "scripts" / "__init__.py").write_text(
                "", encoding="utf-8"
            )

            (root / "scripts" / "entry.py").write_text(
                "def main():\n"
                "    return None\n",
                encoding="utf-8"
            )

            expected = "b" * 40

            result = build_inventory(
                root,
                expected
            )

            self.assertEqual(
                result["source_commit"],
                expected
            )

            self.assertEqual(
                result["analysis_mode"],
                "STATIC_AST_ONLY_NO_IMPORT_EXECUTION"
            )


if __name__ == "__main__":
    unittest.main()
