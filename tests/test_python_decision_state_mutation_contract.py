import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from analysis import decision_engine
from analysis import self_healing_executor


class DecisionStateContractTests(unittest.TestCase):
    def valid_signal(self):
        return {
            "valid": True,
            "alpha": 2.0,
            "std": 0.1,
            "z_score": 10.0,
        }

    def test_missing_pressure_fails_closed(self):
        label, action, _score = decision_engine.build_decision(
            self.valid_signal(),
            {"status": "absent", "score": None, "valid": False},
        )

        self.assertEqual(
            label,
            "INSUFFICIENT_PRESSURE_EVIDENCE",
        )
        self.assertEqual(action, "HOLD")

    def test_extremely_large_numeric_input_fails_closed(self):
        signal = decision_engine.compute_signal({
            "spectral_profile": {
                "estimated_alpha": 10**10000,
                "bootstrap_std": 0.1,
            }
        })

        self.assertFalse(signal["valid"])

    def test_non_string_pressure_status_fails_closed(self):
        with patch.object(
            decision_engine,
            "load_json",
            return_value={"evaluation": {"status": ["stable"]}},
        ):
            pressure = decision_engine.load_pressure()

        self.assertFalse(pressure["valid"])
        self.assertEqual(pressure["status"], "invalid")

    def test_contract_enforcement_requires_non_triviality(self):
        signals = {
            "reproducible": True,
            "falsifiable": True,
            "externally_anchored": True,
            "non_trivial": False,
        }

        self.assertEqual(
            decision_engine.enforce_decision("candidate", signals),
            "rejected",
        )

    def test_strong_persistent_candidate_still_holds(self):
        pressure = {
            "status": "stable",
            "score": 0,
            "valid": True,
        }

        with patch.object(
            decision_engine,
            "load_history",
            return_value=[{"z": 3.0}] * 5,
        ):
            label, action, _score = decision_engine.build_decision(
                self.valid_signal(),
                pressure,
            )

        self.assertEqual(
            label,
            "STRONG_PERSISTENT_CANDIDATE",
        )
        self.assertEqual(action, "HOLD")

    def test_main_labels_unverified_candidate_as_rejected_not_decision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            report_path = root / "artifacts" / "canonical_report.json"
            history_path = root / "data" / "decision_history.json"
            output_path = root / "artifacts" / "decision.json"
            pressure_path = root / "artifacts" / "external_pressure.json"

            report_path.parent.mkdir(parents=True)

            report_path.write_text(
                json.dumps({
                    "spectral_profile": {
                        "estimated_alpha": 2.0,
                        "bootstrap_std": 0.1,
                    }
                }),
                encoding="utf-8",
            )

            pressure_path.write_text(
                json.dumps({"evaluation": {"status": "stable"}}),
                encoding="utf-8",
            )

            with patch.object(
                decision_engine, "REPORT_PATH", str(report_path)
            ), patch.object(
                decision_engine, "HISTORY_PATH", str(history_path)
            ), patch.object(
                decision_engine, "OUTPUT_PATH", str(output_path)
            ), patch.object(
                decision_engine, "PRESSURE_PATH", str(pressure_path)
            ):
                decision_engine.main()

            result = json.loads(
                output_path.read_text(encoding="utf-8")
            )

            self.assertEqual(result["decision"], "REJECTED")
            self.assertEqual(
                result["candidate_label"],
                "STRONG_CANDIDATE",
            )
            self.assertEqual(result["action"], "HOLD")
            self.assertFalse(result["decision_authorized"])
            self.assertTrue(result["execution_disabled"])
            self.assertFalse(
                result["market_recommendation_authorized"]
            )
            self.assertEqual(
                result["contract_enforcement"],
                "rejected",
            )
            self.assertIsNone(result["confidence"])
            self.assertEqual(
                result["confidence_status"],
                "NOT_CALIBRATED",
            )
            self.assertTrue(history_path.is_file())

    def test_missing_report_writes_no_decision_or_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            output_path = root / "artifacts" / "decision.json"
            history_path = root / "data" / "decision_history.json"

            with patch.object(
                decision_engine,
                "REPORT_PATH",
                str(root / "missing.json"),
            ), patch.object(
                decision_engine,
                "HISTORY_PATH",
                str(history_path),
            ), patch.object(
                decision_engine,
                "OUTPUT_PATH",
                str(output_path),
            ), patch.object(
                decision_engine,
                "PRESSURE_PATH",
                str(root / "pressure.json"),
            ):
                decision_engine.main()

            self.assertFalse(output_path.exists())
            self.assertFalse(history_path.exists())


