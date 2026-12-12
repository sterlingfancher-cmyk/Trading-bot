"""Sandbox-only ledger/StateStore coordinator for Issue #84.

This composes the already-reviewed durable intent writer and transaction
journals into one restart-safe sandbox boundary.  It is deliberately absent
from runtime composition and cannot target production storage.
"""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
import fcntl
from hashlib import sha256
import json
from pathlib import Path
import threading
from types import MappingProxyType
from typing import Any, Iterable, Mapping

from trading.ledger import CanonicalLedgerEvidenceAdapter, LedgerAppendIntent
from trading.ledger_writer import SandboxLedgerIntentWriter
from trading.risk import RiskLimits
from trading.state_store import CanonicalStateEnvelope, CanonicalStateStore
from trading.transaction_journal import (
    SandboxAppendIntentJournal,
    SandboxTransactionJournal,
    TransactionJournalInvariantError,
)
from trading.valuation import ProtectedMarkSnapshot


VERSION = "stable-paper-core-v3-sandbox-ledger-state-coordinator-2026-12-12-v2"


def _projection_input_sha256(
    *,
    projection_state: CanonicalStateEnvelope,
    protected_marks: tuple[ProtectedMarkSnapshot, ...],
    risk_date: str,
    risk_limits: RiskLimits,
    created_at: str,
) -> str:
    payload = {
        "state_payload_sha256": projection_state.payload_sha256,
        "state_revision": projection_state.revision,
        "protected_marks": [
            {
                "symbol": mark.symbol,
                "price": mark.price,
                "source": mark.source,
                "fresh": mark.fresh,
                "plausible": mark.plausible,
                "observed_at": mark.observed_at,
            }
            for mark in protected_marks
        ],
        "risk_date": str(risk_date or ""),
        "risk_limits": {
            "max_daily_loss_fraction": risk_limits.max_daily_loss_fraction,
            "max_intraday_drawdown_fraction": (
                risk_limits.max_intraday_drawdown_fraction
            ),
            "hard_realized_loss_fraction": risk_limits.hard_realized_loss_fraction,
        },
        "created_at": str(created_at or ""),
    }
    encoded = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")
    return sha256(encoded).hexdigest()


@dataclass(frozen=True)
class SandboxCoordinationReceipt:
    transaction_id: str
    intent_sha256: str
    ledger_sha256: str
    state_payload_sha256: str
    state_revision: int
    execution_ids: tuple[str, ...]
    recovery_action: str
    runtime_registration: bool = False
    production_writes: bool = False
    order_authority: bool = False

    def __post_init__(self) -> None:
        if any((self.runtime_registration, self.production_writes, self.order_authority)):
            raise TransactionJournalInvariantError(
                "sandbox coordination receipt cannot hold runtime authority"
            )


