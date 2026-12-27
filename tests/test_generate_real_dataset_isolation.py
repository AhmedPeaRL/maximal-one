from __future__ import annotations

import importlib.util
import json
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
    def test_module_import_has_no_file_side_effects(self):
        with tempfile.TemporaryDirectory() as temporary:
            subprocess.run(
                [sys.executable, "-c", f"import runpy; runpy.run_path({str(MODULE_PATH)!r})"],
                cwd=temporary,
                check=True,
            )
            self.assertFalse((Path(temporary) / "real-data").exists())

    def test_output_is_separated_from_canonical_sunspot_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical_dir = root / "real-data"
            canonical_dir.mkdir()
            canonical = canonical_dir / "sunspots_full.csv"
            canonical_bytes = b"canonical-primary-data-must-not-change\n"
            canonical.write_bytes(canonical_bytes)
            output_dir = canonical_dir / "synthetic"

            with patch.object(MODULE, "CANONICAL_SUNSPOT_FILE", canonical):
                result = MODULE.main(output_dir=output_dir, n=128, dt=0.01)

            self.assertEqual(canonical.read_bytes(), canonical_bytes)
            self.assertEqual(result["data_file"], output_dir / "lorenz_x.csv")
            self.assertTrue(result["data_file"].is_file())
            self.assertTrue(result["provenance_file"].is_file())
            provenance = json.loads(result["provenance_file"].read_text())
            self.assertEqual(provenance["data_kind"], "SYNTHETIC")
            self.assertTrue(provenance["not_observed_sunspot_data"])
            self.assertFalse(provenance["canonical_sunspot_file_modified"])

    def test_generator_rejects_invalid_parameters(self):
        with self.assertRaises(ValueError):
            MODULE.generate_lorenz(n=1)
        with self.assertRaises(ValueError):
            MODULE.generate_lorenz(n=10, dt=0)


if __name__ == "__main__":
    unittest.main()