class SelfHealingProposalContractTests(unittest.TestCase):
    def run_executor(self, root, action, config=None):
        input_path = root / "artifacts" / "self_healing.json"
        config_path = root / "analysis" / "runtime_config.json"
        output_path = root / "artifacts" / "runtime_config_candidate.json"

        input_path.parent.mkdir(parents=True, exist_ok=True)

        input_path.write_text(
            json.dumps({"healing_signal": {"action": action}}),
            encoding="utf-8",
        )

        if config is not None:
            config_path.parent.mkdir(parents=True, exist_ok=True)
            config_path.write_text(
                json.dumps(config),
                encoding="utf-8",
            )

        with patch.object(
            self_healing_executor, "INPUT_PATH", str(input_path)
        ), patch.object(
            self_healing_executor, "CONFIG_PATH", str(config_path)
        ), patch.object(
            self_healing_executor, "OUTPUT_PATH", str(output_path)
        ):
            self_healing_executor.main()

        return config_path, output_path

    def test_valid_action_writes_proposal_without_mutating_runtime_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            config_path = root / "analysis" / "runtime_config.json"
            config_path.parent.mkdir(parents=True)

            config_path.write_text(
                json.dumps({"min_samples": 1000}),
                encoding="utf-8",
            )

            before = config_path.read_bytes()

            _, output_path = self.run_executor(
                root,
                "increase_sample_size_or_filter_noise",
                {"min_samples": 1000},
            )

            self.assertEqual(config_path.read_bytes(), before)

            proposal = json.loads(
                output_path.read_text(encoding="utf-8")
            )

            self.assertEqual(proposal["status"], "PROPOSAL_ONLY")
            self.assertFalse(proposal["applied"])
            self.assertTrue(proposal["execution_disabled"])
            self.assertEqual(
                proposal["candidate_config"]["min_samples"],
                1500,
            )

    def test_unknown_action_does_not_write_config_or_proposal(self):
        with tempfile.TemporaryDirectory() as tmp:
            config_path, output_path = self.run_executor(
                Path(tmp),
                "maintain_current_state",
            )

            self.assertFalse(config_path.exists())
            self.assertFalse(output_path.exists())

    def test_non_string_action_does_not_raise_or_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            config_path, output_path = self.run_executor(
                Path(tmp),
                ["increase_sample_size_or_filter_noise"],
            )

            self.assertFalse(config_path.exists())
            self.assertFalse(output_path.exists())

    def test_invalid_min_samples_does_not_write_proposal_or_mutate_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            config_path = root / "analysis" / "runtime_config.json"
            config_path.parent.mkdir(parents=True)

            config_path.write_text(
                json.dumps({"min_samples": "1000"}),
                encoding="utf-8",
            )

            before = config_path.read_bytes()

            _, output_path = self.run_executor(
                root,
                "increase_sample_size_or_filter_noise",
                {"min_samples": "1000"},
            )

            self.assertEqual(config_path.read_bytes(), before)
            self.assertFalse(output_path.exists())

    def test_missing_input_does_not_create_config_or_proposal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            input_path = root / "missing.json"
            config_path = root / "analysis" / "runtime_config.json"
            output_path = root / "artifacts" / "runtime_config_candidate.json"

            with patch.object(
                self_healing_executor, "INPUT_PATH", str(input_path)
            ), patch.object(
                self_healing_executor, "CONFIG_PATH", str(config_path)
            ), patch.object(
                self_healing_executor, "OUTPUT_PATH", str(output_path)
            ):
                self_healing_executor.main()

            self.assertFalse(config_path.exists())
            self.assertFalse(output_path.exists())


if __name__ == "__main__":
    unittest.main()
