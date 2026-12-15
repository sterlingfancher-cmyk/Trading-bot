from __future__ import annotations

from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import tempfile

import pytest

from trading.accounting import ExecutionSnapshot
from trading.projection_comparison import (
    CapturedProjectionComparisonFixture,
    ProjectionComparisonInvariantError,
    ProjectionInputBinding,
    ProjectionObservation,
    ProjectionParityReceipt,
)
from trading.risk import RiskLimits
from trading.state import (
    AccountingEpochSnapshot,
    CanonicalStateSnapshot,
    PortfolioSnapshot,
    RiskStateSnapshot,
)
from trading.state_store import CanonicalStateStore
from trading.transaction import (
    CanonicalTransactionInvariantError,
    LedgerAppendProof,
    SingleOwnerProjectionTransaction,
)
from trading.valuation import ProtectedMarkSnapshot, ValuationInvariantError


def _current():
    snapshot = CanonicalStateSnapshot(
        portfolio=PortfolioSnapshot(
            cash=1_000.0,
            equity=1_000.0,
            realized_total=0.0,
            realized_today=0.0,
            unrealized_pnl=0.0,
            positions=(),
            accounting_epoch=AccountingEpochSnapshot(
                epoch_id="stable-paper-v5-test",
                baseline_type="verified_flat_successor",
                historical_evidence_archived=True,
                validation_hold=False,
            ),
        ),
        risk=RiskStateSnapshot(
            date="2026-10-01",
            day_start_equity=1_000.0,
            day_peak_equity=1_000.0,
            daily_loss_fraction=0.0,
            intraday_drawdown_fraction=0.0,
            halted=False,
        ),
        execution_ledger_rows=88,
        execution_epoch_rows=0,
        execution_chain_valid=True,
    )
    return CanonicalStateStore.prepare(
        snapshot=snapshot,
        revision=7,
        created_at="2026-10-01 08:00:00 CDT",
    )


def _execution():
    return ExecutionSnapshot(
        sequence=89,
        symbol="SPY",
        event="entry",
        side="long",
        quantity=1.0,
        price=100.0,
        timestamp="2026-10-01 08:01:00 CDT",
        execution_id="execution-89",
    )


def _proof():
    current = _current()
    return LedgerAppendProof(
        previous_total_rows=88,
        next_total_rows=89,
        previous_epoch_rows=0,
        next_epoch_rows=1,
        previous_state_payload_sha256=current.payload_sha256,
        previous_sha256="a" * 64,
        next_sha256="b" * 64,
        appended_execution_ids=("execution-89",),
        chain_valid=True,
    )


def _mark(*, fresh=True):
    return ProtectedMarkSnapshot(
        symbol="SPY",
        price=101.0,
        source="protected-test-mark",
        fresh=fresh,
        plausible=True,
        observed_at="2026-10-01 08:01:01 CDT",
    )


def _limits():
    return RiskLimits(
        max_daily_loss_fraction=0.03,
        max_intraday_drawdown_fraction=0.03,
        hard_realized_loss_fraction=0.02,
    )


def _prepare(**overrides):
    values = {
        "current": _current(),
        "executions": (_execution(),),
        "protected_marks": (_mark(),),
        "ledger": _proof(),
        "risk_date": "2026-10-01",
        "risk_limits": _limits(),
        "created_at": "2026-10-01 08:01:02 CDT",
    }
    values.update(overrides)
    return SingleOwnerProjectionTransaction.prepare(**values)


def test_single_owner_transaction_binds_append_projection_valuation_and_risk():
    receipt = _prepare()
    snapshot = receipt.next_envelope.snapshot()

    assert receipt.previous_revision == 7
    assert receipt.next_envelope.revision == 8
    assert snapshot.execution_ledger_rows == 89
    assert snapshot.execution_epoch_rows == 1
    assert snapshot.execution_chain_valid is True
    assert snapshot.portfolio.cash == pytest.approx(900.0)
    assert snapshot.portfolio.equity == pytest.approx(1_001.0)
    assert snapshot.portfolio.unrealized_pnl == pytest.approx(1.0)
    assert snapshot.portfolio.positions[0].symbol == "SPY"
    assert snapshot.portfolio.positions[0].mark_price == pytest.approx(101.0)
    assert snapshot.risk.date == "2026-10-01"
    assert snapshot.risk.day_start_equity == pytest.approx(1_000.0)
    assert snapshot.risk.day_peak_equity == pytest.approx(1_001.0)
    assert snapshot.risk.halted is False
    assert receipt.to_dict()["appended_execution_ids"] == ("execution-89",)
    assert receipt.runtime_registration is False
    assert receipt.production_state_writes is False
    assert receipt.order_authority is False


