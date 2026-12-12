import hashlib
import unittest
import copy

from experiments.hcm_o1.simulator_v1 import (
    SCENARIOS,
    canonical_json,
    detect_timestamp_perturbations,
    generate_evidence,
    validate_replay_markers,
    validate_transition_components,
)


class SyntheticSimulationV1Tests(unittest.TestCase):
    def setUp(self):
        self.evidence = generate_evidence(
            seed=42,
            ticks=128,
            source_commit="a" * 40,
        )
        self.by_scenario = {
            item["scenario_id"]: item
            for item in self.evidence["scenario_results"]
        }

    def test_same_seed_and_configuration_reproduce_event_digests(self):
        other = generate_evidence(
            seed=42,
            ticks=128,
            source_commit="b" * 40,
        )

        left = [
            item["event_sequence_digest"]
            for item in self.evidence["scenario_results"]
        ]
        right = [
            item["event_sequence_digest"]
            for item in other["scenario_results"]
        ]

        self.assertEqual(left, right)
        self.assertEqual(
            self.evidence["configuration_digest_sha256"],
            other["configuration_digest_sha256"],
        )

    def test_different_seeds_do_not_reuse_all_event_digests(self):
        other = generate_evidence(
            seed=43,
            ticks=128,
            source_commit="a" * 40,
        )

        left = [
            item["event_sequence_digest"]
            for item in self.evidence["scenario_results"]
        ]
        right = [
            item["event_sequence_digest"]
            for item in other["scenario_results"]
        ]

        self.assertNotEqual(left, right)

    def test_ticks_are_strictly_increasing_within_each_scenario(self):
        for result in self.evidence["scenario_results"]:
            ticks = [
                event["tick"]
                for event in result["events"]
            ]

            self.assertEqual(ticks, sorted(ticks))
            self.assertEqual(len(ticks), len(set(ticks)))

    def test_environment_changes_are_explained_by_action_and_exogenous_input(self):
        for result in self.evidence["scenario_results"]:
            for event in result["events"]:
                if event["event_type"] == "REPLAYED_EVENT_MARKER":
                    continue

                expected = round(
                    event["environment_state_before"]
                    + 0.10 * event["action_payload"]["action"]
                    + event["exogenous_perturbation"],
                    6,
                )

                self.assertEqual(
                    event["environment_state_after"],
                    expected,
                )

    def test_exogenous_perturbations_are_separately_recorded(self):
        for result in self.evidence["scenario_results"]:
            for event in result["events"]:
                self.assertIn("exogenous_perturbation", event)
                self.assertIn("action_payload", event)

    def test_s0_has_no_report_input_in_action_policy(self):
        inputs = self.by_scenario[
            "S0_NULL_NO_REPORT_TO_ACTION_EFFECT"
        ]["action_policy_inputs"]

        self.assertNotIn("report_value", inputs)

    def test_s1_declares_report_input_in_action_policy(self):
        inputs = self.by_scenario[
            "S1_ACTION_MEDIATED_REPORT_EFFECT"
        ]["action_policy_inputs"]

        self.assertIn("report_value", inputs)

    def test_s2_preserves_common_driver_without_direct_report_input(self):
        result = self.by_scenario["S2_COMMON_DRIVER_ONLY"]
        inputs = result["action_policy_inputs"]

        self.assertIn("common_driver", inputs)
        self.assertNotIn("report_value", inputs)

        self.assertTrue(all(
            "synthetic_common_driver" in event
            for event in result["events"]
        ))

    def test_s3_is_one_directional_and_does_not_feed_report_to_action(self):
        inputs = self.by_scenario[
            "S3_ENVIRONMENT_TO_REPORT_ONLY"
        ]["action_policy_inputs"]

        self.assertNotIn("report_value", inputs)

    def test_s4_retains_missing_reports_explicitly(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        missing = [
            event for event in result["events"]
            if event["measurement_quality"].startswith(
                "MISSING_REPORT"
            )
        ]

        self.assertGreater(len(missing), 0)
        self.assertTrue(all(
            event["report_value"] is None
            for event in missing
        ))

    def test_s4_duplicate_replay_markers_are_explicit_and_detectable(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        markers = [
            event for event in result["events"]
            if event["event_type"] == "REPLAYED_EVENT_MARKER"
        ]

        self.assertGreater(len(markers), 0)
        self.assertTrue(all(
            event.get("duplicate_of")
            for event in markers
        ))
        self.assertEqual(
            result["duplicate_markers_detected"],
            len(markers),
        )

    def test_s4_timestamp_perturbations_are_explicit(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        perturbed = [
            event for event in result["events"]
            if "TIMESTAMP_PERTURBATION"
            in event["measurement_quality"]
        ]

        self.assertGreater(len(perturbed), 0)

    def test_event_digests_validate(self):
        for result in self.evidence["scenario_results"]:
            for event in result["events"]:
                payload = dict(event)
                expected = payload.pop("event_digest")

                actual = hashlib.sha256(
                    canonical_json(payload)
                ).hexdigest()

                self.assertEqual(actual, expected)

    def test_all_output_is_synthetic_only_and_has_no_human_data(self):
        self.assertTrue(self.evidence["synthetic_only"])
        self.assertEqual(self.evidence["human_participants"], 0)
        self.assertFalse(self.evidence["human_data_collection"])
        self.assertFalse(
            self.evidence["confirmatory_analysis_authorized"]
        )
        self.assertFalse(
            self.evidence["scientific_claim_promotion_authorized"]
        )

        for result in self.evidence["scenario_results"]:
            for event in result["events"]:
                self.assertNotIn("participant_id", event)
                self.assertNotIn("email", event)

    def test_exactly_five_required_scenarios_are_present(self):
        self.assertEqual(
            tuple(
                item["scenario_id"]
                for item in self.evidence["scenario_results"]
            ),
            SCENARIOS,
        )

    def test_invalid_source_commit_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_evidence(
                seed=42,
                ticks=128,
                source_commit="not-a-sha",
            )

    def test_action_and_exogenous_transitions_are_distinct(self):
        for result in self.evidence["scenario_results"]:
            for event in result["events"]:
                components = event["transition_components"]

                self.assertEqual(
                    [item["event_type"] for item in components],
                    [
                        "ACTION_TRANSITION",
                        "EXOGENOUS_PERTURBATION",
                    ],
                )

                action_event, exogenous_event = components

                expected_action_state = round(
                    event["environment_state_before"]
                    + 0.10 * event["action_payload"]["action"],
                    6,
                )

                self.assertEqual(
                    action_event["state_before"],
                    event["environment_state_before"],
                )

                self.assertEqual(
                    action_event["state_after"],
                    expected_action_state,
                )

                self.assertEqual(
                    exogenous_event["state_before"],
                    action_event["state_after"],
                )

                self.assertEqual(
                    exogenous_event["perturbation"],
                    event["exogenous_perturbation"],
                )

                self.assertEqual(
                    exogenous_event["state_after"],
                    event["environment_state_after"],
                )

    def test_s4_timestamp_perturbations_are_detected_from_values(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        detected = detect_timestamp_perturbations(
            result["events"]
        )

        self.assertEqual(
            len(detected),
            result["timestamp_perturbations"],
        )

        detected_ids = {
            item["event_id"] for item in detected
        }

        flagged_ids = {
            event["event_id"]
            for event in result["events"]
            if "TIMESTAMP_PERTURBATION"
            in event["measurement_quality"]
        }

        self.assertEqual(detected_ids, flagged_ids)

    def test_s4_replay_markers_match_original_payloads(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        self.assertEqual(
            validate_replay_markers(result["events"]),
            result["duplicate_markers_detected"],
        )

    def test_invalid_replay_reference_is_rejected(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        altered = [
            dict(event)
            for event in result["events"]
        ]

        marker = next(
            event for event in altered
            if event["event_type"] == "REPLAYED_EVENT_MARKER"
        )

        marker["duplicate_of"] = "missing-original-event"

        with self.assertRaises(ValueError):
            validate_replay_markers(altered)

    def test_tick_bounds_are_enforced(self):
        with self.assertRaises(ValueError):
            generate_evidence(
                seed=42,
                ticks=1,
                source_commit="a" * 40,
            )

    def test_replay_marker_rejects_transition_component_tampering(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        altered = copy.deepcopy(result["events"])

        marker = next(
            event for event in altered
            if event["event_type"] == "REPLAYED_EVENT_MARKER"
        )

        marker["transition_components"][0]["action"] = 99

        with self.assertRaisesRegex(
            ValueError,
            "REPLAY_MARKER_PAYLOAD_MISMATCH:transition_components",
        ):
            validate_replay_markers(altered)

    def test_replay_marker_rejects_self_reference(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        altered = copy.deepcopy(result["events"])

        marker = next(
            event for event in altered
            if event["event_type"] == "REPLAYED_EVENT_MARKER"
        )

        marker["duplicate_of"] = marker["event_id"]

        with self.assertRaisesRegex(
            ValueError,
            "REPLAY_MARKER_SELF_REFERENCE",
        ):
            validate_replay_markers(altered)

    def test_replay_marker_cannot_reference_another_marker(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        altered = copy.deepcopy(result["events"])

        markers = [
            event for event in altered
            if event["event_type"] == "REPLAYED_EVENT_MARKER"
        ]

        markers[1]["duplicate_of"] = markers[0]["event_id"]

        with self.assertRaisesRegex(
            ValueError,
            "REPLAY_MARKER_CHAIN_NOT_ALLOWED",
        ):
            validate_replay_markers(altered)

    def test_duplicate_event_ids_are_rejected(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        altered = copy.deepcopy(result["events"])
        altered.append(copy.deepcopy(altered[0]))

        with self.assertRaisesRegex(
            ValueError,
            "DUPLICATE_EVENT_ID",
        ):
            validate_replay_markers(altered)

    def test_transition_component_validator_accepts_all_events(self):
        for result in self.evidence["scenario_results"]:
            self.assertEqual(
                validate_transition_components(result["events"]),
                result["event_count"],
            )

    def test_replay_marker_preserves_original_transition_components(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        by_id = {
            event["event_id"]: event
            for event in result["events"]
        }

        markers = [
            event for event in result["events"]
            if event["event_type"] == "REPLAYED_EVENT_MARKER"
        ]

        self.assertGreater(len(markers), 0)

        for marker in markers:
            original = by_id[marker["duplicate_of"]]

            self.assertEqual(
                marker["transition_components"],
                original["transition_components"],
            )

    def test_replay_markers_do_not_inherit_timestamp_anomalies(self):
        result = self.by_scenario[
            "S4_MEASUREMENT_NOISE_AND_MISSINGNESS"
        ]

        marker_ids = {
            event["event_id"]
            for event in result["events"]
            if event["event_type"] == "REPLAYED_EVENT_MARKER"
        }

        detected_ids = {
            item["event_id"]
            for item in detect_timestamp_perturbations(
                result["events"]
            )
        }

        self.assertTrue(marker_ids.isdisjoint(detected_ids))


if __name__ == "__main__":
    unittest.main()
