from dataclasses import replace

import pytest

from test_issue84_ledger_evidence_adapter import (
    _open_coordinator,
    _row,
    _state,
    _durable_intent_fixture,
    _intended_execution,
    _write,
)
from trading.entrypoint_canary_parity import (
    CoordinatorRecoveryParity,
    EntrypointCanaryParityError,
    IndependentEntrypointCanaryParity,
    Issue84DisposableCutoverProof,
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


def _combined_proof(tmp_path):
    tmp_path.mkdir(parents=True, exist_ok=True)
    ledger_path = tmp_path / "ledger.jsonl"
    _write(ledger_path, (_row("", "execution-1", "entry"),))
    state = _state(total_rows=1, epoch_rows=1)
    store = CanonicalStateStore(
        tmp_path / "canonical-state.json", sandbox_io_enabled=True
    )
    store.commit_sandbox(state)
    adapter = CanonicalLedgerEvidenceAdapter(ledger_path)
    executions = (
        _intended_execution(sequence=2, event="entry", price=100.0),
        _intended_execution(
            sequence=3,
            event="entry",
            price=102.0,
            execution_id="execution-3",
        ),
    )
    intent = adapter.prepare_intent(
        previous=adapter.observe(epoch_id="stable-paper-v5-test"),
        current_state=state,
        executions=executions,
    )
    mark = ProtectedMarkSnapshot(
        symbol="SPY",
        price=101.0,
        source="protected-test-mark",
        fresh=True,
        plausible=True,
        observed_at="2026-10-10 09:00:30 CDT",
    )
    limits = RiskLimits(
        max_daily_loss_fraction=0.03,
        max_intraday_drawdown_fraction=0.03,
        hard_realized_loss_fraction=0.02,
    )
    coordinator = _open_coordinator(tmp_path)
    recovery = CoordinatorRecoveryParity.capture_sandbox(
        coordinator=coordinator,
        intent=intent,
        protected_marks=(mark,),
        risk_date="2026-10-10",
        risk_limits=limits,
        transaction_id="transaction-84-combined",
        recorded_at="2026-10-10 09:00:30 CDT",
        created_at="2026-10-10 09:00:31 CDT",
    )
    append = CanonicalLedgerEvidenceAdapter(ledger_path).prove_append(
        previous=intent.previous,
        current_state=state,
    )
    rollback_store = CanonicalStateStore(
        tmp_path / "rollback-state.json", sandbox_io_enabled=True
    )
    rollback_store.commit_sandbox(state)
    entrypoint = IndependentEntrypointCanaryParity.capture_sandbox(
        current_adapter=CanonicalLedgerEvidenceAdapter(ledger_path),
        previous=intent.previous,
        current_state=state,
        executions=append.executions,
        ledger=append.proof,
        protected_marks=(mark,),
        risk_date="2026-10-10",
        risk_limits=limits,
        created_at="2026-10-10 09:00:31 CDT",
        rollback_store=rollback_store,
        rollback_archive_path=tmp_path / "rollback-baseline.json",
        restored_created_at="2026-10-10 09:00:32 CDT",
    )
    return Issue84DisposableCutoverProof(
        entrypoint=entrypoint,
        coordinator=recovery,
    )


def test_combined_proof_recovers_interruption_and_rejects_competitor(tmp_path):
    proof = _combined_proof(tmp_path)
    recovery = proof.coordinator

    assert recovery.append_interruption_injected is True
    assert recovery.recovery_action == "state_commit_replayed"
    assert recovery.restart_action == "already_committed"
    assert recovery.restart_idempotency_passed is True
    assert recovery.competing_transaction_rejected is True
    assert recovery.recovered_ledger_file_sha256 == (
        recovery.restarted_ledger_file_sha256
    )
    assert recovery.recovered_state_file_sha256 == (
        recovery.restarted_state_file_sha256
    )
    assert recovery.recovered_ledger_file_sha256 == (
        recovery.rejected_ledger_file_sha256
    )
    assert recovery.recovered_state_file_sha256 == (
        recovery.rejected_state_file_sha256
    )
    assert recovery.execution_ids == ("execution-2", "execution-3")
    assert proof.entrypoint.execution_ids == recovery.execution_ids
    assert proof.runtime_registration is False
    assert proof.production_writes is False
    assert proof.order_authority is False
    assert proof.activation_performed is False


def test_combined_proof_is_deterministic_and_fails_closed_on_drift(tmp_path):
    first = _combined_proof(tmp_path / "first")
    second = _combined_proof(tmp_path / "second")

    assert first == second
    assert first.proof_sha256 == second.proof_sha256
    with pytest.raises(
        EntrypointCanaryParityError, match="entrypoint and coordinator"
    ):
        Issue84DisposableCutoverProof(
            entrypoint=first.entrypoint,
            coordinator=replace(
                first.coordinator,
                execution_ids=("other-2", "other-3"),
                proof_sha256="",
            ),
        )
    with pytest.raises(
        EntrypointCanaryParityError, match="restart or competing"
    ):
        replace(
            first.coordinator,
            rejected_state_file_sha256="a" * 64,
            proof_sha256="",
        )
