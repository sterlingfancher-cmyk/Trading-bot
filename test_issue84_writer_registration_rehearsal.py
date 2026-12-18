from dataclasses import replace

import pytest

from test_issue84_single_owner_transaction import (
    _captured_projection_fixture,
    _current,
    _prepare,
)
from trading.ledger_writer import SandboxLedgerIntentWriter
from trading.ledger_writer_contract import ProductionWriterCutoverContract
from trading.production_ledger_writer_adapter import ProductionLedgerIntentWriterAdapter
from trading.production_ledger_backend import ProductionLedgerBackendBinding
from trading.state_store import CanonicalStateStore
from trading.writer_registration_rehearsal import (
    WriterRegistrationRehearsalError,
    WriterRegistrationRollbackRehearsal,
)


def _rollback_receipt(tmp_path):
    store = CanonicalStateStore(
        tmp_path / "canonical-state.json", sandbox_io_enabled=True
    )
    store.commit_sandbox(_current())
    return store.run_rollback_drill_sandbox(
        tmp_path / "rollback-baseline.json",
        canary_envelope=_prepare().next_envelope,
        restored_created_at="2026-12-16 09:02:00 CST",
    )


def _rehearsal(tmp_path, *, fixture=None, rollback_receipt=None):
    contract = ProductionWriterCutoverContract.inspect(
        SandboxLedgerIntentWriter(
            tmp_path / "ledger.jsonl", sandbox_io_enabled=True
        )
    )
    return WriterRegistrationRollbackRehearsal.bind(
        contract=contract,
        fixture=fixture or _captured_projection_fixture(),
        rollback_receipt=rollback_receipt or _rollback_receipt(tmp_path),
    )


def test_rehearsal_binds_projection_coordinator_restart_and_rollback(tmp_path):
    rehearsal = _rehearsal(tmp_path)
    payload = rehearsal.to_dict()

    assert rehearsal.state == "blocked"
    assert rehearsal.fixture_replay_passed is True
    assert rehearsal.restart_idempotency_passed is True
    assert rehearsal.single_writer_exclusivity_passed is True
    assert rehearsal.rollback_switch_default_armed is True
    assert rehearsal.baseline_revision == 7
    assert rehearsal.restored_revision == 9
    assert rehearsal.baseline_payload_sha256 == rehearsal.restored_payload_sha256
    assert set(rehearsal.proven_components) == {
        "captured_projection_fixture_replay",
        "identical_input_projection_comparison",
        "registration_rollback_rehearsal",
        "rollback_switch_default_armed",
        "state_store_commit_coordinator",
    }
    assert set(rehearsal.remaining_blockers) == {
        "independent_cutover_review",
        "production_adapter_implementation",
        "runtime_single_writer_registration",
    }
    assert payload["runtime_registration"] is False
    assert payload["production_writes"] is False
    assert payload["state_store_commit_authority"] is False
    assert payload["order_authority"] is False
    assert payload["activation_performed"] is False


def test_rehearsal_is_deterministic_across_restart(tmp_path):
    fixture = _captured_projection_fixture()
    receipt = _rollback_receipt(tmp_path)
    first = _rehearsal(tmp_path, fixture=fixture, rollback_receipt=receipt)
    restarted = CanonicalStateStore(
        tmp_path / "canonical-state.json", sandbox_io_enabled=True
    ).read_sandbox()
    second = _rehearsal(tmp_path, fixture=fixture, rollback_receipt=receipt)

    assert restarted.revision == receipt.restored_revision
    assert restarted.payload_sha256 == receipt.restored_payload_sha256
    assert first == second
    assert first.rehearsal_sha256 == second.rehearsal_sha256


def test_rehearsal_rejects_mismatch_drift_and_authority(tmp_path):
    mismatch = _captured_projection_fixture(
        existing_receipt=replace(_prepare(), risk_version="legacy-risk-version")
    )
    receipt = _rollback_receipt(tmp_path)

    with pytest.raises(WriterRegistrationRehearsalError, match="projection parity"):
        _rehearsal(tmp_path, fixture=mismatch, rollback_receipt=receipt)
    with pytest.raises(WriterRegistrationRehearsalError, match="captured.*boundary"):
        _rehearsal(
            tmp_path,
            rollback_receipt=replace(
                receipt,
                baseline_revision=8,
                canary_revision=9,
                restored_revision=10,
                archived_baseline_revision=8,
                backup_canary_revision=9,
            ),
        )

    rehearsal = _rehearsal(tmp_path, rollback_receipt=receipt)
    with pytest.raises(WriterRegistrationRehearsalError, match="runtime authority"):
        replace(rehearsal, runtime_registration=True, rehearsal_sha256="")
    with pytest.raises(WriterRegistrationRehearsalError, match="digest mismatch"):
        replace(rehearsal, rehearsal_sha256="f" * 64)


def test_rehearsal_descriptor_is_inactive():
    descriptor = WriterRegistrationRollbackRehearsal.descriptor()
    assert descriptor["captured_fixture_required"] is True
    assert descriptor["typed_rollback_receipt_required"] is True
    assert descriptor["rollback_switch_default_armed"] is True
    assert descriptor["runtime_registration"] is False
    assert descriptor["production_writes"] is False
    assert descriptor["order_authority"] is False
    assert descriptor["activation_performed"] is False


def test_rehearsal_tracks_backend_binding_after_adapter_implementation(tmp_path):
    adapter = ProductionLedgerIntentWriterAdapter(
        SandboxLedgerIntentWriter(
            tmp_path / "ledger.jsonl", sandbox_io_enabled=True
        )
    )
    rehearsal = WriterRegistrationRollbackRehearsal.bind(
        contract=ProductionWriterCutoverContract.inspect(adapter),
        fixture=_captured_projection_fixture(),
        rollback_receipt=_rollback_receipt(tmp_path),
    )

    assert "production_adapter_implementation" not in rehearsal.remaining_blockers
    assert "production_backend_binding" in rehearsal.remaining_blockers
    assert rehearsal.runtime_registration is False
    assert rehearsal.production_writes is False


def test_rehearsal_accepts_observational_backend_binding_without_activation(
    tmp_path,
):
    adapter = ProductionLedgerIntentWriterAdapter(
        SandboxLedgerIntentWriter(
            tmp_path / "ledger.jsonl", sandbox_io_enabled=True
        ),
        backend_binding=ProductionLedgerBackendBinding.observe_current_owner(),
    )
    rehearsal = WriterRegistrationRollbackRehearsal.bind(
        contract=ProductionWriterCutoverContract.inspect(adapter),
        fixture=_captured_projection_fixture(),
        rollback_receipt=_rollback_receipt(tmp_path),
    )

    assert rehearsal.production_adapter_implemented is True
    assert rehearsal.production_backend_bound is True
    assert rehearsal.production_backend_binding_sha256
    assert "production_adapter_implementation" not in rehearsal.remaining_blockers
    assert "production_backend_binding" not in rehearsal.remaining_blockers
    assert set(rehearsal.remaining_blockers) == {
        "independent_cutover_review",
        "runtime_single_writer_registration",
    }
    assert rehearsal.runtime_registration is False
    assert rehearsal.production_writes is False
    assert rehearsal.state_store_commit_authority is False
    assert rehearsal.order_authority is False
