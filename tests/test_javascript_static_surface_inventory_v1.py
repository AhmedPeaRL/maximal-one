import tempfile
import unittest
from pathlib import Path

from scripts.javascript_static_surface_inventory_v1 import (
    analyze_javascript,
    build_inventory,
    extract_html_scripts,
)


class JavaScriptSurfaceInventoryTests(unittest.TestCase):
    def test_comments_and_strings_are_not_counted_as_api_calls(self):
        source = '''
        // fetch("https://example.invalid")
        const text = "eval(fetch)";
        /* WebSocket; child_process.spawn */
        function safe() { return 1; }
        '''
        result = analyze_javascript(source, "safe.js")
        self.assertEqual(result["api_surface_references"], [])

    def test_detects_static_dynamic_and_require_imports(self):
        source = '''
        import { run } from "./worker.js";
        import "./side-effect.mjs";
        export { value } from "./value.js";
        const loaded = import(name);
        const child = require("node:child_process");
        '''
        result = analyze_javascript(source, "src/main.js")
        imports = result["import_references"]
        self.assertIn("./worker.js", [x["specifier"] for x in imports])
        self.assertIn("./side-effect.mjs", [x["specifier"] for x in imports])
        self.assertIn("./value.js", [x["specifier"] for x in imports])
        self.assertTrue(any(x["kind"] == "dynamic_import" and x["specifier"] is None for x in imports))
        self.assertTrue(any(x["kind"] == "require" and x["specifier"] == "node:child_process" for x in imports))
        self.assertEqual(len(result["unresolved_dynamic_references"]), 1)

    def test_detects_bounded_api_surface_categories(self):
        source = '''
        fetch("/state");
        new WebSocket("wss://example.invalid");
        eval("1 + 1");
        process.env.MODE;
        fs.readFileSync("x");
        localStorage.getItem("x");
        new Worker("./worker.js");
        '''
        result = analyze_javascript(source, "surface.js")
        categories = {x["category"] for x in result["api_surface_references"]}
        self.assertTrue({
            "network", "dynamic_code", "process", "filesystem",
            "browser_storage", "workers"
        }.issubset(categories))

    def test_html_script_tags_separate_external_and_inline_scripts(self):
        html = '''
        <html><script src="./app.js"></script>
        <script type="module">
          fetch("/snapshot");
        </script></html>
        '''
        scripts = extract_html_scripts(html)
        self.assertEqual(len(scripts), 2)
        self.assertEqual(scripts[0]["src"], "./app.js")
        self.assertEqual(scripts[1]["src"], None)
        self.assertIn("fetch", scripts[1]["inline"])

    def test_inventory_resolves_local_import_and_records_html_scripts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src").mkdir()
            (root / "src" / "main.js").write_text(
                'import "./worker.js"; fetch("/data");',
                encoding="utf-8",
            )
            (root / "src" / "worker.js").write_text(
                'export const ok = true;',
                encoding="utf-8",
            )
            (root / "index.html").write_text(
                '<script src="./src/main.js"></script>'
                '<script>new Worker("./worker.js");</script>',
                encoding="utf-8",
            )
            report = build_inventory(root, "a" * 40)
            self.assertEqual(report["scope"]["javascript_file_count"], 2)
            self.assertEqual(report["scope"]["html_file_count"], 1)
            self.assertTrue(any(
                edge["local_target"] == "src/worker.js"
                for edge in report["module_references"]
            ))
            self.assertEqual(len(report["html_script_references"]), 1)
            self.assertEqual(report["scan_failures"], [])
            self.assertEqual(
                report["analysis_mode"],
                "BOUNDED_LEXICAL_SCAN_NO_IMPORT_EXECUTION_NO_AST",
            )

    def test_parent_relative_import_is_normalized_and_resolved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            (root / "core").mkdir()
            (root / "tests").mkdir()

            (root / "core" / "target.js").write_text(
                "export const target = true;",
                encoding="utf-8",
            )

            (root / "tests" / "entry.mjs").write_text(
                'import "../core/target.js";',
                encoding="utf-8",
            )

            report = build_inventory(root, "d" * 40)

            self.assertEqual(
                report["unresolved_local_imports"],
                [],
            )

            self.assertTrue(
                any(
                    edge["local_target"] == "core/target.js"
                    for edge in report["module_references"]
                )
            )
            
    def test_unresolved_relative_import_is_not_silently_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "entry.mjs").write_text(
                'import "./missing.js";',
                encoding="utf-8",
            )
            report = build_inventory(root, "b" * 40)
            self.assertEqual(len(report["unresolved_local_imports"]), 1)

    def test_rejects_invalid_commit_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "EXPECTED_COMMIT"):
                build_inventory(Path(tmp), "not-a-sha")

    def test_unterminated_string_is_reported_as_scan_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "broken.js").write_text(
                'const value = "unterminated;',
                encoding="utf-8",
            )
            report = build_inventory(root, "c" * 40)
            self.assertEqual(len(report["scan_failures"]), 1)
            self.assertEqual(report["scan_failures"][0]["path"], "broken.js")


if __name__ == "__main__":
    unittest.main()