class SandboxLedgerStateCoordinator:
    """Serialize one exact sandbox intent through ledger and StateStore."""

    runtime_registered = False
    production_write_enabled = False
    places_orders = False

    def __init__(
        self,
        *,
        writer: SandboxLedgerIntentWriter,
        intent_journal: SandboxAppendIntentJournal,
        transaction_journal: SandboxTransactionJournal,
        store: CanonicalStateStore,
    ) -> None:
        components = (writer, intent_journal, transaction_journal, store)
        if not all(getattr(component, "sandbox_io_enabled", False) for component in components):
            raise PermissionError("coordinator requires explicit sandbox I/O")
        parents = {Path(component.path).parent.resolve() for component in components}
        if len(parents) != 1:
            raise TransactionJournalInvariantError(
                "coordinator components must share one sandbox persistence directory"
            )
        paths = [Path(component.path).resolve() for component in components]
        if len(set(paths)) != len(paths):
            raise TransactionJournalInvariantError(
                "coordinator components require distinct persistence paths"
            )
        self.writer = writer
        self.intent_journal = intent_journal
        self.transaction_journal = transaction_journal
        self.store = store
        self.lock_path = paths[0].parent / ".ledger-state-coordinator.lock"
        self._lock = threading.RLock()

    @contextmanager
    def _process_lock(self):
        self.lock_path.parent.mkdir(parents=True, exist_ok=True)
        with self.lock_path.open("a+b") as handle:
            try:
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
                yield
            finally:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)

    def execute(
        self,
        intent: LedgerAppendIntent,
        *,
        protected_marks: Iterable[ProtectedMarkSnapshot],
        risk_date: str,
        risk_limits: RiskLimits,
        transaction_id: str,
        recorded_at: str,
        created_at: str,
    ) -> SandboxCoordinationReceipt:
        normalized_id = str(transaction_id or "").strip()
        if not normalized_id:
            raise TransactionJournalInvariantError("transaction_id is required")
        marks = tuple(protected_marks)
        with self._lock, self._process_lock():
            current = self.store.read_sandbox()
            adapter = CanonicalLedgerEvidenceAdapter(self.writer.path)
            active_intent = (
                self.intent_journal.read_sandbox()
                if self.intent_journal.path.exists()
                else None
            )
            if (
                active_intent is None
                or active_intent.transaction_id != normalized_id
            ):
                boundary = adapter.observe(epoch_id=intent.previous.epoch_id)
                if (
                    current.payload_sha256
                    != intent.previous_state_payload_sha256
                    or boundary != intent.previous
                ):
                    raise TransactionJournalInvariantError(
                        "coordinator intent boundary is no longer current"
                    )
            existing = (
                self.transaction_journal.read_sandbox()
                if self.transaction_journal.path.exists()
                else None
            )
            terminal_retry = bool(
                existing is not None
                and existing.transaction_id == normalized_id
                and existing.phase == "state_committed"
            )
            if terminal_retry:
                if (
                    active_intent is None
                    or active_intent.transaction_id != normalized_id
                ):
                    raise TransactionJournalInvariantError(
                        "terminal transaction is missing its append intent binding"
                    )
                projection_input_sha256 = active_intent.projection_input_sha256
                projection_state = current
            else:
                projection_state = current
                if current.payload_sha256 != intent.previous_state_payload_sha256:
                    projection_state = self.store.read_backup_sandbox()
                    if (
                        projection_state.payload_sha256
                        != intent.previous_state_payload_sha256
                    ):
                        raise TransactionJournalInvariantError(
                            "StateStore backup does not match the durable intent boundary"
                        )
                projection_input_sha256 = _projection_input_sha256(
                    projection_state=projection_state,
                    protected_marks=marks,
                    risk_date=risk_date,
                    risk_limits=risk_limits,
                    created_at=created_at,
                )
            intent_record = self.intent_journal.begin(
                intent,
                transaction_id=normalized_id,
                projection_input_sha256=projection_input_sha256,
                recorded_at=recorded_at,
            )

            if existing is not None:
                if terminal_retry:
                    boundary = adapter.observe(epoch_id=intent.previous.epoch_id)
                    if (
                        intent_record.phase != "append_bound"
                        or boundary.ledger_sha256 != existing.next_ledger_sha256
                        or boundary.total_rows != existing.next_total_rows
                        or current.revision < existing.next_revision
                        or current.payload_sha256 != existing.next_state_sha256
                        or existing.execution_ids
                        != tuple(row.execution_id for row in intent.executions)
                    ):
                        raise TransactionJournalInvariantError(
                            "terminal coordinator boundary no longer matches"
                        )
                    return SandboxCoordinationReceipt(
                        transaction_id=normalized_id,
                        intent_sha256=intent.intent_sha256,
                        ledger_sha256=boundary.ledger_sha256,
                        state_payload_sha256=current.payload_sha256,
                        state_revision=current.revision,
                        execution_ids=existing.execution_ids,
                        recovery_action="already_committed",
                    )

            if intent_record.phase == "intent_prepared":
                self.writer.append_intent(intent, intent_record, projection_state)
            elif intent_record.phase != "append_bound":
                raise TransactionJournalInvariantError(
                    "coordinator cannot resume an aborted append intent"
                )

            projection = adapter.prepare_intent_projection(
                intent=intent,
                current_state=projection_state,
                protected_marks=marks,
                risk_date=risk_date,
                risk_limits=risk_limits,
                created_at=created_at,
            )

            self.intent_journal.handoff_projection(
                intent,
                projection,
                self.transaction_journal,
                transaction_id=normalized_id,
                recorded_at=recorded_at,
            )

            recovery = self.transaction_journal.recover_projection(
                projection,
                self.store,
                recorded_at=recorded_at,
            )
            persisted = self.store.read_sandbox()
            expected = projection.transaction.next_envelope
            if (
                persisted.revision != expected.revision
                or persisted.payload_sha256 != expected.payload_sha256
            ):
                raise TransactionJournalInvariantError(
                    "coordinator did not reach the exact next StateStore boundary"
                )
            return SandboxCoordinationReceipt(
                transaction_id=normalized_id,
                intent_sha256=intent.intent_sha256,
                ledger_sha256=projection.append.current.ledger_sha256,
                state_payload_sha256=persisted.payload_sha256,
                state_revision=persisted.revision,
                execution_ids=projection.append.proof.appended_execution_ids,
                recovery_action=recovery.action,
            )

    @classmethod
    def descriptor(cls) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "target_interface": (
                    "trading.ledger_state_coordinator.SandboxLedgerStateCoordinator"
                ),
                "runtime_registered": cls.runtime_registered,
                "production_write_enabled": cls.production_write_enabled,
                "places_orders": cls.places_orders,
                "single_process_transaction_lock": True,
                "restart_idempotent": True,
                "projection_inputs_bound_before_append": True,
                "rejects_stale_retry_before_journal_mutation": True,
                "rollback_restored_payload_idempotent": True,
                "ledger_before_state": True,
                "exact_next_revision": True,
                "production_writer_connected": False,
                "version": VERSION,
            }
        )
