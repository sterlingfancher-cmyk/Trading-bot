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
from trading.valuation import ProtectedMarkSnapshot


VERSION = "stable-paper-core-v3-entrypoint-canary-parity-2026-12-19-v1"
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

        # These are intentionally separate calls through the two reviewed entrypoints.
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
