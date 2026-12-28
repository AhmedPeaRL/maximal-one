from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

MODULE_PATH = Path(__file__).resolve().parents[1] / "analysis" / "generate_real_dataset.py"
SPEC = importlib.util.spec_from_file_location("safe_lorenz_generator", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class SyntheticGeneratorIsolationTests(unittest.TestCase):
    def _make_canonical(self, root: Path) -> tuple[Path, bytes]:
        canonical_dir = root / "real-data"
        canonical_dir.mkdir(parents=True, exist_ok=True)
        canonical = canonical_dir / "sunspots_full.csv"
        original = b"canonical-primary-data-must-not-change\n"
        canonical.write_bytes(original)
        return canonical, original

    def _run_main(self, root: Path, canonical: Path):
        output_dir = root / "real-data" / "synthetic"
        with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
            return MODULE.main(output_dir=output_dir, n=64, dt=0.01)

    def test_import_has_no_file_side_effects(self):
        with tempfile.TemporaryDirectory() as temporary:
            subprocess.run(
                [sys.executable, "-c", f"import runpy; runpy.run_path({str(MODULE_PATH)!r})"],
                cwd=temporary,
                check=True,
            )
            self.assertFalse((Path(temporary) / "real-data").exists())

    def test_generation_is_immutable_and_reader_verifies_hashes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)
            first = self._run_main(root, canonical)
            first_data = first["data_file"].read_bytes()
            second = self._run_main(root, canonical)
            current = MODULE.read_current_generation(root / "real-data" / "synthetic")
            self.assertNotEqual(first["generation_id"], second["generation_id"])
            self.assertEqual(first["data_file"].read_bytes(), first_data)
            self.assertEqual(current["generation_id"], second["generation_id"])
            self.assertEqual(canonical.read_bytes(), original)
            self.assertEqual(current["manifest"]["data_sha256"], MODULE._sha256(current["data_file"].read_bytes()))
            provenance = json.loads(current["provenance_file"].read_text(encoding="utf-8"))
            self.assertTrue(provenance["not_observed_sunspot_data"])
            self.assertFalse(provenance["canonical_sunspot_file_modified"])

    def test_pointer_replace_failure_preserves_previous_current_generation(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)
            first = self._run_main(root, canonical)
            pointer = first["current_pointer"]
            old_pointer_bytes = pointer.read_bytes()
            real_replace = os.replace

            def fail_current_replace(source, destination):
                if Path(destination) == pointer:
                    raise OSError("injected pointer publication failure")
                return real_replace(source, destination)

            with patch.object(MODULE.os, "replace", side_effect=fail_current_replace):
                with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
                    with self.assertRaisesRegex(OSError, "injected pointer publication failure"):
                        MODULE.main(output_dir=root / "real-data" / "synthetic", n=96)

            self.assertEqual(pointer.read_bytes(), old_pointer_bytes)
            current = MODULE.read_current_generation(root / "real-data" / "synthetic")
            self.assertEqual(current["generation_id"], first["generation_id"])
            self.assertEqual(canonical.read_bytes(), original)

    def test_staging_failure_leaves_no_current_pointer(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)
            output_dir = root / "real-data" / "synthetic"
            real_write = MODULE._write_fsynced

            def fail_provenance(path, payload):
                if Path(path).name == MODULE.PROVENANCE_FILENAME:
                    raise OSError("injected provenance staging failure")
                return real_write(path, payload)

            with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
                with patch.object(MODULE, "_write_fsynced", side_effect=fail_provenance):
                    with self.assertRaisesRegex(OSError, "injected provenance staging failure"):
                        MODULE.main(output_dir=output_dir, n=48)

            self.assertFalse((output_dir / MODULE.CURRENT_POINTER_FILENAME).exists())
            generations = output_dir / "generations"
            self.assertEqual(list(generations.iterdir()), [])
            self.assertEqual(canonical.read_bytes(), original)

    def test_generation_rename_failure_preserves_previous_pointer(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)
            first = self._run_main(root, canonical)
            old_pointer = first["current_pointer"].read_bytes()
            with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
                with patch.object(MODULE.os, "rename", side_effect=OSError("injected generation rename failure")):
                    with self.assertRaisesRegex(OSError, "injected generation rename failure"):
                        MODULE.main(output_dir=root / "real-data" / "synthetic", n=80)
            self.assertEqual(first["current_pointer"].read_bytes(), old_pointer)
            current = MODULE.read_current_generation(root / "real-data" / "synthetic")
            self.assertEqual(current["generation_id"], first["generation_id"])
            self.assertEqual(canonical.read_bytes(), original)

    def test_corrupt_data_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, _ = self._make_canonical(root)
            result = self._run_main(root, canonical)
            result["data_file"].write_bytes(b"tampered\n")
            with self.assertRaisesRegex(RuntimeError, "data checksum mismatch"):
                MODULE.read_current_generation(root / "real-data" / "synthetic")

    def test_corrupt_pointer_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, _ = self._make_canonical(root)
            result = self._run_main(root, canonical)
            pointer = json.loads(result["current_pointer"].read_text(encoding="utf-8"))
            pointer["manifest_file"] = "../../real-data/sunspots_full.csv"
            result["current_pointer"].write_text(json.dumps(pointer), encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "unexpected manifest path"):
                MODULE.read_current_generation(root / "real-data" / "synthetic")

    def test_current_pointer_symlink_to_canonical_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)
            output_dir = root / "real-data" / "synthetic"
            output_dir.mkdir(parents=True)
            (output_dir / "current.json").symlink_to(canonical)
            with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
                with self.assertRaises(RuntimeError):
                    MODULE.main(output_dir=output_dir, n=32)
            self.assertEqual(canonical.read_bytes(), original)

    def test_hardlink_current_pointer_to_canonical_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)
            output_dir = root / "real-data" / "synthetic"
            output_dir.mkdir(parents=True)
            pointer = output_dir / "current.json"
            if not hasattr(os, "link"):
                self.skipTest("This Python platform does not expose os.link")
            try:
                os.link(canonical, pointer)
            except OSError as exc:
                self.skipTest(f"Hard links unavailable: {exc}")
            with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
                with self.assertRaises(RuntimeError):
                    MODULE.main(output_dir=output_dir, n=32)
            self.assertEqual(canonical.read_bytes(), original)

    def test_reader_rejects_symlinked_generation_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, _ = self._make_canonical(root)
            result = self._run_main(root, canonical)
            generations = root / "real-data" / "synthetic" / "generations"
            generation = generations / result["generation_id"]
            external = root / "external-generation"
            external.mkdir()
            generation.rename(root / "saved-generation")
            generation.symlink_to(external, target_is_directory=True)
            with self.assertRaisesRegex(RuntimeError, "symlink or non-directory"):
                MODULE.read_current_generation(root / "real-data" / "synthetic")

    def test_generator_rejects_invalid_parameters(self):
        with self.assertRaises(ValueError):
            MODULE.generate_lorenz(n=1)
        with self.assertRaises(ValueError):
            MODULE.generate_lorenz(n=10, dt=0)


    def test_reader_rejects_non_object_pointer_json(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, _ = self._make_canonical(root)
            result = self._run_main(root, canonical)
            result["current_pointer"].write_text("[]", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "must be a JSON object"):
                MODULE.read_current_generation(root / "real-data" / "synthetic")

    def test_reader_rejects_non_object_manifest_json(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, _ = self._make_canonical(root)
            result = self._run_main(root, canonical)
            manifest_path = result["manifest_file"]
            manifest_path.write_text("[]", encoding="utf-8")
            pointer = json.loads(result["current_pointer"].read_text(encoding="utf-8"))
            pointer["manifest_sha256"] = MODULE._sha256(manifest_path.read_bytes())
            result["current_pointer"].write_text(json.dumps(pointer), encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "must be a JSON object"):
                MODULE.read_current_generation(root / "real-data" / "synthetic")

    def test_reader_rejects_provenance_identity_mismatch(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, _ = self._make_canonical(root)
            result = self._run_main(root, canonical)
            provenance_path = result["provenance_file"]
            provenance = json.loads(provenance_path.read_text(encoding="utf-8"))
            provenance["generation_id"] = "0" * 32
            provenance_bytes = (json.dumps(provenance, indent=2, sort_keys=True) + "\n").encode("utf-8")
            provenance_path.write_bytes(provenance_bytes)
            manifest_path = result["manifest_file"]
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["provenance_sha256"] = MODULE._sha256(provenance_bytes)
            manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")
            manifest_path.write_bytes(manifest_bytes)
            pointer = json.loads(result["current_pointer"].read_text(encoding="utf-8"))
            pointer["manifest_sha256"] = MODULE._sha256(manifest_bytes)
            result["current_pointer"].write_text(json.dumps(pointer), encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "Provenance generation identity mismatch"):
                MODULE.read_current_generation(root / "real-data" / "synthetic")

    def test_directory_fsync_failure_reports_visible_pointer(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)
            first = self._run_main(root, canonical)
            real_fsync = MODULE._fsync_directory
            calls = 0

            def fail_after_pointer_replace(directory):
                nonlocal calls
                calls += 1
                if calls == 3:
                    raise OSError("injected output directory fsync failure")
                return real_fsync(directory)

            with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
                with patch.object(MODULE, "_fsync_directory", side_effect=fail_after_pointer_replace):
                    with self.assertRaises(MODULE.PublicationDurabilityUnconfirmed) as caught:
                        MODULE.main(output_dir=root / "real-data" / "synthetic", n=96)

            self.assertTrue(caught.exception.pointer_path.is_file())
            current = MODULE.read_current_generation(root / "real-data" / "synthetic")
            self.assertNotEqual(current["generation_id"], first["generation_id"])
            self.assertEqual(canonical.read_bytes(), original)

    def test_generator_rejects_boolean_and_non_numeric_parameters(self):
        for invalid_n in (True, 2.5, "10"):
            with self.subTest(n=invalid_n):
                with self.assertRaises(ValueError):
                    MODULE.generate_lorenz(n=invalid_n)
        for invalid_dt in (True, "0.01", float("nan"), float("inf"), -0.1):
            with self.subTest(dt=invalid_dt):
                with self.assertRaises(ValueError):
                    MODULE.generate_lorenz(n=10, dt=invalid_dt)

    def test_generator_rejects_symlinked_ancestor_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root / "real-root")
            alias = root / "alias-root"
            try:
                alias.symlink_to(root / "real-root", target_is_directory=True)
            except OSError as exc:
                self.skipTest(f"Directory symlinks unavailable: {exc}")
            with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
                with self.assertRaisesRegex(RuntimeError, "symlink or non-directory"):
                    MODULE.main(output_dir=alias / "real-data" / "synthetic", n=32)
            self.assertEqual(canonical.read_bytes(), original)


    def test_generator_rejects_finite_dt_that_causes_overflow(self):
        with self.assertRaisesRegex(RuntimeError, "non-finite value"):
            MODULE.generate_lorenz(n=10, dt=1e308)

if __name__ == "__main__":
    unittest.main()
