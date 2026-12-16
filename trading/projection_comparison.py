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
from trading.transaction import (
    CanonicalTransactionReceipt,
    LedgerAppendProof,
    SingleOwnerProjectionTransaction,
)
from trading.valuation import ProtectedMarkSnapshot


VERSION = "stable-paper-core-v3-projection-parity-2026-12-14-v1"
FIXTURE_VERSION = "stable-paper-core-v3-projection-fixture-2026-12-15-v1"
AUTHORITY = "shadow_only"
_SHA256 = re.compile(r"[0-9a-f]{64}")
_FIXTURE_KEYS = {
    "authority",
    "version",
    "captured_at",
    "source",
    "inputs",
    "existing_receipt",
    "candidate_receipt",
    "comparison",
}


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


def _ledger_payload(proof: LedgerAppendProof) -> Mapping[str, Any]:
    return {
        "previous_total_rows": proof.previous_total_rows,
        "next_total_rows": proof.next_total_rows,
        "previous_epoch_rows": proof.previous_epoch_rows,
        "next_epoch_rows": proof.next_epoch_rows,
        "previous_state_payload_sha256": proof.previous_state_payload_sha256,
        "previous_sha256": proof.previous_sha256,
        "next_sha256": proof.next_sha256,
        "appended_execution_ids": proof.appended_execution_ids,
        "chain_valid": proof.chain_valid,
    }


def _ledger_from_payload(value: Mapping[str, Any]) -> LedgerAppendProof:
    row = dict(value)
    expected = {
        "previous_total_rows",
        "next_total_rows",
        "previous_epoch_rows",
        "next_epoch_rows",
        "previous_state_payload_sha256",
        "previous_sha256",
        "next_sha256",
        "appended_execution_ids",
        "chain_valid",
    }
    if set(row) != expected:
        raise ProjectionComparisonInvariantError("captured ledger schema mismatch")
    row["appended_execution_ids"] = tuple(row["appended_execution_ids"])
    return LedgerAppendProof(**row)


def _envelope_from_payload(value: Mapping[str, Any]) -> CanonicalStateEnvelope:
    row = dict(value)
    expected = {
        "schema_version",
        "authority",
        "version",
        "revision",
        "created_at",
        "payload_sha256",
        "payload",
    }
    if set(row) != expected:
        raise ProjectionComparisonInvariantError("captured StateStore schema mismatch")
    return CanonicalStateEnvelope(**row)


def _receipt_payload(receipt: CanonicalTransactionReceipt) -> Mapping[str, Any]:
    return {
        "previous_revision": receipt.previous_revision,
        "next_envelope": dict(receipt.next_envelope.to_dict()),
        "ledger": _ledger_payload(receipt.ledger),
        "accounting_version": receipt.accounting_version,
        "valuation_version": receipt.valuation_version,
        "risk_version": receipt.risk_version,
        "runtime_registration": receipt.runtime_registration,
        "production_state_writes": receipt.production_state_writes,
        "order_authority": receipt.order_authority,
        "live_authority": receipt.live_authority,
        "ml_execution_authority": receipt.ml_execution_authority,
        "authority": receipt.authority,
        "version": receipt.version,
    }


def _receipt_from_payload(value: Mapping[str, Any]) -> CanonicalTransactionReceipt:
    row = dict(value)
    expected = {
        "previous_revision",
        "next_envelope",
        "ledger",
        "accounting_version",
        "valuation_version",
        "risk_version",
        "runtime_registration",
        "production_state_writes",
        "order_authority",
        "live_authority",
        "ml_execution_authority",
        "authority",
        "version",
    }
    if set(row) != expected:
        raise ProjectionComparisonInvariantError("captured receipt schema mismatch")
    row["next_envelope"] = _envelope_from_payload(row["next_envelope"])
    row["ledger"] = _ledger_from_payload(row["ledger"])
    return CanonicalTransactionReceipt(**row)