def test_preparation_does_not_write_and_candidate_restarts_deterministically():
    receipt = _prepare()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "canonical-state.json"
        assert not path.exists()
        receipt_again = _prepare()
        assert receipt_again.next_envelope.payload_sha256 == receipt.next_envelope.payload_sha256
        assert not path.exists()

        sandbox = CanonicalStateStore(path, sandbox_io_enabled=True)
        sandbox.commit_sandbox(receipt.next_envelope)
        restarted = CanonicalStateStore(
            path, sandbox_io_enabled=True
        ).read_sandbox()
        assert restarted.revision == receipt.next_envelope.revision
        assert restarted.payload_sha256 == receipt.next_envelope.payload_sha256


@pytest.mark.parametrize(
    "drift",
    (
        {"next_total_rows": 90},
        {"next_epoch_rows": 2},
        {"next_sha256": "a" * 64},
        {"chain_valid": False},
    ),
)
def test_ledger_append_proof_rejects_incomplete_or_drifted_evidence(drift):
    with pytest.raises(CanonicalTransactionInvariantError):
        replace(_proof(), **drift)


def test_transaction_rejects_state_start_or_execution_identity_drift():
    with pytest.raises(CanonicalTransactionInvariantError):
        _prepare(ledger=replace(_proof(), previous_total_rows=87, next_total_rows=88))

    with pytest.raises(CanonicalTransactionInvariantError):
        _prepare(ledger=replace(_proof(), previous_state_payload_sha256="c" * 64))

    different = replace(_execution(), execution_id="other-execution")
    with pytest.raises(CanonicalTransactionInvariantError):
        _prepare(executions=(different,))

    skipped = replace(_execution(), sequence=90)
    with pytest.raises(CanonicalTransactionInvariantError):
        _prepare(executions=(skipped,))


def test_transaction_rejects_unprotected_or_duplicate_marks():
    with pytest.raises(CanonicalTransactionInvariantError):
        _prepare(protected_marks=())

    with pytest.raises(CanonicalTransactionInvariantError):
        _prepare(protected_marks=(_mark(), _mark()))

    extra = ProtectedMarkSnapshot(
        symbol="QQQ",
        price=100.0,
        source="protected-test-mark",
        fresh=True,
        plausible=True,
    )
    with pytest.raises(CanonicalTransactionInvariantError):
        _prepare(protected_marks=(_mark(), extra))

    with pytest.raises(ValuationInvariantError):
        _mark(fresh=False)


def test_transaction_descriptor_proves_no_runtime_authority():
    descriptor = SingleOwnerProjectionTransaction.descriptor()
    assert descriptor["ledger_append_must_settle_before_projection"] is True
    assert descriptor["single_next_revision"] is True
    assert descriptor["runtime_registered"] is False
    assert descriptor["production_state_writes"] is False
    assert descriptor["places_orders"] is False
    assert descriptor["changes_strategy"] is False
    assert descriptor["changes_risk_limits"] is False


def _comparison_binding():
    return ProjectionInputBinding.build(
        current=_current(),
        executions=(_execution(),),
        protected_marks=(_mark(),),
        ledger=_proof(),
        risk_date="2026-10-01",
        risk_limits=_limits(),
        created_at="2026-10-01 08:01:02 CDT",
    )


def test_projection_parity_binds_identical_inputs_and_exact_output():
    binding = _comparison_binding()
    receipt = _prepare()
    comparison = ProjectionParityReceipt.compare(
        binding=binding,
        existing=ProjectionObservation(
            role="existing",
            input_sha256=binding.input_sha256,
            receipt=receipt,
        ),
        candidate=ProjectionObservation(
            role="candidate",
            input_sha256=binding.input_sha256,
            receipt=_prepare(),
        ),
    )

    assert comparison.state == "matched"
    assert comparison.discrepancies == ()
    assert len(comparison.comparison_sha256) == 64
    assert comparison.rollback_default_armed is True
    assert comparison.runtime_registration is False
    assert comparison.production_state_writes is False
    assert comparison.order_authority is False
    assert comparison.activation_performed is False


def test_projection_parity_reports_mismatch_and_cannot_be_forged():
    binding = _comparison_binding()
    existing = ProjectionObservation(
        role="existing",
        input_sha256=binding.input_sha256,
        receipt=_prepare(),
    )
    candidate = ProjectionObservation(
        role="candidate",
        input_sha256=binding.input_sha256,
        receipt=replace(_prepare(), risk_version="different-risk-version"),
    )

    comparison = ProjectionParityReceipt.compare(
        binding=binding,
        existing=existing,
        candidate=candidate,
    )
    assert comparison.state == "blocked"
    assert comparison.discrepancies == ("risk_version",)

    with pytest.raises(ProjectionComparisonInvariantError):
        replace(comparison, state="matched")
    with pytest.raises(ProjectionComparisonInvariantError):
        replace(comparison, discrepancies=())
    with pytest.raises(ProjectionComparisonInvariantError):
        replace(comparison, rollback_default_armed=False)


