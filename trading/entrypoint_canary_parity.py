"""Disposable exact-entrypoint and rollback-canary proof for Issue #84.

The proof invokes the current ledger-evidence projection entrypoint and the
replacement single-owner projection entrypoint independently over one frozen
input binding.  It then uses the exact replacement envelope as the canary for
an isolated StateStore rollback drill.  Nothing in this module can register a
runtime writer, target production storage, or place an order.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
from types import MappingProxyType
from typing import Any, Iterable, Mapping

from trading.accounting import ExecutionSnapshot
from trading.ledger import CanonicalLedgerEvidenceAdapter, LedgerBoundary
from trading.ledger import LedgerAppendIntent
from trading.ledger_state_coordinator import SandboxLedgerStateCoordinator
from trading.ledger_writer import SandboxLedgerIntentWriter
from trading.projection_comparison import (
    ProjectionInputBinding,
    ProjectionObservation,
    ProjectionParityReceipt,
)
from trading.risk import RiskLimits
from trading.state_store import CanonicalStateEnvelope, CanonicalStateStore
from trading.transaction import (
    CanonicalTransactionReceipt,
    LedgerAppendProof,
    SingleOwnerProjectionTransaction,
)
from trading.transaction_journal import (
    SandboxAppendIntentJournal,
    SandboxTransactionJournal,
    TransactionJournalInvariantError,
)
from trading.valuation import ProtectedMarkSnapshot


VERSION = "stable-paper-core-v3-entrypoint-canary-parity-2026-12-21-v2"
AUTHORITY = "shadow_only"
CURRENT_ENTRYPOINT = "trading.ledger.CanonicalLedgerEvidenceAdapter.prepare_projection"
CANDIDATE_ENTRYPOINT = (
    "trading.transaction.SingleOwnerProjectionTransaction.prepare"
)
_SHA256 = re.compile(r"[0-9a-f]{64}")


class EntrypointCanaryParityError(ValueError):
    """Raised when independently produced disposable evidence is inconsistent."""


def _canonical_json(value: Mapping[str, Any]) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _digest(value: Mapping[str, Any]) -> str:
    return sha256(_canonical_json(value).encode("utf-8")).hexdigest()


def _file_sha256(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def _receipt_payload(receipt: CanonicalTransactionReceipt) -> Mapping[str, Any]:
    return {
        "previous_revision": receipt.previous_revision,
        "next_envelope": dict(receipt.next_envelope.to_dict()),
        "ledger": asdict(receipt.ledger),
        "accounting_version": receipt.accounting_version,
        "valuation_version": receipt.valuation_version,
        "risk_version": receipt.risk_version,
        "appended_execution_ids": receipt.ledger.appended_execution_ids,
    }


@dataclass(frozen=True)
class IndependentEntrypointCanaryParity:
    """Immutable result of one isolated, non-authoritative comparison drill."""

    input_sha256: str
    comparison_sha256: str
    current_receipt_sha256: str
    candidate_receipt_sha256: str
    candidate_payload_sha256: str
    rollback_receipt_sha256: str
    rollback_canary_payload_sha256: str
    baseline_payload_sha256: str
    restored_payload_sha256: str
    execution_ids: tuple[str, ...]
    current_entrypoint: str = CURRENT_ENTRYPOINT
    candidate_entrypoint: str = CANDIDATE_ENTRYPOINT
    entrypoints_invoked_independently: bool = True
    exact_candidate_used_as_canary: bool = True
    restart_parity_passed: bool = True
    single_writer_exclusivity_passed: bool = True
    missing_execution_ids: tuple[str, ...] = ()
    duplicated_execution_ids: tuple[str, ...] = ()
    runtime_registration: bool = False
    production_writes: bool = False
    order_authority: bool = False
    activation_performed: bool = False
    proof_sha256: str = ""
    authority: str = AUTHORITY
    version: str = VERSION

    def __post_init__(self) -> None:
        if (
            self.authority != AUTHORITY
            or self.current_entrypoint != CURRENT_ENTRYPOINT
            or self.candidate_entrypoint != CANDIDATE_ENTRYPOINT
            or self.current_entrypoint == self.candidate_entrypoint
        ):
            raise EntrypointCanaryParityError("entrypoint identity is incomplete")
        if any(
            (
                self.runtime_registration,
                self.production_writes,
                self.order_authority,
                self.activation_performed,
            )
        ):
            raise EntrypointCanaryParityError("proof cannot hold runtime authority")
        if not all(
            (
                self.entrypoints_invoked_independently,
                self.exact_candidate_used_as_canary,
                self.restart_parity_passed,
                self.single_writer_exclusivity_passed,
            )
        ):
            raise EntrypointCanaryParityError("disposable proof is incomplete")
        for name in (
            "input_sha256",
            "comparison_sha256",
            "current_receipt_sha256",
            "candidate_receipt_sha256",
            "candidate_payload_sha256",
            "rollback_receipt_sha256",
            "rollback_canary_payload_sha256",
            "baseline_payload_sha256",
            "restored_payload_sha256",
        ):
            value = str(getattr(self, name) or "").lower().strip()
            if not _SHA256.fullmatch(value):
                raise EntrypointCanaryParityError(f"{name} must be an exact SHA-256")
            object.__setattr__(self, name, value)
        if self.current_receipt_sha256 != self.candidate_receipt_sha256:
            raise EntrypointCanaryParityError("independent entrypoint outputs diverged")
        if self.rollback_canary_payload_sha256 != self.candidate_payload_sha256:
            raise EntrypointCanaryParityError(
                "rollback canary is not the exact candidate next envelope"
            )
        if self.restored_payload_sha256 != self.baseline_payload_sha256:
            raise EntrypointCanaryParityError("rollback did not restore the baseline")
        if (
            not self.execution_ids
            or len(set(self.execution_ids)) != len(self.execution_ids)
            or self.missing_execution_ids
            or self.duplicated_execution_ids
        ):
            raise EntrypointCanaryParityError(
                "proof requires exact execution coverage without duplicates"
            )
        expected = _digest(self._digest_payload())
        supplied = str(self.proof_sha256 or "").lower().strip()
        if supplied and supplied != expected:
            raise EntrypointCanaryParityError("entrypoint proof digest mismatch")
        object.__setattr__(self, "proof_sha256", expected)

    def _digest_payload(self) -> Mapping[str, Any]:
        return {
            name: getattr(self, name)
            for name in self.__dataclass_fields__
            if name != "proof_sha256"
        }

    def to_dict(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {**self._digest_payload(), "proof_sha256": self.proof_sha256}
        )

    @classmethod
    def capture_sandbox(
        cls,
        *,
        current_adapter: CanonicalLedgerEvidenceAdapter,
        previous: LedgerBoundary,
        current_state: CanonicalStateEnvelope,
        executions: Iterable[ExecutionSnapshot],
        ledger: LedgerAppendProof,
        protected_marks: Iterable[ProtectedMarkSnapshot],
        risk_date: str,
        risk_limits: RiskLimits,
        created_at: str,
        rollback_store: CanonicalStateStore,
        rollback_archive_path: Path | str,
        restored_created_at: str,
    ) -> "IndependentEntrypointCanaryParity":
        if type(current_adapter) is not CanonicalLedgerEvidenceAdapter:
            raise EntrypointCanaryParityError("current entrypoint must be exact")
        if type(rollback_store) is not CanonicalStateStore or not getattr(
            rollback_store, "sandbox_io_enabled", False
        ):
            raise EntrypointCanaryParityError(
                "rollback proof requires an explicit sandbox StateStore"
            )
        execution_rows = tuple(executions)
        marks = tuple(protected_marks)
        binding = ProjectionInputBinding.build(
            current=current_state,
            executions=execution_rows,
            protected_marks=marks,
            ledger=ledger,
            risk_date=risk_date,
            risk_limits=risk_limits,
            created_at=created_at,
        )

        current_projection = current_adapter.prepare_projection(
            previous=previous,
            current_state=current_state,
            protected_marks=marks,
            risk_date=risk_date,
            risk_limits=risk_limits,
            created_at=created_at,
        )
        candidate = SingleOwnerProjectionTransaction.prepare(
            current=current_state,
            executions=execution_rows,
            protected_marks=marks,
            ledger=ledger,
            risk_date=risk_date,
            risk_limits=risk_limits,
            created_at=created_at,
        )
        current = current_projection.transaction
        if (
            current_projection.append.proof != ledger
            or current_projection.append.executions != execution_rows
        ):
            raise EntrypointCanaryParityError(
                "current entrypoint did not consume the frozen append evidence"
            )
        comparison = ProjectionParityReceipt.compare(
            binding=binding,
            existing=ProjectionObservation(
                role="existing", input_sha256=binding.input_sha256, receipt=current
            ),
            candidate=ProjectionObservation(
                role="candidate", input_sha256=binding.input_sha256, receipt=candidate
            ),
        )
        if comparison.state != "matched" or comparison.discrepancies:
            raise EntrypointCanaryParityError("independent entrypoint parity failed")
        baseline = rollback_store.read_sandbox()
        if (
            baseline.revision != current_state.revision
            or baseline.payload_sha256 != current_state.payload_sha256
        ):
            raise EntrypointCanaryParityError(
                "rollback sandbox does not match the frozen input boundary"
            )
        rollback = rollback_store.run_rollback_drill_sandbox(
            rollback_archive_path,
            canary_envelope=candidate.next_envelope,
            restored_created_at=restored_created_at,
        )
        expected_ids = tuple(row.execution_id for row in execution_rows)
        actual_ids = tuple(candidate.ledger.appended_execution_ids)
        missing = tuple(value for value in expected_ids if value not in actual_ids)
        duplicates = tuple(
            value for value in actual_ids if actual_ids.count(value) > 1
        )
        return cls(
            input_sha256=binding.input_sha256,
            comparison_sha256=comparison.comparison_sha256,
            current_receipt_sha256=_digest(_receipt_payload(current)),
            candidate_receipt_sha256=_digest(_receipt_payload(candidate)),
            candidate_payload_sha256=candidate.next_envelope.payload_sha256,
            rollback_receipt_sha256=_digest(asdict(rollback)),
            rollback_canary_payload_sha256=rollback.canary_payload_sha256,
            baseline_payload_sha256=rollback.baseline_payload_sha256,
            restored_payload_sha256=rollback.restored_payload_sha256,
            execution_ids=actual_ids,
            restart_parity_passed=rollback.restart_parity_passed,
            single_writer_exclusivity_passed=(
                rollback.single_writer_exclusivity_passed
            ),
            missing_execution_ids=missing,
            duplicated_execution_ids=tuple(sorted(set(duplicates))),
        )

    @classmethod
    def descriptor(cls) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "current_entrypoint": CURRENT_ENTRYPOINT,
                "candidate_entrypoint": CANDIDATE_ENTRYPOINT,
                "identical_frozen_input_required": True,
                "exact_candidate_canary_required": True,
                "runtime_registration": False,
                "production_writes": False,
                "order_authority": False,
                "activation_performed": False,
                "authority": AUTHORITY,
                "version": VERSION,
            }
        )


class _InjectedAppendInterruption(RuntimeError):
    pass


class _InterruptAfterFirstRowWriter(SandboxLedgerIntentWriter):
    """Disposable fault injector; never accepted by the production adapter."""

    def __init__(self, path: Path) -> None:
        super().__init__(path, sandbox_io_enabled=True)
        self._durable_rows = 0

    def _append_row_locked(self, row: Mapping[str, Any]) -> None:
        super()._append_row_locked(row)
        self._durable_rows += 1
        if self._durable_rows == 1:
            raise _InjectedAppendInterruption(
                "injected interruption after first durable ledger row"
            )


@dataclass(frozen=True)
class CoordinatorRecoveryParity:
    """Digest-bound interruption, restart, and competitor rejection evidence."""

    intent_sha256: str
    interrupted_ledger_file_sha256: str
    interrupted_state_file_sha256: str
    recovered_ledger_file_sha256: str
    recovered_state_file_sha256: str
    restarted_ledger_file_sha256: str
    restarted_state_file_sha256: str
    rejected_ledger_file_sha256: str
    rejected_state_file_sha256: str
    recovered_state_payload_sha256: str
    execution_ids: tuple[str, ...]
    recovery_action: str
    restart_action: str
    rejection_error_sha256: str
    append_interruption_injected: bool = True
    restart_idempotency_passed: bool = True
    competing_transaction_rejected: bool = True
    exact_ledger_state_parity_passed: bool = True
    missing_execution_ids: tuple[str, ...] = ()
    duplicated_execution_ids: tuple[str, ...] = ()
    runtime_registration: bool = False
    production_writes: bool = False
    order_authority: bool = False
    activation_performed: bool = False
    proof_sha256: str = ""
    authority: str = AUTHORITY
    version: str = VERSION

    def __post_init__(self) -> None:
        if self.authority != AUTHORITY or any(
            (
                self.runtime_registration,
                self.production_writes,
                self.order_authority,
                self.activation_performed,
            )
        ):
            raise EntrypointCanaryParityError(
                "coordinator proof cannot hold runtime authority"
            )
        if not all(
            (
                self.append_interruption_injected,
                self.restart_idempotency_passed,
                self.competing_transaction_rejected,
                self.exact_ledger_state_parity_passed,
            )
        ):
            raise EntrypointCanaryParityError("coordinator recovery proof is incomplete")
        for name in (
            "intent_sha256",
            "interrupted_ledger_file_sha256",
            "interrupted_state_file_sha256",
            "recovered_ledger_file_sha256",
            "recovered_state_file_sha256",
            "restarted_ledger_file_sha256",
            "restarted_state_file_sha256",
            "rejected_ledger_file_sha256",
            "rejected_state_file_sha256",
            "recovered_state_payload_sha256",
            "rejection_error_sha256",
        ):
            value = str(getattr(self, name) or "").lower().strip()
            if not _SHA256.fullmatch(value):
                raise EntrypointCanaryParityError(
                    f"{name} must be an exact SHA-256"
                )
            object.__setattr__(self, name, value)
        if (
            self.recovered_ledger_file_sha256
            != self.restarted_ledger_file_sha256
            or self.recovered_ledger_file_sha256
            != self.rejected_ledger_file_sha256
            or self.recovered_state_file_sha256
            != self.restarted_state_file_sha256
            or self.recovered_state_file_sha256
            != self.rejected_state_file_sha256
        ):
            raise EntrypointCanaryParityError(
                "restart or competing transaction changed recovered bytes"
            )
        if self.recovery_action != "state_commit_replayed":
            raise EntrypointCanaryParityError("interrupted transaction did not recover")
        if self.restart_action != "already_committed":
            raise EntrypointCanaryParityError("restart was not idempotent")
        if (
            len(self.execution_ids) < 2
            or len(set(self.execution_ids)) != len(self.execution_ids)
            or self.missing_execution_ids
            or self.duplicated_execution_ids
        ):
            raise EntrypointCanaryParityError(
                "coordinator proof requires exact multi-row execution coverage"
            )
        expected = _digest(self._digest_payload())
        supplied = str(self.proof_sha256 or "").lower().strip()
        if supplied and supplied != expected:
            raise EntrypointCanaryParityError("coordinator proof digest mismatch")
        object.__setattr__(self, "proof_sha256", expected)

    def _digest_payload(self) -> Mapping[str, Any]:
        return {
            name: getattr(self, name)
            for name in self.__dataclass_fields__
            if name != "proof_sha256"
        }

    def to_dict(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {**self._digest_payload(), "proof_sha256": self.proof_sha256}
        )

    @staticmethod
    def _reopen(
        coordinator: SandboxLedgerStateCoordinator,
    ) -> SandboxLedgerStateCoordinator:
        return SandboxLedgerStateCoordinator(
            writer=SandboxLedgerIntentWriter(
                coordinator.writer.path, sandbox_io_enabled=True
            ),
            intent_journal=SandboxAppendIntentJournal(
                coordinator.intent_journal.path, sandbox_io_enabled=True
            ),
            transaction_journal=SandboxTransactionJournal(
                coordinator.transaction_journal.path, sandbox_io_enabled=True
            ),
            store=CanonicalStateStore(
                coordinator.store.path, sandbox_io_enabled=True
            ),
        )

    @classmethod
    def capture_sandbox(
        cls,
        *,
        coordinator: SandboxLedgerStateCoordinator,
        intent: LedgerAppendIntent,
        protected_marks: Iterable[ProtectedMarkSnapshot],
        risk_date: str,
        risk_limits: RiskLimits,
        transaction_id: str,
        recorded_at: str,
        created_at: str,
    ) -> "CoordinatorRecoveryParity":
        if type(coordinator) is not SandboxLedgerStateCoordinator:
            raise EntrypointCanaryParityError("coordinator must be exact")
        if type(intent) is not LedgerAppendIntent or len(intent.executions) < 2:
            raise EntrypointCanaryParityError(
                "interruption proof requires an exact multi-row append intent"
            )
        marks = tuple(protected_marks)
        faulted = SandboxLedgerStateCoordinator(
            writer=_InterruptAfterFirstRowWriter(Path(coordinator.writer.path)),
            intent_journal=SandboxAppendIntentJournal(
                coordinator.intent_journal.path, sandbox_io_enabled=True
            ),
            transaction_journal=SandboxTransactionJournal(
                coordinator.transaction_journal.path, sandbox_io_enabled=True
            ),
            store=CanonicalStateStore(
                coordinator.store.path, sandbox_io_enabled=True
            ),
        )
        try:
            faulted.execute(
                intent,
                protected_marks=marks,
                risk_date=risk_date,
                risk_limits=risk_limits,
                transaction_id=transaction_id,
                recorded_at=recorded_at,
                created_at=created_at,
            )
        except _InjectedAppendInterruption:
            pass
        else:
            raise EntrypointCanaryParityError(
                "fault injection did not interrupt the append"
            )
        ledger_path = Path(coordinator.writer.path)
        state_path = Path(coordinator.store.path)
        interrupted_ledger = _file_sha256(ledger_path)
        interrupted_state = _file_sha256(state_path)

        restarted = cls._reopen(coordinator)
        recovered = restarted.execute(
            intent,
            protected_marks=marks,
            risk_date=risk_date,
            risk_limits=risk_limits,
            transaction_id=transaction_id,
            recorded_at=recorded_at,
            created_at=created_at,
        )
        recovered_ledger = _file_sha256(ledger_path)
        recovered_state = _file_sha256(state_path)
        persisted = restarted.store.read_sandbox()
        if (
            recovered.state_payload_sha256 != persisted.payload_sha256
            or recovered.execution_ids
            != tuple(row.execution_id for row in intent.executions)
        ):
            raise EntrypointCanaryParityError(
                "recovery did not reach the exact ledger/StateStore boundary"
            )

        retried = cls._reopen(coordinator).execute(
            intent,
            protected_marks=marks,
            risk_date=risk_date,
            risk_limits=risk_limits,
            transaction_id=transaction_id,
            recorded_at=recorded_at,
            created_at=created_at,
        )
        restarted_ledger = _file_sha256(ledger_path)
        restarted_state = _file_sha256(state_path)

        rejection = ""
        try:
            cls._reopen(coordinator).execute(
                intent,
                protected_marks=marks,
                risk_date=risk_date,
                risk_limits=risk_limits,
                transaction_id=f"{transaction_id}-competitor",
                recorded_at=recorded_at,
                created_at=created_at,
            )
        except TransactionJournalInvariantError as exc:
            rejection = str(exc)
        if "boundary is no longer current" not in rejection:
            raise EntrypointCanaryParityError(
                "stale competing transaction was not rejected"
            )
        rejected_ledger = _file_sha256(ledger_path)
        rejected_state = _file_sha256(state_path)
        expected_ids = tuple(row.execution_id for row in intent.executions)
        actual_ids = recovered.execution_ids
        missing = tuple(value for value in expected_ids if value not in actual_ids)
        duplicated = tuple(
            sorted({value for value in actual_ids if actual_ids.count(value) > 1})
        )
        return cls(
            intent_sha256=intent.intent_sha256,
            interrupted_ledger_file_sha256=interrupted_ledger,
            interrupted_state_file_sha256=interrupted_state,
            recovered_ledger_file_sha256=recovered_ledger,
            recovered_state_file_sha256=recovered_state,
            restarted_ledger_file_sha256=restarted_ledger,
            restarted_state_file_sha256=restarted_state,
            rejected_ledger_file_sha256=rejected_ledger,
            rejected_state_file_sha256=rejected_state,
            recovered_state_payload_sha256=persisted.payload_sha256,
            execution_ids=actual_ids,
            recovery_action=recovered.recovery_action,
            restart_action=retried.recovery_action,
            rejection_error_sha256=sha256(rejection.encode("utf-8")).hexdigest(),
            missing_execution_ids=missing,
            duplicated_execution_ids=duplicated,
        )


@dataclass(frozen=True)
class Issue84DisposableCutoverProof:
    """One immutable bundle for entrypoint, canary, and coordinator evidence."""

    entrypoint: IndependentEntrypointCanaryParity
    coordinator: CoordinatorRecoveryParity
    proof_sha256: str = ""
    runtime_registration: bool = False
    production_writes: bool = False
    order_authority: bool = False
    activation_performed: bool = False
    authority: str = AUTHORITY
    version: str = VERSION

    def __post_init__(self) -> None:
        if not isinstance(
            self.entrypoint, IndependentEntrypointCanaryParity
        ) or not isinstance(self.coordinator, CoordinatorRecoveryParity):
            raise EntrypointCanaryParityError("cutover bundle requires typed proofs")
        if self.entrypoint.execution_ids != self.coordinator.execution_ids:
            raise EntrypointCanaryParityError(
                "entrypoint and coordinator execution coverage diverged"
            )
        if self.authority != AUTHORITY or any(
            (
                self.runtime_registration,
                self.production_writes,
                self.order_authority,
                self.activation_performed,
            )
        ):
            raise EntrypointCanaryParityError(
                "cutover proof cannot hold runtime authority"
            )
        payload = {
            "entrypoint_proof_sha256": self.entrypoint.proof_sha256,
            "coordinator_proof_sha256": self.coordinator.proof_sha256,
            "execution_ids": self.entrypoint.execution_ids,
            "authority": self.authority,
            "version": self.version,
            "runtime_registration": self.runtime_registration,
            "production_writes": self.production_writes,
            "order_authority": self.order_authority,
            "activation_performed": self.activation_performed,
        }
        expected = _digest(payload)
        supplied = str(self.proof_sha256 or "").lower().strip()
        if supplied and supplied != expected:
            raise EntrypointCanaryParityError("cutover bundle digest mismatch")
        object.__setattr__(self, "proof_sha256", expected)

    def to_dict(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "entrypoint": dict(self.entrypoint.to_dict()),
                "coordinator": dict(self.coordinator.to_dict()),
                "proof_sha256": self.proof_sha256,
                "runtime_registration": self.runtime_registration,
                "production_writes": self.production_writes,
                "order_authority": self.order_authority,
                "activation_performed": self.activation_performed,
                "authority": self.authority,
                "version": self.version,
            }
        )
