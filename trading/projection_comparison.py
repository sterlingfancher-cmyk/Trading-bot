"""Read-only old/candidate projection parity evidence for Issue #84.

The comparison is deliberately downstream of projection preparation. It binds
both observations to one canonical input digest and reports exact discrepancies
without writing a ledger, committing StateStore, registering a writer, or
deciding a cutover.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from hashlib import sha256
import json
import re
from types import MappingProxyType
from typing import Any, Iterable, Mapping

from trading.accounting import ExecutionSnapshot
from trading.risk import RiskLimits
from trading.state_store import CanonicalStateEnvelope
from trading.transaction import CanonicalTransactionReceipt, LedgerAppendProof
from trading.valuation import ProtectedMarkSnapshot


VERSION = "stable-paper-core-v3-projection-parity-2026-12-14-v1"
AUTHORITY = "shadow_only"
_SHA256 = re.compile(r"[0-9a-f]{64}")


class ProjectionComparisonInvariantError(ValueError):
    """Raised when comparison evidence is incomplete or changes authority."""


def _canonical_json(value: Mapping[str, Any]) -> str:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), allow_nan=False
    )


@dataclass(frozen=True)
class ProjectionInputBinding:
    """Digest of the exact immutable inputs supplied to both projections."""

    input_sha256: str
    input_json: str
    current_state_payload_sha256: str
    current_state_revision: int
    previous_ledger_sha256: str
    next_ledger_sha256: str
    execution_ids: tuple[str, ...]
    protected_mark_symbols: tuple[str, ...]
    risk_date: str
    created_at: str
    authority: str = AUTHORITY
    version: str = VERSION

    def __post_init__(self) -> None:
        for name in (
            "input_sha256",
            "current_state_payload_sha256",
            "previous_ledger_sha256",
            "next_ledger_sha256",
        ):
            value = str(getattr(self, name) or "").lower().strip()
            if not _SHA256.fullmatch(value):
                raise ProjectionComparisonInvariantError(
                    f"{name} must be an exact SHA-256 digest"
                )
            object.__setattr__(self, name, value)
        try:
            payload = json.loads(self.input_json)
            canonical = _canonical_json(payload)
        except (TypeError, json.JSONDecodeError, ValueError) as exc:
            raise ProjectionComparisonInvariantError(
                "projection input binding requires canonical JSON evidence"
            ) from exc
        if canonical != self.input_json:
            raise ProjectionComparisonInvariantError(
                "projection input evidence must be canonical JSON"
            )
        if sha256(canonical.encode("utf-8")).hexdigest() != self.input_sha256:
            raise ProjectionComparisonInvariantError(
                "projection input evidence digest mismatch"
            )
        if (
            isinstance(self.current_state_revision, bool)
            or not isinstance(self.current_state_revision, int)
            or self.current_state_revision < 0
        ):
            raise ProjectionComparisonInvariantError(
                "current_state_revision must be a non-negative integer"
            )
        if self.authority != AUTHORITY:
            raise ProjectionComparisonInvariantError(
                "projection input binding must remain shadow-only"
            )
        expected_summary = (
            payload.get("current", {}).get("payload_sha256"),
            payload.get("current", {}).get("revision"),
            payload.get("ledger", {}).get("previous_sha256"),
            payload.get("ledger", {}).get("next_sha256"),
            tuple(row.get("execution_id") for row in payload.get("executions", ())),
            tuple(row.get("symbol") for row in payload.get("protected_marks", ())),
            payload.get("risk_date"),
            payload.get("created_at"),
        )
        actual_summary = (
            self.current_state_payload_sha256,
            self.current_state_revision,
            self.previous_ledger_sha256,
            self.next_ledger_sha256,
            tuple(self.execution_ids),
            tuple(self.protected_mark_symbols),
            self.risk_date,
            self.created_at,
        )
        if actual_summary != expected_summary:
            raise ProjectionComparisonInvariantError(
                "projection input summary drifted from canonical evidence"
            )

    @classmethod
    def build(
        cls,
        *,
        current: CanonicalStateEnvelope,
        executions: Iterable[ExecutionSnapshot],
        protected_marks: Iterable[ProtectedMarkSnapshot],
        ledger: LedgerAppendProof,
        risk_date: str,
        risk_limits: RiskLimits,
        created_at: str,
    ) -> "ProjectionInputBinding":
        if not isinstance(current, CanonicalStateEnvelope):
            raise ProjectionComparisonInvariantError(
                "comparison requires a canonical current StateStore envelope"
            )
        if not isinstance(ledger, LedgerAppendProof):
            raise ProjectionComparisonInvariantError(
                "comparison requires a typed ledger append proof"
            )
        execution_rows = tuple(executions)
        mark_rows = tuple(protected_marks)
        if not execution_rows:
            raise ProjectionComparisonInvariantError(
                "comparison requires at least one execution"
            )
        payload = {
            "current": {
                "revision": current.revision,
                "payload_sha256": current.payload_sha256,
            },
            "executions": [asdict(row) for row in execution_rows],
            "protected_marks": [asdict(row) for row in mark_rows],
            "ledger": asdict(ledger),
            "risk_date": str(risk_date or ""),
            "risk_limits": asdict(risk_limits),
            "created_at": str(created_at or ""),
        }
        canonical = _canonical_json(payload)
        digest = sha256(canonical.encode("utf-8")).hexdigest()
        return cls(
            input_sha256=digest,
            input_json=canonical,
            current_state_payload_sha256=current.payload_sha256,
            current_state_revision=current.revision,
            previous_ledger_sha256=ledger.previous_sha256,
            next_ledger_sha256=ledger.next_sha256,
            execution_ids=tuple(row.execution_id for row in execution_rows),
            protected_mark_symbols=tuple(row.symbol for row in mark_rows),
            risk_date=str(risk_date or ""),
            created_at=str(created_at or ""),
        )


@dataclass(frozen=True)
class ProjectionObservation:
    """One prepared projection bound to the exact comparison input."""

    role: str
    input_sha256: str
    receipt: CanonicalTransactionReceipt
    runtime_registration: bool = False
    production_state_writes: bool = False
    order_authority: bool = False
    authority: str = AUTHORITY

    def __post_init__(self) -> None:
        if self.role not in {"existing", "candidate"}:
            raise ProjectionComparisonInvariantError(
                "projection observation role must be existing or candidate"
            )
        digest = str(self.input_sha256 or "").lower().strip()
        if not _SHA256.fullmatch(digest):
            raise ProjectionComparisonInvariantError(
                "projection observation requires an exact input digest"
            )
        if not isinstance(self.receipt, CanonicalTransactionReceipt):
            raise ProjectionComparisonInvariantError(
                "projection observation requires a typed transaction receipt"
            )
        if self.authority != AUTHORITY or any(
            (
                self.runtime_registration,
                self.production_state_writes,
                self.order_authority,
            )
        ):
            raise ProjectionComparisonInvariantError(
                "projection observation cannot hold runtime authority"
            )
        object.__setattr__(self, "input_sha256", digest)


@dataclass(frozen=True)
class ProjectionParityReceipt:
    """Exact comparison result; mismatch remains blocked for review."""

    binding: ProjectionInputBinding
    existing: ProjectionObservation
    candidate: ProjectionObservation
    discrepancies: tuple[str, ...]
    state: str
    comparison_sha256: str = ""
    rollback_default_armed: bool = True
    runtime_registration: bool = False
    production_state_writes: bool = False
    order_authority: bool = False
    activation_performed: bool = False
    authority: str = AUTHORITY
    version: str = VERSION

    def __post_init__(self) -> None:
        if not isinstance(self.binding, ProjectionInputBinding):
            raise ProjectionComparisonInvariantError(
                "parity receipt requires a typed input binding"
            )
        if (
            not isinstance(self.existing, ProjectionObservation)
            or not isinstance(self.candidate, ProjectionObservation)
            or self.existing.role != "existing"
            or self.candidate.role != "candidate"
        ):
            raise ProjectionComparisonInvariantError(
                "parity receipt requires typed existing and candidate observations"
            )
        if (
            self.existing.input_sha256 != self.binding.input_sha256
            or self.candidate.input_sha256 != self.binding.input_sha256
        ):
            raise ProjectionComparisonInvariantError(
                "both projections must use the identical bound input"
            )
        expected = self._expected_discrepancies()
        discrepancies = tuple(self.discrepancies)
        if discrepancies != expected:
            raise ProjectionComparisonInvariantError(
                "projection discrepancies do not match exact observations"
            )
        expected_state = "matched" if not discrepancies else "blocked"
        if self.state != expected_state:
            raise ProjectionComparisonInvariantError(
                "projection comparison state does not match discrepancies"
            )
        if not self.rollback_default_armed:
            raise ProjectionComparisonInvariantError(
                "projection comparison requires rollback to remain armed"
            )
        if self.authority != AUTHORITY or any(
            (
                self.runtime_registration,
                self.production_state_writes,
                self.order_authority,
                self.activation_performed,
            )
        ):
            raise ProjectionComparisonInvariantError(
                "projection comparison cannot activate or hold runtime authority"
            )
        object.__setattr__(self, "discrepancies", discrepancies)
        expected_digest = sha256(
            _canonical_json(self._digest_payload()).encode("utf-8")
        ).hexdigest()
        supplied = str(self.comparison_sha256 or "").lower().strip()
        if supplied and supplied != expected_digest:
            raise ProjectionComparisonInvariantError(
                "projection comparison digest mismatch"
            )
        object.__setattr__(self, "comparison_sha256", expected_digest)

    def _expected_discrepancies(self) -> tuple[str, ...]:
        old = self.existing.receipt
        new = self.candidate.receipt
        checks = (
            ("previous_revision", old.previous_revision == new.previous_revision),
            ("ledger_append_proof", old.ledger == new.ledger),
            (
                "state_payload_sha256",
                old.next_envelope.payload_sha256
                == new.next_envelope.payload_sha256,
            ),
            ("accounting_version", old.accounting_version == new.accounting_version),
            ("valuation_version", old.valuation_version == new.valuation_version),
            ("risk_version", old.risk_version == new.risk_version),
        )
        return tuple(name for name, passed in checks if not passed)

    def _digest_payload(self) -> Mapping[str, Any]:
        return {
            "authority": self.authority,
            "version": self.version,
            "state": self.state,
            "input_sha256": self.binding.input_sha256,
            "existing_state_payload_sha256": (
                self.existing.receipt.next_envelope.payload_sha256
            ),
            "candidate_state_payload_sha256": (
                self.candidate.receipt.next_envelope.payload_sha256
            ),
            "discrepancies": self.discrepancies,
            "rollback_default_armed": self.rollback_default_armed,
            "runtime_registration": self.runtime_registration,
            "production_state_writes": self.production_state_writes,
            "order_authority": self.order_authority,
            "activation_performed": self.activation_performed,
        }

    def to_dict(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {**self._digest_payload(), "comparison_sha256": self.comparison_sha256}
        )

    @classmethod
    def compare(
        cls,
        *,
        binding: ProjectionInputBinding,
        existing: ProjectionObservation,
        candidate: ProjectionObservation,
    ) -> "ProjectionParityReceipt":
        old = existing.receipt
        new = candidate.receipt
        checks = (
            ("previous_revision", old.previous_revision == new.previous_revision),
            ("ledger_append_proof", old.ledger == new.ledger),
            (
                "state_payload_sha256",
                old.next_envelope.payload_sha256
                == new.next_envelope.payload_sha256,
            ),
            ("accounting_version", old.accounting_version == new.accounting_version),
            ("valuation_version", old.valuation_version == new.valuation_version),
            ("risk_version", old.risk_version == new.risk_version),
        )
        discrepancies = tuple(name for name, passed in checks if not passed)
        return cls(
            binding=binding,
            existing=existing,
            candidate=candidate,
            discrepancies=discrepancies,
            state="matched" if not discrepancies else "blocked",
        )

    @classmethod
    def descriptor(cls) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "target_interface": (
                    "trading.projection_comparison.ProjectionParityReceipt"
                ),
                "identical_input_digest_required": True,
                "exact_discrepancies_reported": True,
                "rollback_default_armed": True,
                "runtime_registration": False,
                "production_state_writes": False,
                "order_authority": False,
                "activation_performed": False,
                "authority": AUTHORITY,
                "version": VERSION,
            }
        )
