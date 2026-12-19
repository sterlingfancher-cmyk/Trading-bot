from dataclasses import replace

import pytest

from test_issue84_ledger_evidence_adapter import (
    _durable_intent_fixture,
    _intended_execution,
)
from trading.entrypoint_canary_parity import (
    EntrypointCanaryParityError,
    IndependentEntrypointCanaryParity,
)
from trading.ledger import CanonicalLedgerEvidenceAdapter
from trading.ledger_writer import SandboxLedgerIntentWriter
from trading.risk import RiskLimits
from trading.state_store import CanonicalStateStore
from trading.valuation import ProtectedMarkSnapshot


def _capture(tmp_path):
    tmp_path.mkdir(parents=True, exist_ok=True)
    path, state, intent, record = _durable_intent_fixture(
        tmp_path,
        executions=(_intended_execution(event="entry", price=100.0),),
    )
    observation = SandboxLedgerIntentWriter(
        path, sandbox_io_enabled=True
    ).append_intent(intent, record, state)
    rollback_store = CanonicalStateStore(
        tmp_path / "rollback-state.json", sandbox_io_enabled=True
    )
    rollback_store.commit_sandbox(state)
    return IndependentEntrypointCanaryParity.capture_sandbox(
        current_adapter=CanonicalLedgerEvidenceAdapter(path),
        previous=intent.previous,
        current_state=state,
        executions=observation.executions,
        ledger=observation.proof,
        protected_marks=(
            ProtectedMarkSnapshot(
                symbol="SPY",
                price=101.0,
                source="protected-test-mark",
                fresh=True,
                plausible=True,
                observed_at="2026-10-10 09:00:30 CDT",
            ),
        ),
        risk_date="2026-10-10",
        risk_limits=RiskLimits(
            max_daily_loss_fraction=0.03,
            max_intraday_drawdown_fraction=0.03,
            hard_realized_loss_fraction=0.02,
        ),
        created_at="2026-10-10 09:00:31 CDT",
        rollback_store=rollback_store,
        rollback_archive_path=tmp_path / "rollback-baseline.json",
        restored_created_at="2026-10-10 09:00:32 CDT",
    )


def test_independent_entrypoints_bind_exact_candidate_to_rollback_canary(tmp_path):
    proof = _capture(tmp_path)

    assert proof.current_entrypoint != proof.candidate_entrypoint
    assert proof.current_receipt_sha256 == proof.candidate_receipt_sha256
    assert proof.rollback_canary_payload_sha256 == proof.candidate_payload_sha256
    assert proof.restored_payload_sha256 == proof.baseline_payload_sha256
    assert proof.execution_ids == ("execution-2",)
    assert proof.missing_execution_ids == ()
    assert proof.duplicated_execution_ids == ()
    assert proof.restart_parity_passed is True
    assert proof.single_writer_exclusivity_passed is True
    assert proof.runtime_registration is False
    assert proof.production_writes is False
    assert proof.order_authority is False
    assert proof.activation_performed is False


def test_valid_but_different_canary_fails_closed(tmp_path):
    proof = _capture(tmp_path)
    different_valid_digest = (
        "a" * 64
        if proof.candidate_payload_sha256 != "a" * 64
        else "b" * 64
    )

    with pytest.raises(
        EntrypointCanaryParityError, match="not the exact candidate"
    ):
        replace(
            proof,
            rollback_canary_payload_sha256=different_valid_digest,
            proof_sha256="",
        )


def test_disposable_proof_restarts_deterministically(tmp_path):
    first = _capture(tmp_path / "first")
    second = _capture(tmp_path / "second")

    assert first == second
    assert first.proof_sha256 == second.proof_sha256


def test_descriptor_remains_inactive():
    descriptor = IndependentEntrypointCanaryParity.descriptor()
    assert descriptor["identical_frozen_input_required"] is True
    assert descriptor["exact_candidate_canary_required"] is True
    assert descriptor["runtime_registration"] is False
    assert descriptor["production_writes"] is False
    assert descriptor["order_authority"] is False
    assert descriptor["activation_performed"] is False