def test_projection_parity_rejects_changed_input_and_authority():
    binding = _comparison_binding()
    receipt = _prepare()
    existing = ProjectionObservation(
        role="existing",
        input_sha256=binding.input_sha256,
        receipt=receipt,
    )

    with pytest.raises(ProjectionComparisonInvariantError):
        ProjectionParityReceipt.compare(
            binding=binding,
            existing=existing,
            candidate=ProjectionObservation(
                role="candidate",
                input_sha256="f" * 64,
                receipt=receipt,
            ),
        )
    with pytest.raises(ProjectionComparisonInvariantError):
        replace(existing, runtime_registration=True)


def test_projection_parity_input_digest_changes_with_any_projection_input():
    original = _comparison_binding()
    changed_mark = ProjectionInputBinding.build(
        current=_current(),
        executions=(_execution(),),
        protected_marks=(replace(_mark(), price=102.0),),
        ledger=_proof(),
        risk_date="2026-10-01",
        risk_limits=_limits(),
        created_at="2026-10-01 08:01:02 CDT",
    )
    assert changed_mark.input_sha256 != original.input_sha256

    descriptor = ProjectionParityReceipt.descriptor()
    assert descriptor["identical_input_digest_required"] is True
    assert descriptor["exact_discrepancies_reported"] is True
    assert descriptor["runtime_registration"] is False

    with pytest.raises(ProjectionComparisonInvariantError):
        replace(original, risk_date="2026-10-02")
    with pytest.raises(ProjectionComparisonInvariantError):
        replace(original, input_sha256="f" * 64)


def _captured_projection_fixture(*, existing_receipt=None, candidate_receipt=None):
    receipt = _prepare()
    return CapturedProjectionComparisonFixture.capture(
        current=_current(),
        executions=(_execution(),),
        protected_marks=(_mark(),),
        ledger=_proof(),
        risk_date="2026-10-01",
        risk_limits=_limits(),
        created_at="2026-10-01 08:01:02 CDT",
        existing_receipt=existing_receipt or receipt,
        candidate_receipt=candidate_receipt or receipt,
        captured_at="2026-12-15 09:10:00 CST",
        source="issue84-disposable-identical-input-capture",
    )


def test_captured_projection_fixture_replays_identical_inputs_and_result():
    fixture = _captured_projection_fixture()
    comparison = fixture.reproduce_comparison()
    exported = fixture.to_dict()

    assert comparison.state == "matched"
    assert comparison.discrepancies == ()
    assert exported["evidence"]["captured_at"] == "2026-12-15 09:10:00 CST"
    assert exported["evidence"]["source"] == (
        "issue84-disposable-identical-input-capture"
    )
    assert exported["runtime_registration"] is False
    assert exported["production_state_writes"] is False
    assert exported["order_authority"] is False
    assert exported["activation_performed"] is False
    restored = CapturedProjectionComparisonFixture.from_dict(exported)
    assert restored.fixture_sha256 == fixture.fixture_sha256
    assert restored.reproduce_comparison().comparison_sha256 == (
        comparison.comparison_sha256
    )


def test_captured_projection_fixture_preserves_exact_mismatch_for_review():
    existing = replace(_prepare(), risk_version="legacy-risk-version")
    fixture = _captured_projection_fixture(existing_receipt=existing)
    comparison = fixture.reproduce_comparison()

    assert comparison.state == "blocked"
    assert comparison.discrepancies == ("risk_version",)


def test_captured_projection_fixture_rejects_tamper_and_nonreproducible_candidate():
    fixture = _captured_projection_fixture()
    payload = json.loads(fixture.evidence_json)
    payload["inputs"]["protected_marks"][0]["price"] = 102.0
    tampered = json.dumps(payload, sort_keys=True, separators=(",", ":"))

    with pytest.raises(ProjectionComparisonInvariantError):
        replace(fixture, evidence_json=tampered)

    payload = json.loads(fixture.evidence_json)
    payload["candidate_receipt"]["risk_version"] = "forged-candidate"
    forged = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    with pytest.raises(ProjectionComparisonInvariantError):
        CapturedProjectionComparisonFixture(
            evidence_json=forged,
            fixture_sha256=sha256(forged.encode("utf-8")).hexdigest(),
        )
    with pytest.raises(ProjectionComparisonInvariantError):
        _captured_projection_fixture(
            candidate_receipt=replace(_prepare(), risk_version="forged-candidate")
        )
    with pytest.raises(ProjectionComparisonInvariantError):
        replace(fixture, runtime_registration=True)
