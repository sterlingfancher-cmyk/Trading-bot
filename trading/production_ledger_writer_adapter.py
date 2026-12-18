"""Default-disabled production writer adapter seam for Issue #84.

The adapter proves that the accepted ``LedgerIntentWriter`` contract can sit at
the future runtime boundary without granting that boundary any authority.  It
can only delegate during an explicit sandbox rehearsal, and it rejects any
delegate that claims production connection, runtime registration, production
writes, or order authority.  Binding the real production backend and registering
one runtime writer remain separate reviewed cutover steps.
"""
from __future__ import annotations

from types import MappingProxyType
from typing import Any, Mapping

from trading.ledger import LedgerAppendIntent, LedgerAppendObservation
from trading.ledger_writer import SandboxLedgerIntentWriter
from trading.ledger_writer_contract import LedgerIntentWriter
from trading.production_ledger_backend import (
    BACKEND_OWNER,
    ProductionLedgerBackendBinding,
)
from trading.state_store import CanonicalStateEnvelope
from trading.transaction_journal import AppendIntentJournalRecord


VERSION = "stable-paper-core-v3-production-writer-adapter-2026-12-18-v2"


class ProductionLedgerWriterAdapterError(ValueError):
    """Raised when the inactive adapter boundary is weakened or misused."""


class ProductionLedgerIntentWriterAdapter:
    """Typed future-runtime seam that is incapable of production writes."""

    authority = "shadow_only"
    runtime_registered = False
    production_write_enabled = False
    places_orders = False

    def __init__(
        self,
        rehearsal_writer: LedgerIntentWriter,
        *,
        sandbox_rehearsal_io_enabled: bool = False,
        backend_binding: ProductionLedgerBackendBinding | None = None,
    ) -> None:
        if not isinstance(rehearsal_writer, LedgerIntentWriter):
            raise ProductionLedgerWriterAdapterError(
                "adapter rehearsal requires a typed LedgerIntentWriter"
            )
        descriptor = rehearsal_writer.descriptor()
        if not isinstance(descriptor, Mapping):
            raise ProductionLedgerWriterAdapterError(
                "adapter rehearsal writer descriptor must be a mapping"
            )
        forbidden = (
            "production_writer_connected",
            "runtime_registered",
            "production_write_enabled",
            "places_orders",
        )
        if any(descriptor.get(name) is not False for name in forbidden):
            raise ProductionLedgerWriterAdapterError(
                "adapter rehearsal writer must remain non-production and inactive"
            )
        if descriptor.get("sandbox_write_enabled") is not True:
            raise ProductionLedgerWriterAdapterError(
                "adapter can rehearse only against an explicit sandbox writer"
            )
        if type(rehearsal_writer) is not SandboxLedgerIntentWriter:
            raise ProductionLedgerWriterAdapterError(
                "adapter rehearsal requires the exact accepted sandbox writer"
            )
        self._rehearsal_writer = rehearsal_writer
        self._sandbox_rehearsal_io_enabled = bool(sandbox_rehearsal_io_enabled)
        if backend_binding is not None:
            if type(backend_binding) is not ProductionLedgerBackendBinding:
                raise ProductionLedgerWriterAdapterError(
                    "adapter requires the exact production backend binding"
                )
            backend = backend_binding.descriptor()
            required_false = (
                "runtime_registered",
                "production_write_enabled",
                "state_store_commit",
                "places_orders",
                "production_writer_connected",
            )
            if (
                backend.get("backend_owner") != BACKEND_OWNER
                or backend.get("production_backend_bound") is not True
                or backend.get("observational_only") is not True
                or any(backend.get(name) is not False for name in required_false)
            ):
                raise ProductionLedgerWriterAdapterError(
                    "adapter backend binding must remain observational and inactive"
                )
        self._backend_binding = backend_binding

    def append_intent(
        self,
        intent: LedgerAppendIntent,
        record: AppendIntentJournalRecord,
        current_state: CanonicalStateEnvelope,
    ) -> LedgerAppendObservation:
        """Delegate only inside an explicitly enabled non-production rehearsal."""
        if not self._sandbox_rehearsal_io_enabled:
            raise PermissionError(
                "production writer adapter is disabled; "
                "sandbox rehearsal was not enabled"
            )
        return self._rehearsal_writer.append_intent(intent, record, current_state)

    def descriptor(self) -> Mapping[str, Any]:
        backend = (
            self._backend_binding.descriptor()
            if self._backend_binding is not None
            else None
        )
        return MappingProxyType(
            {
                "target_interface": (
                    "trading.production_ledger_writer_adapter."
                    "ProductionLedgerIntentWriterAdapter"
                ),
                "authority": self.authority,
                "runtime_registered": self.runtime_registered,
                "production_write_enabled": self.production_write_enabled,
                "sandbox_write_enabled": True,
                "places_orders": self.places_orders,
                "accepts_durable_append_intent": True,
                "durable_intent_record_required": True,
                "unchanged_state_required": True,
                "validates_full_hash_chain": True,
                "idempotent_partial_append_recovery": True,
                "interprocess_locking": True,
                "append_call_can_override_intent_identity": False,
                "commits_state_store": False,
                "production_writer_connected": False,
                "production_adapter_implemented": True,
                "production_backend_bound": backend is not None,
                "production_backend_binding_sha256": (
                    backend["binding_sha256"] if backend is not None else ""
                ),
                "production_backend_owner": (
                    backend["backend_owner"] if backend is not None else ""
                ),
                "production_backend_observational_only": (
                    backend["observational_only"] if backend is not None else False
                ),
                "sandbox_rehearsal_only": True,
                "version": VERSION,
            }
        )
