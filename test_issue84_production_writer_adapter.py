from dataclasses import replace

import pytest

from test_issue84_ledger_evidence_adapter import _durable_intent_fixture
from trading.ledger_writer import SandboxLedgerIntentWriter
from trading.ledger_writer_contract import (
    LedgerIntentWriter,
    ProductionWriterContractError,
    ProductionWriterCutoverContract,
)
from trading.production_ledger_writer_adapter import (
    ProductionLedgerIntentWriterAdapter,
    ProductionLedgerWriterAdapterError,
)


def _adapter(tmp_path, *, enabled=False):
    writer = SandboxLedgerIntentWriter(
        tmp_path / "ledger.jsonl", sandbox_io_enabled=True
    )
    return ProductionLedgerIntentWriterAdapter(
        writer, sandbox_rehearsal_io_enabled=enabled
    )


def test_adapter_implements_contract_but_remains_default_disabled(tmp_path):
    adapter = _adapter(tmp_path)
    assert isinstance(adapter, LedgerIntentWriter)
    assert adapter.runtime_registered is False
    assert adapter.production_write_enabled is False
    assert adapter.places_orders is False

    contract = ProductionWriterCutoverContract.inspect(adapter)
    assert contract.candidate_interface.endswith("ProductionLedgerIntentWriterAdapter")
    assert "production_adapter_implementation" not in contract.blockers
    assert "production_backend_binding" in contract.blockers
    assert "independent_cutover_review" in contract.blockers
    assert "runtime_single_writer_registration" in contract.blockers
    assert contract.production_adapter_implemented is True
    assert contract.production_backend_bound is False

    _, state, intent, record = _durable_intent_fixture(tmp_path)
    with pytest.raises(PermissionError, match="adapter is disabled"):
        adapter.append_intent(intent, record, state)
    assert (tmp_path / "ledger.jsonl").read_text().count("\n") == 1


def test_adapter_rehearsal_preserves_exact_append_and_restart_idempotency(tmp_path):
    _, state, intent, record = _durable_intent_fixture(tmp_path)
    first = _adapter(tmp_path, enabled=True).append_intent(
        intent, record, state
    )
    restarted = _adapter(tmp_path, enabled=True).append_intent(
        intent, record, state
    )

    assert first == restarted
    assert first.executions == intent.executions
    assert first.proof.appended_execution_ids == ("execution-2",)
    assert first.production_writes is False
    assert first.runtime_registration is False
    assert first.order_authority is False


def test_adapter_rejects_delegate_with_any_production_authority(tmp_path):
    class DriftedWriter(SandboxLedgerIntentWriter):
        @classmethod
        def descriptor(cls):
            return {
                **SandboxLedgerIntentWriter.descriptor(),
                "production_writer_connected": True,
            }

    with pytest.raises(ProductionLedgerWriterAdapterError, match="non-production"):
        ProductionLedgerIntentWriterAdapter(
            DriftedWriter(tmp_path / "ledger.jsonl", sandbox_io_enabled=True)
        )


def test_adapter_rejects_structural_substitute_even_when_descriptor_is_safe(tmp_path):
    class StructuralSubstitute(SandboxLedgerIntentWriter):
        pass

    with pytest.raises(ProductionLedgerWriterAdapterError, match="exact accepted"):
        ProductionLedgerIntentWriterAdapter(
            StructuralSubstitute(tmp_path / "ledger.jsonl", sandbox_io_enabled=True)
        )


def test_adapter_contract_cannot_drop_backend_binding_blocker(tmp_path):
    contract = ProductionWriterCutoverContract.inspect(_adapter(tmp_path))
    with pytest.raises(ProductionWriterContractError, match="adapter/backend blocker"):
        replace(
            contract,
            blockers=tuple(
                value
                for value in contract.blockers
                if value != "production_backend_binding"
            ),
            contract_sha256="",
        )
