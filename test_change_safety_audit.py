from __future__ import annotations

from pathlib import Path
import unittest
from unittest import mock

from change_safety_audit import (
    classify_paths,
    evaluate_gate,
    planned_regressions,
    run_regressions,
)


class ChangeSafetyAuditTests(unittest.TestCase):
    def test_single_owner_transaction_classifies_every_authority_boundary(self):
        categories, boundaries = classify_paths(
            ("trading/transaction.py", "trading/transaction_journal.py")
        )

        self.assertTrue(
            {
                "state_persistence",
                "accounting_execution",
                "valuation_market_data",
                "risk",
            }.issubset(categories)
        )
        self.assertTrue(
            {"state", "accounting", "execution", "valuation", "risk"}.issubset(
                boundaries
            )
        )
        tests = planned_regressions(("trading/transaction_journal.py",))
        self.assertIn("test_issue84_atomic_transaction_journal.py", tests)

        ledger_tests = planned_regressions(("trading/ledger.py",))
        self.assertIn("test_issue84_ledger_evidence_adapter.py", ledger_tests)

        entrypoint_tests = planned_regressions(
            ("trading/entrypoint_canary_parity.py",)
        )
        self.assertIn("test_issue84_entrypoint_canary_parity.py", entrypoint_tests)

        registration_tests = planned_regressions(
            ("trading/writer_registration_rehearsal.py",)
        )
        self.assertIn(
            "test_issue84_writer_registration_rehearsal.py",
            registration_tests,
        )

        review_tests = planned_regressions(("trading/writer_cutover_review.py",))
        self.assertIn("test_issue84_writer_cutover_review.py", review_tests)

    def test_runner_observability_change_selects_runtime_audits(self) -> None:
        tests = planned_regressions(("fast_self_check_override.py",))
        self.assertIn("test_self_check_runtime_classification.py", tests)
        self.assertIn("test_daily_operational_audit.py", tests)

    def test_seeded_breaking_regression_is_blocked(self) -> None:
        decision = evaluate_gate(
            expected_head="abc123",
            actual_head="abc123",
            paths=("trading/risk.py", "app.py"),
            component_results={
                "targeted_regressions": "success",
                "repository_validation": "success",
                "architecture_contract": "success",
                "typed_configuration": "success",
                "architecture_debt": "failure",
                "startup_smoke": "success",
            },
            new_critical=1,
        )
        self.assertEqual(decision.status, "fail")
        self.assertTrue(any("architecture_debt" in row for row in decision.failures))
        self.assertTrue(any("new_critical=1" in row for row in decision.failures))

    def test_safe_change_passes_when_all_evidence_is_exact_and_green(self) -> None:
        decision = evaluate_gate(
            expected_head="def456",
            actual_head="def456",
            paths=("docs/architecture_notes.md",),
            component_results={
                "targeted_regressions": "success",
                "repository_validation": "success",
                "architecture_contract": "success",
                "typed_configuration": "success",
                "architecture_debt": "success",
                "startup_smoke": "success",
            },
            new_critical=0,
        )
        self.assertEqual(decision.status, "pass")
        self.assertEqual(decision.failures, ())

    def test_stale_audit_head_fails_closed(self) -> None:
        decision = evaluate_gate(
            expected_head="new-head",
            actual_head="old-head",
            paths=("trading/state_store.py",),
            component_results={"startup_smoke": "success"},
            new_critical=0,
        )
        self.assertEqual(decision.status, "fail")
        self.assertFalse(decision.exact_head_match)

    def test_authority_boundary_classification(self) -> None:
        categories, boundaries = classify_paths(
            (
                "app.py",
                "trading/state_store.py",
                "trading/valuation.py",
                "trading/accounting.py",
                "trading/risk.py",
            )
        )
        self.assertIn("runtime_composition", categories)
        for boundary in ("startup_runtime", "state", "valuation", "accounting", "risk"):
            self.assertIn(boundary, boundaries)

    def test_verified_snapshot_provenance_change_selects_focused_regressions(self) -> None:
        for path in (
            "verified_snapshot_provenance_status.py",
            "verified_snapshot_backup_provenance_status.py",
            "verified_snapshot_journal_ledger_provenance_status.py",
        ):
            categories, boundaries = classify_paths((path,))
            tests = planned_regressions((path,))

            self.assertIn("state_persistence", categories)
            self.assertIn("state", boundaries)
            self.assertIn("accounting", boundaries)
            self.assertIn("test_verified_snapshot_provenance_status.py", tests)
            self.assertIn("test_verified_snapshot_backup_provenance_status.py", tests)
            self.assertIn(
                "test_verified_snapshot_journal_ledger_provenance_status.py", tests
            )
            for core_test in (
                "test_architecture_stage_b.py",
                "test_architecture_stage_c.py",
                "test_architecture_stage_d_state_store.py",
                "test_architecture_stage_e_accounting.py",
                "test_architecture_stage_f_canary.py",
            ):
                self.assertIn(core_test, tests)

    def test_day_peak_provenance_change_selects_focused_risk_regression(self) -> None:
        path = "day_peak_provenance_status.py"
        categories, boundaries = classify_paths((path,))
        tests = planned_regressions((path,))

        self.assertIn("risk", categories)
        self.assertIn("risk", boundaries)
        self.assertIn("state", boundaries)
        self.assertIn("test_day_peak_provenance_status.py", tests)
        for core_test in (
            "test_architecture_stage_b.py",
            "test_architecture_stage_c.py",
            "test_architecture_stage_d_state_store.py",
            "test_architecture_stage_e_accounting.py",
            "test_architecture_stage_f_canary.py",
        ):
            self.assertIn(core_test, tests)

    def test_price_integrity_change_selects_exact_quote_regressions(self) -> None:
        path = "paper_exit_price_integrity_guard.py"
        categories, boundaries = classify_paths((path,))
        tests = planned_regressions((path,))

        self.assertIn("valuation_market_data", categories)
        self.assertIn("valuation", boundaries)
        self.assertIn("test_paper_exit_source_price_plausibility.py", tests)
        self.assertIn("tests/test_paper_exit_guard_dynamic_owner.py", tests)
        for core_test in (
            "test_architecture_stage_b.py",
            "test_architecture_stage_c.py",
            "test_architecture_stage_d_state_store.py",
            "test_architecture_stage_e_accounting.py",
            "test_architecture_stage_f_canary.py",
        ):
            self.assertIn(core_test, tests)

    def test_sls_recovery_proof_change_selects_focused_accounting_regression(self) -> None:
        path = "sls_bad_execution_recovery_proof.py"
        categories, boundaries = classify_paths((path,))
        tests = planned_regressions((path,))

        self.assertIn("state_persistence", categories)
        self.assertIn("accounting_execution", categories)
        self.assertIn("risk", categories)
        for boundary in ("state", "accounting", "execution", "risk"):
            self.assertIn(boundary, boundaries)
        self.assertIn("test_sls_bad_execution_recovery_proof.py", tests)
        for core_test in (
            "test_architecture_stage_b.py",
            "test_architecture_stage_c.py",
            "test_architecture_stage_d_state_store.py",
            "test_architecture_stage_e_accounting.py",
            "test_architecture_stage_f_canary.py",
        ):
            self.assertIn(core_test, tests)

    def test_verified_v2_successor_replay_change_selects_focused_regression(self) -> None:
        path = "verified_v2_successor_replay_status.py"
        categories, boundaries = classify_paths((path,))
        tests = planned_regressions((path,))

        self.assertIn("state_persistence", categories)
        self.assertIn("accounting_execution", categories)
        self.assertIn("risk", categories)
        for boundary in ("state", "accounting", "execution", "risk"):
            self.assertIn(boundary, boundaries)
        self.assertIn("test_verified_v2_successor_replay_status.py", tests)
        for core_test in (
            "test_architecture_stage_b.py",
            "test_architecture_stage_c.py",
            "test_architecture_stage_d_state_store.py",
            "test_architecture_stage_e_accounting.py",
            "test_architecture_stage_f_canary.py",
        ):
            self.assertIn(core_test, tests)

    def test_verified_v2_successor_epoch_migration_selects_focused_regression(self) -> None:
        path = "verified_v2_successor_epoch_migration.py"
        categories, boundaries = classify_paths((path,))
        tests = planned_regressions((path,))

        self.assertIn("state_persistence", categories)
        self.assertIn("accounting_execution", categories)
        self.assertIn("risk", categories)
        for boundary in ("state", "accounting", "execution", "risk"):
            self.assertIn(boundary, boundaries)
        self.assertIn("test_verified_v2_successor_epoch_migration.py", tests)
        for core_test in (
            "test_architecture_stage_b.py",
            "test_architecture_stage_c.py",
            "test_architecture_stage_d_state_store.py",
            "test_architecture_stage_e_accounting.py",
            "test_architecture_stage_f_canary.py",
        ):
            self.assertIn(core_test, tests)

    def test_runtime_research_snapshot_change_selects_automatic_capture_regression(self) -> None:
        path = "runtime_research_snapshot.py"
        categories, boundaries = classify_paths((path,))
        tests = planned_regressions((path,))

        self.assertIn("runtime_observability", categories)
        self.assertIn("runtime_observability", boundaries)
        self.assertIn("test_runtime_research_snapshot.py", tests)
        for core_test in (
            "test_architecture_stage_b.py",
            "test_architecture_stage_c.py",
            "test_architecture_stage_d_state_store.py",
            "test_architecture_stage_e_accounting.py",
            "test_architecture_stage_f_canary.py",
        ):
                self.assertIn(core_test, tests)

    def test_cutover_preflight_artifact_change_selects_focused_regression(self) -> None:
        for path in (
            "build_cutover_preflight_artifact.py",
            "test_issue84_cutover_preflight_artifact.py",
        ):
            tests = planned_regressions((path,))
            self.assertIn("test_issue84_cutover_preflight_artifact.py", tests)
            self.assertIn("test_architecture_stage_f_canary.py", tests)

    def test_governed_v5_restart_change_selects_focused_regression(self) -> None:
        for path in (
            "governed_v5_paper_restart.py",
            "market_surge_queue_executor.py",
            "app.py",
        ):
            tests = planned_regressions((path,))
            self.assertIn("test_issue84_governed_v5_paper_restart.py", tests)

    @mock.patch("change_safety_audit.subprocess.run")
    def test_governed_v5_restart_suite_runs_under_pytest(self, run) -> None:
        run_regressions(("governed_v5_paper_restart.py",))
        commands = [call.args[0] for call in run.call_args_list]
        self.assertTrue(
            any(
                command[1:4] == ["-m", "pytest", "-q"]
                and "test_issue84_governed_v5_paper_restart.py" in command
                for command in commands
            )
        )

    def test_exact_head_workflow_installs_pytest_for_pytest_regressions(self) -> None:
        workflow = Path(".github/workflows/change-safety-audit.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            "python -m pip install --disable-pip-version-check pytest",
            workflow,
        )

    def test_shadow_ai_change_selects_complete_shadow_ai_regression_set(self) -> None:
        tests = planned_regressions(("shadow_ai_outcome_memory.py",))

        for shadow_test in (
            "test_shadow_ai_research_contract.py",
            "test_shadow_ai_research_client.py",
            "test_shadow_ai_adversarial_reviewer.py",
            "test_shadow_ai_outcome_memory.py",
            "test_shadow_ai_evidence_store.py",
            "test_shadow_ai_observability.py",
        ):
            self.assertIn(shadow_test, tests)

    def test_state_serialization_change_selects_execution_regressions(self) -> None:
        for path in ("state_io_hardening.py", "cycle_completion_contract.py"):
            tests = planned_regressions((path,))
            self.assertIn("test_issue165_state_serialization.py", tests)
            self.assertIn("test_issue222_canonical_state_parity.py", tests)

    def test_performance_evidence_change_selects_complete_integrity_regressions(self) -> None:
        for path in (
            "daily_performance_scorecard.py",
            "research_evidence/daily_performance_scorecard_2026-10-22.json",
            "performance_audit_lab.py",
            "performance_audit_lab_v2.py",
            "journal_truth.py",
            "ml_pre3a_shadow_validation.py",
            "test_issue167_forward_evidence_integrity.py",
            "test_issue170_performance_atr_integrity.py",
        ):
            tests = planned_regressions((path,))
            self.assertIn("test_daily_performance_scorecard.py", tests)
            self.assertIn("test_issue313_suspect_outcome_exclusion.py", tests)
            self.assertIn("test_issue167_forward_evidence_integrity.py", tests)
            self.assertIn("test_issue170_performance_atr_integrity.py", tests)
            self.assertIn("test_issue193_performance_v2_isolation.py", tests)
            self.assertIn("test_issue196_performance_validation_evidence.py", tests)
            self.assertIn("test_issue202_hold_candidate_validation.py", tests)

    def test_system_sentinel_change_selects_complete_sentinel_regression_set(self) -> None:
        for path in ("system_sentinel.py", "system_sentinel_runtime.py"):
            tests = planned_regressions((path,))
            self.assertIn("test_system_sentinel.py", tests)
            self.assertIn("test_system_sentinel_runtime.py", tests)


if __name__ == "__main__":
    unittest.main()
