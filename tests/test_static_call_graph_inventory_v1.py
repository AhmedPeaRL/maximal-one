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
        )

        result = analyze_source(
            source,
            "scripts.reader",
            {}
        )

        self.assertTrue(
            any(
                item["call"] == "Path.read_text"
                for item in result["file_operations"]
            )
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
