import math
import unittest

from analysis.hcm_cstar_dgp_preflight import CHANNELS, SCENARIOS, generate_dataset


class HCMCStarDGPPreflightTests(unittest.TestCase):
    def test_all_scenarios_are_synthetic_and_schema_valid(self):
        for scenario in SCENARIOS:
            with self.subTest(scenario=scenario):
                result = generate_dataset(scenario, n_subjects=2, sessions=1, timepoints=3)
                self.assertTrue(result["synthetic_only"])
                self.assertFalse(result["human_data"])
                self.assertFalse(result["consciousness_estimate"])
                self.assertEqual(len(result["records"]), 6)
                self.assertEqual(result["schema"], "HCM_CSTAR_SYNTHETIC_DGP_PREFLIGHT_V0_1")

    def test_seed_reproducibility(self):
        a = generate_dataset("DGP-1", seed=17, n_subjects=2, sessions=1, timepoints=3)
        b = generate_dataset("DGP-1", seed=17, n_subjects=2, sessions=1, timepoints=3)
        self.assertEqual(a, b)

    def test_categorical_intensity_and_content_are_undefined_when_e_zero(self):
        result = generate_dataset("DGP-1", seed=1, n_subjects=3, sessions=1, timepoints=8)
        for row in result["records"]:
            if row["E_truth"] == 0:
                self.assertIsNone(row["I_truth"])
                self.assertIsNone(row["D_truth"])
                self.assertEqual(row["I_g"], 0.0)
                self.assertEqual(row["D_g"], [0.0, 0.0])

    def test_alternative_scenarios_do_not_claim_target_latent_truth(self):
        for scenario in ("DGP-2", "DGP-4", "DGP-5", "DGP-6", "DGP-8"):
            result = generate_dataset(scenario, n_subjects=1, sessions=1, timepoints=2)
            self.assertFalse(result["target_latent_generated"])
            self.assertIsNone(result["records"][0]["E_truth"])

    def test_missingness_is_not_zero_imputation(self):
        result = generate_dataset("DGP-9", seed=4, n_subjects=8, sessions=1, timepoints=8, missingness="mcar")
        missing = [r for r in result["records"] if not all(r["O"])]
        self.assertTrue(missing)
        for row in missing:
            for x, observed in zip(row["X"], row["O"]):
                if not observed:
                    self.assertIsNone(x)

    def test_quality_metadata_is_channel_aligned_and_bounded(self):
        result = generate_dataset(
            "DGP-9",
            seed=23,
            n_subjects=2,
            sessions=1,
            timepoints=4,
            missingness="mcar",
        )

        for row in result["records"]:
            self.assertEqual(row["channel_names"], list(CHANNELS))
            self.assertEqual(len(row["Q"]), len(CHANNELS))
            self.assertEqual(len(row["X"]), len(CHANNELS))
            self.assertEqual(len(row["O"]), len(CHANNELS))
            self.assertEqual(len(row["M"]), len(CHANNELS))
            self.assertEqual(row["M"], [not observed for observed in row["O"]])

            for quality in row["Q"]:
                self.assertIsInstance(quality, (int, float))
                self.assertFalse(isinstance(quality, bool))
                self.assertTrue(math.isfinite(quality))
                self.assertGreaterEqual(quality, 0.2)
                self.assertLessEqual(quality, 1.0)

            for value, observed in zip(row["X"], row["O"]):
                self.assertEqual(observed, value is not None)

    def test_mar_and_mnar_are_explicitly_labeled(self):
        for mechanism in ("mar", "mnar"):
            result = generate_dataset("DGP-9", n_subjects=2, sessions=1, timepoints=3, missingness=mechanism)
            self.assertEqual(result["missingness_mechanism"], mechanism)

    def test_temporal_misalignment_lags_are_recorded(self):
        result = generate_dataset("DGP-10", n_subjects=1, sessions=1, timepoints=4)
        self.assertEqual(result["records"][0]["channel_lags"], [0, 1, 2, 0, 1, 2])

    def test_estimator_and_recovery_are_explicitly_not_performed(self):
        result = generate_dataset("DGP-1", n_subjects=1, sessions=1, timepoints=2)
        self.assertFalse(result["estimator_selected"])
        self.assertFalse(result["parameter_recovery_performed"])

    def test_dimensions_reject_bool_float_and_nonpositive_values(self):
        invalid_cases = (
            {"n_subjects": True},
            {"n_subjects": 1.5},
            {"sessions": False},
            {"sessions": 0},
            {"timepoints": -1},
        )

        for kwargs in invalid_cases:
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    generate_dataset("DGP-1", **kwargs)

    def test_seed_rejects_bool_and_non_integer_values(self):
        for seed in (True, 1.5, "17"):
            with self.subTest(seed=seed):
                with self.assertRaises(ValueError):
                    generate_dataset("DGP-1", seed=seed)
                    
    def test_invalid_inputs_fail_closed(self):
        with self.assertRaises(ValueError):
            generate_dataset("DGP-99")
        with self.assertRaises(ValueError):
            generate_dataset("DGP-1", n_subjects=0)
        with self.assertRaises(ValueError):
            generate_dataset("DGP-9", missingness="unknown")


if __name__ == "__main__":
    unittest.main()