@dataclass(frozen=True)
class CapturedProjectionComparisonFixture:
    """Portable identical-input comparison evidence; replay remains read-only."""

    evidence_json: str
    fixture_sha256: str
    runtime_registration: bool = False
    production_state_writes: bool = False
    order_authority: bool = False
    activation_performed: bool = False
    authority: str = AUTHORITY
    version: str = FIXTURE_VERSION

    def __post_init__(self) -> None:
        if self.authority != AUTHORITY or self.version != FIXTURE_VERSION or any(
            (
                self.runtime_registration,
                self.production_state_writes,
                self.order_authority,
                self.activation_performed,
            )
        ):
            raise ProjectionComparisonInvariantError(
                "captured projection fixture must remain read-only"
            )
        try:
            payload = json.loads(self.evidence_json)
            canonical = _canonical_json(payload)
        except (TypeError, json.JSONDecodeError, ValueError) as exc:
            raise ProjectionComparisonInvariantError(
                "captured projection fixture requires canonical JSON"
            ) from exc
        if canonical != self.evidence_json or set(payload) != _FIXTURE_KEYS:
            raise ProjectionComparisonInvariantError(
                "captured projection fixture schema mismatch"
            )
        if payload.get("authority") != AUTHORITY or payload.get("version") != FIXTURE_VERSION:
            raise ProjectionComparisonInvariantError(
                "captured projection fixture contract mismatch"
            )
        if not str(payload.get("captured_at") or "").strip() or not str(
            payload.get("source") or ""
        ).strip():
            raise ProjectionComparisonInvariantError(
                "captured projection fixture requires dated source provenance"
            )
        digest = sha256(canonical.encode("utf-8")).hexdigest()
        if str(self.fixture_sha256 or "").lower().strip() != digest:
            raise ProjectionComparisonInvariantError(
                "captured projection fixture digest mismatch"
            )
        comparison = self.reproduce_comparison()
        if _canonical_json(dict(comparison.to_dict())) != _canonical_json(
            payload["comparison"]
        ):
            raise ProjectionComparisonInvariantError(
                "captured comparison result does not reproduce"
            )
        object.__setattr__(self, "fixture_sha256", digest)

    @classmethod
    def capture(
        cls,
        *,
        current: CanonicalStateEnvelope,
        executions: Iterable[ExecutionSnapshot],
        protected_marks: Iterable[ProtectedMarkSnapshot],
        ledger: LedgerAppendProof,
        risk_date: str,
        risk_limits: RiskLimits,
        created_at: str,
        existing_receipt: CanonicalTransactionReceipt,
        candidate_receipt: CanonicalTransactionReceipt,
        captured_at: str,
        source: str,
    ) -> "CapturedProjectionComparisonFixture":
        execution_rows = tuple(executions)
        mark_rows = tuple(protected_marks)
        binding = ProjectionInputBinding.build(
            current=current,
            executions=execution_rows,
            protected_marks=mark_rows,
            ledger=ledger,
            risk_date=risk_date,
            risk_limits=risk_limits,
            created_at=created_at,
        )
        expected_candidate = SingleOwnerProjectionTransaction.prepare(
            current=current,
            executions=execution_rows,
            protected_marks=mark_rows,
            ledger=ledger,
            risk_date=risk_date,
            risk_limits=risk_limits,
            created_at=created_at,
        )
        if _canonical_json(_receipt_payload(candidate_receipt)) != _canonical_json(
            _receipt_payload(expected_candidate)
        ):
            raise ProjectionComparisonInvariantError(
                "candidate receipt does not reproduce from captured inputs"
            )
        comparison = ProjectionParityReceipt.compare(
            binding=binding,
            existing=ProjectionObservation(
                role="existing",
                input_sha256=binding.input_sha256,
                receipt=existing_receipt,
            ),
            candidate=ProjectionObservation(
                role="candidate",
                input_sha256=binding.input_sha256,
                receipt=candidate_receipt,
            ),
        )
        payload = {
            "authority": AUTHORITY,
            "version": FIXTURE_VERSION,
            "captured_at": str(captured_at or ""),
            "source": str(source or ""),
            "inputs": {
                "current": dict(current.to_dict()),
                "executions": [asdict(row) for row in execution_rows],
                "protected_marks": [asdict(row) for row in mark_rows],
                "ledger": _ledger_payload(ledger),
                "risk_date": str(risk_date or ""),
                "risk_limits": asdict(risk_limits),
                "created_at": str(created_at or ""),
            },
            "existing_receipt": _receipt_payload(existing_receipt),
            "candidate_receipt": _receipt_payload(candidate_receipt),
            "comparison": dict(comparison.to_dict()),
        }
        canonical = _canonical_json(payload)
        return cls(
            evidence_json=canonical,
            fixture_sha256=sha256(canonical.encode("utf-8")).hexdigest(),
        )

    def reproduce_comparison(self) -> ProjectionParityReceipt:
        payload = json.loads(self.evidence_json)
        try:
            inputs = dict(payload["inputs"])
            if set(inputs) != {
                "current",
                "executions",
                "protected_marks",
                "ledger",
                "risk_date",
                "risk_limits",
                "created_at",
            }:
                raise ProjectionComparisonInvariantError(
                    "captured projection input schema mismatch"
                )
            current = _envelope_from_payload(inputs["current"])
            executions = tuple(ExecutionSnapshot(**row) for row in inputs["executions"])
            marks = tuple(ProtectedMarkSnapshot(**row) for row in inputs["protected_marks"])
            ledger = _ledger_from_payload(inputs["ledger"])
            limits = RiskLimits(**inputs["risk_limits"])
            binding = ProjectionInputBinding.build(
                current=current,
                executions=executions,
                protected_marks=marks,
                ledger=ledger,
                risk_date=inputs["risk_date"],
                risk_limits=limits,
                created_at=inputs["created_at"],
            )
            existing = _receipt_from_payload(payload["existing_receipt"])
            candidate = _receipt_from_payload(payload["candidate_receipt"])
            expected_candidate = SingleOwnerProjectionTransaction.prepare(
                current=current,
                executions=executions,
                protected_marks=marks,
                ledger=ledger,
                risk_date=inputs["risk_date"],
                risk_limits=limits,
                created_at=inputs["created_at"],
            )
        except (KeyError, TypeError) as exc:
            raise ProjectionComparisonInvariantError(
                "captured projection fixture evidence is incomplete"
            ) from exc
        if _canonical_json(_receipt_payload(candidate)) != _canonical_json(
            _receipt_payload(expected_candidate)
        ):
            raise ProjectionComparisonInvariantError(
                "captured candidate receipt no longer reproduces"
            )
        return ProjectionParityReceipt.compare(
            binding=binding,
            existing=ProjectionObservation(
                role="existing",
                input_sha256=binding.input_sha256,
                receipt=existing,
            ),
            candidate=ProjectionObservation(
                role="candidate",
                input_sha256=binding.input_sha256,
                receipt=candidate,
            ),
        )

    def captured_current_envelope(self) -> CanonicalStateEnvelope:
        """Return the immutable captured pre-projection StateStore boundary."""
        payload = json.loads(self.evidence_json)
        try:
            return _envelope_from_payload(payload["inputs"]["current"])
        except (KeyError, TypeError) as exc:
            raise ProjectionComparisonInvariantError(
                "captured fixture is missing its current StateStore boundary"
            ) from exc

    @classmethod
    def from_dict(
        cls, value: Mapping[str, Any]
    ) -> "CapturedProjectionComparisonFixture":
        row = dict(value)
        expected = {
            "authority",
            "version",
            "fixture_sha256",
            "evidence",
            "runtime_registration",
            "production_state_writes",
            "order_authority",
            "activation_performed",
        }
        if set(row) != expected:
            raise ProjectionComparisonInvariantError(
                "captured projection fixture export schema mismatch"
            )
        try:
            evidence_json = _canonical_json(row["evidence"])
        except (TypeError, ValueError) as exc:
            raise ProjectionComparisonInvariantError(
                "captured projection fixture export is not canonical JSON"
            ) from exc
        return cls(
            evidence_json=evidence_json,
            fixture_sha256=row["fixture_sha256"],
            runtime_registration=row["runtime_registration"],
            production_state_writes=row["production_state_writes"],
            order_authority=row["order_authority"],
            activation_performed=row["activation_performed"],
            authority=row["authority"],
            version=row["version"],
        )

    def to_dict(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "authority": self.authority,
                "version": self.version,
                "fixture_sha256": self.fixture_sha256,
                "evidence": json.loads(self.evidence_json),
                "runtime_registration": self.runtime_registration,
                "production_state_writes": self.production_state_writes,
                "order_authority": self.order_authority,
                "activation_performed": self.activation_performed,
            }
        )
