"""Shadow-only registration/rollback rehearsal evidence for Issue #84.

This module binds already-reviewed projection, coordinator, and rollback proofs.
It cannot register a runtime writer, target production storage, or activate
order authority.  Its output intentionally remains blocked on the production
adapter, independent review, and the later single-writer registration decision.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from hashlib import sha256
import json
import re
from types import MappingProxyType
from typing import Any, Mapping

from trading.entrypoint_canary_parity import Issue84DisposableCutoverProof
from trading.ledger_state_coordinator import SandboxLedgerStateCoordinator
from trading.ledger_writer_contract import (
    AUTHORITY,
    ProductionWriterCutoverContract,
)
from trading.projection_comparison import CapturedProjectionComparisonFixture
from trading.state_store import RollbackDrillReceipt


VERSION = "stable-paper-core-v3-writer-registration-rehearsal-2026-12-22-v4"
_SHA256 = re.compile(r"[0-9a-f]{64}")
_GIT_SHA = re.compile(r"[0-9a-f]{40}")
_PROVEN_BLOCKERS = {
    "state_store_commit_coordinator",
    "identical_input_projection_comparison",
    "captured_projection_fixture_replay",
    "registration_rollback_rehearsal",
    "rollback_switch_default_armed",
}
_REQUIRED_REMAINING = {
    "independent_cutover_review",
    "runtime_single_writer_registration",
}
_ADAPTER_REMAINING = {
    "production_adapter_implementation",
    "production_backend_binding",
}
_BOUNDARY_PROVEN = {
    "combined_disposable_cutover_proof",
    "deployed_commit_parity",
    "ledger_state_boundary_parity",
    "production_backend_binding",
    "rollback_receipt_binding",
}


class WriterRegistrationRehearsalError(ValueError):
    """Raised when a rehearsal input is incomplete, drifted, or authoritative."""


def _canonical_json(value: Mapping[str, Any]) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _digest(value: Mapping[str, Any]) -> str:
    return sha256(_canonical_json(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class WriterRegistrationRollbackRehearsal:
    """Digest-bound evidence for an inactive, disposable cutover rehearsal."""

    candidate_interface: str
    contract_sha256: str
    fixture_sha256: str
    comparison_sha256: str
    coordinator_descriptor_sha256: str
    rollback_receipt_sha256: str
    production_adapter_implemented: bool
    production_backend_bound: bool
    production_backend_binding_sha256: str
    baseline_revision: int
    restored_revision: int
    baseline_payload_sha256: str
    restored_payload_sha256: str
    proven_components: tuple[str, ...]
    remaining_blockers: tuple[str, ...]
    state: str = "blocked"
    rollback_switch_default_armed: bool = True
    restart_idempotency_passed: bool = True
    single_writer_exclusivity_passed: bool = True
    fixture_replay_passed: bool = True
    runtime_registration: bool = False
    production_writes: bool = False
    state_store_commit_authority: bool = False
    order_authority: bool = False
    activation_performed: bool = False
    rehearsal_sha256: str = ""
    authority: str = AUTHORITY
    version: str = VERSION

    def __post_init__(self) -> None:
        if self.state != "blocked" or self.authority != AUTHORITY:
            raise WriterRegistrationRehearsalError(
                "registration rehearsal must remain shadow-only and blocked"
            )
        if any(
            (
                self.runtime_registration,
                self.production_writes,
                self.state_store_commit_authority,
                self.order_authority,
                self.activation_performed,
            )
        ):
            raise WriterRegistrationRehearsalError(
                "registration rehearsal cannot hold runtime authority"
            )
        if not all(
            (
                self.rollback_switch_default_armed,
                self.restart_idempotency_passed,
                self.single_writer_exclusivity_passed,
                self.fixture_replay_passed,
            )
        ):
            raise WriterRegistrationRehearsalError(
                "registration rehearsal requires complete replay and rollback proof"
            )
        digests = (
            "contract_sha256",
            "fixture_sha256",
            "comparison_sha256",
            "coordinator_descriptor_sha256",
            "rollback_receipt_sha256",
            "baseline_payload_sha256",
            "restored_payload_sha256",
        )
        for name in digests:
            value = str(getattr(self, name) or "").lower().strip()
            if not _SHA256.fullmatch(value):
                raise WriterRegistrationRehearsalError(
                    f"{name} must be an exact SHA-256 digest"
                )
            object.__setattr__(self, name, value)
        if self.restored_revision != self.baseline_revision + 2:
            raise WriterRegistrationRehearsalError(
                "rollback rehearsal revision lineage mismatch"
            )
        if self.restored_payload_sha256 != self.baseline_payload_sha256:
            raise WriterRegistrationRehearsalError(
                "rollback rehearsal did not restore the captured payload"
            )
        proven = tuple(sorted(set(self.proven_components)))
        remaining = tuple(sorted(set(self.remaining_blockers)))
        if not _PROVEN_BLOCKERS.issubset(proven):
            raise WriterRegistrationRehearsalError(
                "registration rehearsal omitted a proven component"
            )
        if not _REQUIRED_REMAINING.issubset(remaining):
            raise WriterRegistrationRehearsalError(
                "registration rehearsal dropped a required cutover blocker"
            )
        if self.production_backend_bound:
            binding_digest = str(
                self.production_backend_binding_sha256 or ""
            ).lower().strip()
            if (
                not self.production_adapter_implemented
                or not _SHA256.fullmatch(binding_digest)
                or _ADAPTER_REMAINING.intersection(remaining)
            ):
                raise WriterRegistrationRehearsalError(
                    "registration rehearsal backend binding is incomplete"
                )
            object.__setattr__(
                self, "production_backend_binding_sha256", binding_digest
            )
        elif (
            not _ADAPTER_REMAINING.intersection(remaining)
            or self.production_backend_binding_sha256
        ):
            raise WriterRegistrationRehearsalError(
                "registration rehearsal dropped the adapter/backend blocker"
            )
        if set(proven) & set(remaining):
            raise WriterRegistrationRehearsalError(
                "registration rehearsal cannot both prove and retain a blocker"
            )
        object.__setattr__(self, "proven_components", proven)
        object.__setattr__(self, "remaining_blockers", remaining)
        expected = _digest(self._digest_payload())
        supplied = str(self.rehearsal_sha256 or "").lower().strip()
        if supplied and supplied != expected:
            raise WriterRegistrationRehearsalError(
                "registration rehearsal digest mismatch"
            )
        object.__setattr__(self, "rehearsal_sha256", expected)

    def _digest_payload(self) -> Mapping[str, Any]:
        return {
            "authority": self.authority,
            "version": self.version,
            "state": self.state,
            "candidate_interface": self.candidate_interface,
            "contract_sha256": self.contract_sha256,
            "fixture_sha256": self.fixture_sha256,
            "comparison_sha256": self.comparison_sha256,
            "coordinator_descriptor_sha256": self.coordinator_descriptor_sha256,
            "rollback_receipt_sha256": self.rollback_receipt_sha256,
            "production_adapter_implemented": self.production_adapter_implemented,
            "production_backend_bound": self.production_backend_bound,
            "production_backend_binding_sha256": (
                self.production_backend_binding_sha256
            ),
            "baseline_revision": self.baseline_revision,
            "restored_revision": self.restored_revision,
            "baseline_payload_sha256": self.baseline_payload_sha256,
            "restored_payload_sha256": self.restored_payload_sha256,
            "proven_components": self.proven_components,
            "remaining_blockers": self.remaining_blockers,
            "rollback_switch_default_armed": self.rollback_switch_default_armed,
            "restart_idempotency_passed": self.restart_idempotency_passed,
            "single_writer_exclusivity_passed": self.single_writer_exclusivity_passed,
            "fixture_replay_passed": self.fixture_replay_passed,
            "runtime_registration": self.runtime_registration,
            "production_writes": self.production_writes,
            "state_store_commit_authority": self.state_store_commit_authority,
            "order_authority": self.order_authority,
            "activation_performed": self.activation_performed,
        }

    def to_dict(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {**self._digest_payload(), "rehearsal_sha256": self.rehearsal_sha256}
        )

    @classmethod
    def bind(
        cls,
        *,
        contract: ProductionWriterCutoverContract,
        fixture: CapturedProjectionComparisonFixture,
        rollback_receipt: RollbackDrillReceipt,
    ) -> "WriterRegistrationRollbackRehearsal":
        if not isinstance(contract, ProductionWriterCutoverContract):
            raise WriterRegistrationRehearsalError(
                "rehearsal requires a typed production-writer contract"
            )
        if not isinstance(fixture, CapturedProjectionComparisonFixture):
            raise WriterRegistrationRehearsalError(
                "rehearsal requires a typed captured projection fixture"
            )
        if not isinstance(rollback_receipt, RollbackDrillReceipt):
            raise WriterRegistrationRehearsalError(
                "rehearsal requires a typed rollback drill receipt"
            )
        comparison = fixture.reproduce_comparison()
        if comparison.state != "matched" or comparison.discrepancies:
            raise WriterRegistrationRehearsalError(
                "registration rehearsal requires exact projection parity"
            )
        current = fixture.captured_current_envelope()
        if (
            rollback_receipt.baseline_revision != current.revision
            or rollback_receipt.baseline_payload_sha256 != current.payload_sha256
            or rollback_receipt.restored_payload_sha256 != current.payload_sha256
        ):
            raise WriterRegistrationRehearsalError(
                "rollback drill does not bind the captured projection boundary"
            )
        coordinator = dict(SandboxLedgerStateCoordinator.descriptor())
        required_true = (
            "single_process_transaction_lock",
            "restart_idempotent",
            "projection_inputs_bound_before_append",
            "rollback_restored_payload_idempotent",
            "ledger_before_state",
            "exact_next_revision",
        )
        required_false = (
            "runtime_registered",
            "production_write_enabled",
            "places_orders",
            "production_writer_connected",
        )
        if any(coordinator.get(name) is not True for name in required_true) or any(
            coordinator.get(name) is not False for name in required_false
        ):
            raise WriterRegistrationRehearsalError(
                "sandbox coordinator contract drifted from the inactive boundary"
            )
        proven = tuple(sorted(set(contract.blockers) & _PROVEN_BLOCKERS))
        remaining = tuple(sorted(set(contract.blockers) - set(proven)))
        receipt_payload = asdict(rollback_receipt)
        return cls(
            candidate_interface=contract.candidate_interface,
            contract_sha256=contract.contract_sha256,
            fixture_sha256=fixture.fixture_sha256,
            comparison_sha256=comparison.comparison_sha256,
            coordinator_descriptor_sha256=_digest(coordinator),
            rollback_receipt_sha256=_digest(receipt_payload),
            production_adapter_implemented=contract.production_adapter_implemented,
            production_backend_bound=contract.production_backend_bound,
            production_backend_binding_sha256=(
                contract.production_backend_binding_sha256
            ),
            baseline_revision=rollback_receipt.baseline_revision,
            restored_revision=rollback_receipt.restored_revision,
            baseline_payload_sha256=rollback_receipt.baseline_payload_sha256,
            restored_payload_sha256=rollback_receipt.restored_payload_sha256,
            proven_components=proven,
            remaining_blockers=remaining,
            restart_idempotency_passed=(
                rollback_receipt.restart_parity_passed
                and coordinator["restart_idempotent"]
                and coordinator["rollback_restored_payload_idempotent"]
            ),
            single_writer_exclusivity_passed=(
                rollback_receipt.single_writer_exclusivity_passed
                and coordinator["single_process_transaction_lock"]
            ),
        )

    @classmethod
    def descriptor(cls) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "target_interface": (
                    "trading.writer_registration_rehearsal."
                    "WriterRegistrationRollbackRehearsal"
                ),
                "captured_fixture_required": True,
                "typed_rollback_receipt_required": True,
                "rollback_switch_default_armed": True,
                "runtime_registration": False,
                "production_writes": False,
                "order_authority": False,
                "activation_performed": False,
                "authority": AUTHORITY,
                "version": VERSION,
            }
        )


@dataclass(frozen=True)
class WriterRegistrationBoundaryProof:
    """Inactive registration-boundary evidence over one exact cutover bundle."""

    candidate_interface: str
    contract_sha256: str
    cutover_proof_sha256: str
    expected_cutover_proof_sha256: str
    deployed_commit_sha: str
    expected_deployed_commit_sha: str
    rollback_receipt_sha256: str
    ledger_file_sha256: str
    state_file_sha256: str
    proven_components: tuple[str, ...]
    remaining_blockers: tuple[str, ...]
    state: str = "blocked"
    boundary_evidence_complete: bool = True
    registration_authorized: bool = False
    runtime_registration: bool = False
    production_writes: bool = False
    state_store_commit_authority: bool = False
    order_authority: bool = False
    activation_performed: bool = False
    proof_sha256: str = ""
    authority: str = AUTHORITY
    version: str = VERSION

    def __post_init__(self) -> None:
        if self.state != "blocked" or self.authority != AUTHORITY:
            raise WriterRegistrationRehearsalError(
                "registration boundary must remain shadow-only and blocked"
            )
        if self.boundary_evidence_complete is not True or any(
            value is not False for value in (
                self.registration_authorized,
                self.runtime_registration,
                self.production_writes,
                self.state_store_commit_authority,
                self.order_authority,
                self.activation_performed,
            )
        ):
            raise WriterRegistrationRehearsalError(
                "registration boundary cannot grant runtime authority"
            )
        for name in (
            "contract_sha256",
            "cutover_proof_sha256",
            "expected_cutover_proof_sha256",
            "rollback_receipt_sha256",
            "ledger_file_sha256",
            "state_file_sha256",
        ):
            value = str(getattr(self, name) or "").lower().strip()
            if not _SHA256.fullmatch(value):
                raise WriterRegistrationRehearsalError(
                    f"{name} must be an exact SHA-256 digest"
                )
            object.__setattr__(self, name, value)
        for name in ("deployed_commit_sha", "expected_deployed_commit_sha"):
            value = str(getattr(self, name) or "").lower().strip()
            if not _GIT_SHA.fullmatch(value):
                raise WriterRegistrationRehearsalError(
                    f"{name} must be an exact Git commit SHA"
                )
            object.__setattr__(self, name, value)
        if self.cutover_proof_sha256 != self.expected_cutover_proof_sha256:
            raise WriterRegistrationRehearsalError(
                "combined cutover bundle drifted at registration boundary"
            )
        if self.deployed_commit_sha != self.expected_deployed_commit_sha:
            raise WriterRegistrationRehearsalError(
                "deployed commit drifted at registration boundary"
            )
        proven = tuple(sorted(set(self.proven_components)))
        remaining = tuple(sorted(set(self.remaining_blockers)))
        if set(proven) != _BOUNDARY_PROVEN:
            raise WriterRegistrationRehearsalError(
                "registration boundary evidence is incomplete"
            )
        if set(remaining) != _REQUIRED_REMAINING:
            raise WriterRegistrationRehearsalError(
                "registration boundary must retain review and activation blockers"
            )
        object.__setattr__(self, "proven_components", proven)
        object.__setattr__(self, "remaining_blockers", remaining)
        expected = _digest(self._digest_payload())
        supplied = str(self.proof_sha256 or "").lower().strip()
        if supplied and supplied != expected:
            raise WriterRegistrationRehearsalError(
                "registration boundary proof digest mismatch"
            )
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
    def bind(
        cls,
        *,
        contract: ProductionWriterCutoverContract,
        cutover_proof: Issue84DisposableCutoverProof,
        expected_cutover_proof_sha256: str,
        deployed_commit_sha: str,
        expected_deployed_commit_sha: str,
        rollback_receipt_sha256: str,
        current_ledger_file_sha256: str,
        current_state_file_sha256: str,
    ) -> "WriterRegistrationBoundaryProof":
        if not isinstance(contract, ProductionWriterCutoverContract):
            raise WriterRegistrationRehearsalError(
                "registration boundary requires a typed writer contract"
            )
        if not isinstance(cutover_proof, Issue84DisposableCutoverProof):
            raise WriterRegistrationRehearsalError(
                "registration boundary requires the typed combined cutover proof"
            )
        if (
            not contract.production_adapter_implemented
            or not contract.production_backend_bound
            or not contract.production_backend_binding_sha256
        ):
            raise WriterRegistrationRehearsalError(
                "registration boundary requires observational backend binding"
            )
        if rollback_receipt_sha256 != cutover_proof.entrypoint.rollback_receipt_sha256:
            raise WriterRegistrationRehearsalError(
                "rollback receipt drifted at registration boundary"
            )
        if (
            current_ledger_file_sha256
            != cutover_proof.coordinator.recovered_ledger_file_sha256
            or current_state_file_sha256
            != cutover_proof.coordinator.recovered_state_file_sha256
        ):
            raise WriterRegistrationRehearsalError(
                "ledger or StateStore boundary drifted before registration"
            )
        remaining = tuple(
            sorted(set(contract.blockers) - _PROVEN_BLOCKERS - _ADAPTER_REMAINING)
        )
        return cls(
            candidate_interface=contract.candidate_interface,
            contract_sha256=contract.contract_sha256,
            cutover_proof_sha256=cutover_proof.proof_sha256,
            expected_cutover_proof_sha256=expected_cutover_proof_sha256,
            deployed_commit_sha=deployed_commit_sha,
            expected_deployed_commit_sha=expected_deployed_commit_sha,
            rollback_receipt_sha256=rollback_receipt_sha256,
            ledger_file_sha256=current_ledger_file_sha256,
            state_file_sha256=current_state_file_sha256,
            proven_components=tuple(sorted(_BOUNDARY_PROVEN)),
            remaining_blockers=remaining,
        )

    @classmethod
    def descriptor(cls) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "target_interface": (
                    "trading.writer_registration_rehearsal."
                    "WriterRegistrationBoundaryProof"
                ),
                "combined_cutover_proof_required": True,
                "exact_deployed_commit_required": True,
                "rollback_receipt_required": True,
                "exact_ledger_state_boundary_required": True,
                "registration_authorized": False,
                "runtime_registration": False,
                "production_writes": False,
                "order_authority": False,
                "activation_performed": False,
                "authority": AUTHORITY,
                "version": VERSION,
            }
        )
