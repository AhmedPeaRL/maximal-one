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

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "analysis"
    / "generate_real_dataset.py"
)

SPEC = importlib.util.spec_from_file_location(
    "safe_lorenz_generator",
    MODULE_PATH,
)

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

    def test_module_import_has_no_file_side_effects(self):
        with tempfile.TemporaryDirectory() as temporary:
            subprocess.run(
                [
                    sys.executable,
                    "-c",
                    (
                        "import runpy; "
                        f"runpy.run_path({str(MODULE_PATH)!r})"
                    ),
                ],
                cwd=temporary,
                check=True,
            )

            self.assertFalse(
                (Path(temporary) / "real-data").exists()
            )

    def test_output_is_separated_from_canonical_sunspot_file(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)
            output_dir = root / "real-data" / "synthetic"

            with patch.object(
                MODULE,
                "CANONICAL_SUNSPOT_FILE",
                canonical,
            ):
                result = MODULE.main(
                    output_dir=output_dir,
                    n=128,
                    dt=0.01,
                )

            self.assertEqual(canonical.read_bytes(), original)
            self.assertEqual(
                result["data_file"],
                output_dir / "lorenz_x.csv",
            )
            self.assertTrue(result["data_file"].is_file())
            self.assertTrue(result["provenance_file"].is_file())

            provenance = json.loads(
                result["provenance_file"].read_text(
                    encoding="utf-8"
                )
            )

            self.assertEqual(
                provenance["data_kind"],
                "SYNTHETIC",
            )
            self.assertTrue(
                provenance["not_observed_sunspot_data"]
            )
            self.assertFalse(
                provenance["canonical_sunspot_file_modified"]
            )

    def test_data_output_symlink_to_canonical_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)

            output_dir = root / "real-data" / "synthetic"
            output_dir.mkdir(parents=True)

            data_output = output_dir / "lorenz_x.csv"
            data_output.symlink_to(canonical)

            with patch.object(
                MODULE,
                "CANONICAL_SUNSPOT_FILE",
                canonical,
            ):
                with self.assertRaises(RuntimeError):
                    MODULE.main(output_dir=output_dir, n=32)

            self.assertEqual(canonical.read_bytes(), original)
            self.assertTrue(data_output.is_symlink())

    def test_provenance_symlink_is_rejected_before_data_write(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)

            output_dir = root / "real-data" / "synthetic"
            output_dir.mkdir(parents=True)

            provenance_output = (
                output_dir / "lorenz_x.provenance.json"
            )
            provenance_output.symlink_to(canonical)

            data_output = output_dir / "lorenz_x.csv"

            with patch.object(
                MODULE,
                "CANONICAL_SUNSPOT_FILE",
                canonical,
            ):
                with self.assertRaises(RuntimeError):
                    MODULE.main(output_dir=output_dir, n=32)

            self.assertEqual(canonical.read_bytes(), original)
            self.assertFalse(data_output.exists())
            self.assertTrue(provenance_output.is_symlink())

    def test_hardlink_aliases_are_rejected_for_both_outputs(self):
        for filename in (
            "lorenz_x.csv",
            "lorenz_x.provenance.json",
        ):
            with self.subTest(filename=filename):
                with tempfile.TemporaryDirectory() as temporary:
                    root = Path(temporary)
                    canonical, original = self._make_canonical(root)

                    output_dir = root / "real-data" / "synthetic"
                    output_dir.mkdir(parents=True)

                    aliased_output = output_dir / filename

                    try:
                        os.link(canonical, aliased_output)
                    except OSError as exc:
                        self.skipTest(
                            f"Hard links unavailable in this environment: {exc}"
                        )

                    with patch.object(
                        MODULE,
                        "CANONICAL_SUNSPOT_FILE",
                        canonical,
                    ):
                        with self.assertRaises(RuntimeError):
                            MODULE.main(
                                output_dir=output_dir,
                                n=32,
                            )

                    self.assertEqual(
                        canonical.read_bytes(),
                        original,
                    )

    def test_identity_check_errors_fail_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            canonical, original = self._make_canonical(root)

            output_dir = root / "real-data" / "synthetic"
            output_dir.mkdir(parents=True)

            data_output = output_dir / "lorenz_x.csv"
            existing_bytes = b"existing-output-must-remain-unchanged\n"
            data_output.write_bytes(existing_bytes)

            with patch.object(
                MODULE,
                "CANONICAL_SUNSPOT_FILE",
                canonical,
            ):
                with patch.object(
                    MODULE.os.path,
                    "samefile",
                    side_effect=PermissionError(
                        "simulated identity-check failure"
                    ),
                ):
                    with self.assertRaisesRegex(
                        RuntimeError,
                        "Cannot verify output destination identity",
                    ):
                        MODULE.main(
                            output_dir=output_dir,
                            n=32,
                        )

            self.assertEqual(canonical.read_bytes(), original)
            self.assertEqual(data_output.read_bytes(), existing_bytes)

    def test_generator_rejects_invalid_parameters(self):
        with self.assertRaises(ValueError):
            MODULE.generate_lorenz(n=1)

        with self.assertRaises(ValueError):
            MODULE.generate_lorenz(n=10, dt=0)


if __name__ == "__main__":
    unittest.main()
