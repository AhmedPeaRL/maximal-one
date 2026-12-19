import importlib.util, json, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from link_crawl import collect_links, canonical_url

spec = importlib.util.spec_from_file_location(
    "browser_entry_graph_audit_v2",
    HERE.parents[1] / "scripts" / "browser_entry_graph_audit_v2.py"
)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class LinkCrawlTests(unittest.TestCase):
    def test_preseeded_local_links_are_not_misclassified_as_external(self):
        origin = "http://127.0.0.1:8123"
        a = origin + "/maximal-one/a/"
        b = origin + "/maximal-one/b/"
        queue = [a]

        local, external = collect_links(
            [a + "#top", b, "https://example.org/"],
            origin,
            "/maximal-one/",
            set(),
            queue
        )

        self.assertEqual(local, [a, b])
        self.assertEqual(external, ["https://example.org/"])
        self.assertEqual(queue, [a, b])
        self.assertEqual(canonical_url(a + "#top"), a)

    def test_already_visited_local_link_is_not_queued_again(self):
        origin = "http://127.0.0.1:8123"
        a = origin + "/maximal-one/a/"

        local, external = collect_links(
            [a], origin, "/maximal-one/", {a}, []
        )

        self.assertEqual(local, [a])
        self.assertEqual(external, [])


class GraphClassificationTests(unittest.TestCase):
    def test_external_fetch_is_not_misreported_as_bare_package(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            audit.ROOT = root
            src = root / "api" / "handler.js"
            src.parent.mkdir()

            result = audit.js_edge(
                src,
                "fetch('https://api.example.test/dispatch')",
                0,
                "fetch-local-resource",
                "'https://api.example.test/dispatch'"
            )

            self.assertEqual(result["classification"], "UNRESOLVED")
            self.assertIn("External URL", result["reason"])
            self.assertNotIn("bare package", result["reason"])

    def test_node_test_builtin_is_resolved_as_node_only(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            audit.ROOT = root
            src = root / "test.js"

            result = audit.js_edge(
                src,
                "import test from 'node:test'",
                0,
                "static-import-or-reexport",
                "'node:test'"
            )

            self.assertEqual(result["classification"], "RESOLVED")
            self.assertEqual(result["resolved_target"], "node:test")
            self.assertIn(
                "not imply browser compatibility",
                result["reason"]
            )

    def test_computed_fetch_remains_dynamic(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            audit.ROOT = root
            src = root / "app.js"

            result = audit.js_edge(
                src,
                "fetch(runtimePath)",
                0,
                "fetch-local-resource",
                "runtimePath"
            )

            self.assertEqual(result["classification"], "DYNAMIC")

    def test_literal_dynamic_import_resolves_target_without_claiming_execution(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            audit.ROOT = root

            src = root / "app.js"
            target = root / "module.js"

            src.write_text(
                "await import('./module.js');",
                encoding="utf-8"
            )
            target.write_text(
                "export const ready = true;",
                encoding="utf-8"
            )

            results = audit.scan_js(src, src.read_text(encoding="utf-8"))
            dynamic_imports = [
                item for item in results
                if item["kind"] == "dynamic-import"
            ]

            self.assertEqual(len(dynamic_imports), 1)
            result = dynamic_imports[0]

            self.assertEqual(result["classification"], "RESOLVED")
            self.assertEqual(result["resolved_target"], "module.js")
            self.assertIn(
                "invocation/execution is not established",
                result["reason"]
            )

    def test_computed_dynamic_import_remains_dynamic(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            audit.ROOT = root
            src = root / "app.js"

            result = audit.scan_js(
                src,
                "const modulePath = './module.js'; "
                "await import(modulePath);"
            )

            dynamic_imports = [
                item for item in result
                if item["kind"] == "dynamic-import"
            ]

            self.assertEqual(len(dynamic_imports), 1)
            self.assertEqual(
                dynamic_imports[0]["classification"],
                "DYNAMIC"
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
