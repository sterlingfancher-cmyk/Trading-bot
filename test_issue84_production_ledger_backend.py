from dataclasses import replace
from pathlib import Path

import canonical_execution_ledger
import pytest

from trading.ledger_writer import SandboxLedgerIntentWriter
from trading.ledger_writer_contract import ProductionWriterCutoverContract
from trading.production_ledger_backend import (
    BACKEND_LEDGER_FILENAME,
    BACKEND_OWNER,
    ProductionLedgerBackendBinding,
    ProductionLedgerBackendBindingError,
)
from trading.production_ledger_writer_adapter import (
    ProductionLedgerIntentWriterAdapter,
    ProductionLedgerWriterAdapterError,
)


def _bound_adapter(tmp_path):
    return ProductionLedgerIntentWriterAdapter(
        SandboxLedgerIntentWriter(
            tmp_path / "ledger.jsonl", sandbox_io_enabled=True
        ),
        backend_binding=ProductionLedgerBackendBinding.observe_current_owner(),
    )


def test_binding_observes_exact_current_owner_without_ledger_io():
    path = Path(canonical_execution_ledger.LEDGER_FILE)
    existed_before = path.exists()
    size_before = path.stat().st_size if existed_before else None

    first = ProductionLedgerBackendBinding.observe_current_owner()
    restarted = ProductionLedgerBackendBinding.observe_current_owner()

    assert first == restarted
    assert first.backend_owner == BACKEND_OWNER
    assert first.ledger_filename == BACKEND_LEDGER_FILENAME
    assert first.runtime_registered is False
    assert first.production_write_enabled is False
    assert first.state_store_commit is False
    assert first.places_orders is False
    assert first.production_writer_connected is False
    assert first.production_backend_bound is True
    assert first.observational_only is True
    assert path.exists() is existed_before
    if existed_before:
        assert path.stat().st_size == size_before


def test_bound_adapter_satisfies_binding_but_retains_cutover_blockers(tmp_path):
    adapter = _bound_adapter(tmp_path)
    descriptor = adapter.descriptor()
    contract = ProductionWriterCutoverContract.inspect(adapter)

    assert descriptor["production_backend_bound"] is True
    assert descriptor["production_backend_owner"] == BACKEND_OWNER
    assert descriptor["production_backend_observational_only"] is True
    assert contract.production_adapter_implemented is True
    assert contract.production_backend_bound is True
    assert contract.production_backend_binding_sha256 == descriptor[
        "production_backend_binding_sha256"
    ]
    assert "production_adapter_implementation" not in contract.blockers
    assert "production_backend_binding" not in contract.blockers
    assert "independent_cutover_review" in contract.blockers
    assert "runtime_single_writer_registration" in contract.blockers
    assert "state_store_commit_coordinator" in contract.blockers
    assert contract.activation_performed is False
    assert contract.production_writes is False
    assert contract.order_authority is False


def test_bound_adapter_remains_default_disabled(tmp_path):
    adapter = _bound_adapter(tmp_path)
    with pytest.raises(PermissionError, match="adapter is disabled"):
        adapter.append_intent(None, None, None)
    assert not (tmp_path / "ledger.jsonl").exists()


def test_binding_rejects_target_or_authority_drift():
    binding = ProductionLedgerBackendBinding.observe_current_owner()
    with pytest.raises(ProductionLedgerBackendBindingError, match="identity mismatch"):
        replace(binding, backend_owner="other.append_execution", binding_sha256="")
    with pytest.raises(ProductionLedgerBackendBindingError, match="runtime or write"):
        replace(binding, production_write_enabled=True, binding_sha256="")
    with pytest.raises(ProductionLedgerBackendBindingError, match="digest mismatch"):
        replace(binding, binding_sha256="f" * 64)


def test_adapter_rejects_binding_subclass(tmp_path):
    class StructuralBinding(ProductionLedgerBackendBinding):
        pass

    binding = ProductionLedgerBackendBinding.observe_current_owner()
    substitute = StructuralBinding(
        **{
            name: getattr(binding, name)
            for name in binding.__dataclass_fields__
            if name != "binding_sha256"
        }
    )
    with pytest.raises(ProductionLedgerWriterAdapterError, match="exact production"):
        ProductionLedgerIntentWriterAdapter(
            SandboxLedgerIntentWriter(
                tmp_path / "ledger.jsonl", sandbox_io_enabled=True
            ),
            backend_binding=substitute,
        )


def test_contract_cannot_claim_bound_backend_without_digest(tmp_path):
    contract = ProductionWriterCutoverContract.inspect(_bound_adapter(tmp_path))
    with pytest.raises(
        ValueError, match="bound production backend identity.*incomplete"
    ):
        replace(
            contract,
            production_backend_binding_sha256="",
            contract_sha256="",
        )
