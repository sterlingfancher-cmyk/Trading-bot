"""Independent, inactive cutover-review evidence for Issue #84.

The review consumes the already-bound registration boundary and exact-head CI /
deployment observations.  It cannot register a writer, call a backend, mutate
state, or authorize activation.  Runtime single-writer registration remains a
separate, unproven blocker after this review artifact is complete.
"""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
import re
from types import MappingProxyType
from typing import Any, Mapping

from trading.entrypoint_canary_parity import Issue84DisposableCutoverProof
from trading.ledger_writer_contract import (
    AUTHORITY,
    CURRENT_OWNER,
    PRODUCTION_ADAPTER_INTERFACE,
)
from trading.writer_registration_rehearsal import WriterRegistrationBoundaryProof


VERSION = "stable-paper-core-v3-independent-cutover-review-2026-12-23-v1"
REVIEW_SOURCE = "repository_exact_head_review"
REQUIRED_WORKFLOWS = (
    "Architecture Debt Regression Gate",
    "Change Safety Audit",
    "Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit",
    "Repository Safety and Performance Audit Validation",
)
_GIT_SHA = re.compile(r"[0-9a-f]{40}")
_SHA256 = re.compile(r"[0-9a-f]{64}")
_DEPLOYMENT_ID = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}"
)


class WriterCutoverReviewError(ValueError):
    """Raised when review evidence is incomplete, drifted, or authoritative."""


def _canonical_json(value: Mapping[str, Any]) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _digest(value: Mapping[str, Any]) -> str:
    return sha256(_canonical_json(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class ExactHeadWorkflowEvidence:
    """One successful workflow observation bound to an exact commit and event."""

    name: str
    run_id: int
    event: str
    head_sha: str
    conclusion: str = "success"

    def __post_init__(self) -> None:
        if self.name not in REQUIRED_WORKFLOWS:
            raise WriterCutoverReviewError("unexpected cutover-review workflow")
        if type(self.run_id) is not int or self.run_id <= 0:
            raise WriterCutoverReviewError("workflow run id must be positive")
        if self.event not in {"pull_request", "push"}:
            raise WriterCutoverReviewError("workflow event must be exact-head PR or push")
        head = str(self.head_sha or "").lower().strip()
        if not _GIT_SHA.fullmatch(head):
            raise WriterCutoverReviewError("workflow requires an exact Git head SHA")
        if self.conclusion != "success":
            raise WriterCutoverReviewError("cutover-review workflow did not succeed")
        object.__setattr__(self, "head_sha", head)

    def to_dict(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "name": self.name,
                "run_id": self.run_id,
                "event": self.event,
                "head_sha": self.head_sha,
                "conclusion": self.conclusion,
            }
        )


@dataclass(frozen=True)
class IndependentCutoverReviewArtifact:
    """Digest-bound review that remains incapable of runtime activation."""

    candidate_interface: str
    registration_boundary_sha256: str
    reviewed_diff_sha256: str
    pull_request_head_sha: str
    merged_main_sha: str
    clean_deployed_sha: str
    splendid_deployed_sha: str
    clean_deployment_id: str
    splendid_deployment_id: str
    workflow_evidence: tuple[ExactHeadWorkflowEvidence, ...]
    remaining_blockers: tuple[str, ...]
    review_source: str = REVIEW_SOURCE
    state: str = "reviewed_inactive"
    independent_review_completed: bool = True
    exact_diff_reviewed: bool = True
    unresolved_review_threads: int = 0
    exact_head_gates_passed: bool = True
    deployment_parity_passed: bool = True
    runtime_single_writer_registration_proven: bool = False
    registration_authorized: bool = False
    runtime_registration: bool = False
    production_writes: bool = False
    state_store_commit_authority: bool = False
    order_authority: bool = False
    activation_performed: bool = False
    review_sha256: str = ""
    authority: str = AUTHORITY
    version: str = VERSION

    def __post_init__(self) -> None:
        if (
            self.review_source != REVIEW_SOURCE
            or self.state != "reviewed_inactive"
            or self.authority != AUTHORITY
        ):
            raise WriterCutoverReviewError("cutover review must remain independent and inactive")
        if not all(
            value is True for value in (
                self.independent_review_completed,
                self.exact_diff_reviewed,
                self.exact_head_gates_passed,
                self.deployment_parity_passed,
            )
        ) or type(self.unresolved_review_threads) is not int or self.unresolved_review_threads != 0:
            raise WriterCutoverReviewError("cutover review evidence is incomplete")
        if any(
            value is not False for value in (
                self.runtime_single_writer_registration_proven,
                self.registration_authorized,
                self.runtime_registration,
                self.production_writes,
                self.state_store_commit_authority,
                self.order_authority,
                self.activation_performed,
            )
        ):
            raise WriterCutoverReviewError("cutover review cannot grant runtime authority")
        for name in (
            "registration_boundary_sha256",
            "reviewed_diff_sha256",
        ):
            value = str(getattr(self, name) or "").lower().strip()
            if not _SHA256.fullmatch(value):
                raise WriterCutoverReviewError(f"{name} must be an exact SHA-256 digest")
            object.__setattr__(self, name, value)
        for name in (
            "pull_request_head_sha",
            "merged_main_sha",
            "clean_deployed_sha",
            "splendid_deployed_sha",
        ):
            value = str(getattr(self, name) or "").lower().strip()
            if not _GIT_SHA.fullmatch(value):
                raise WriterCutoverReviewError(f"{name} must be an exact Git SHA")
            object.__setattr__(self, name, value)
        for name in ("clean_deployment_id", "splendid_deployment_id"):
            value = str(getattr(self, name) or "").lower().strip()
            if not _DEPLOYMENT_ID.fullmatch(value):
                raise WriterCutoverReviewError(f"{name} must be an exact deployment id")
            object.__setattr__(self, name, value)
        if self.clean_deployment_id == self.splendid_deployment_id:
            raise WriterCutoverReviewError("Clean/Splendid deployment IDs must be distinct")
        if not (
            self.clean_deployed_sha
            == self.splendid_deployed_sha
            == self.merged_main_sha
        ):
            raise WriterCutoverReviewError("Clean/Splendid deployed SHA parity failed")
        blockers = tuple(sorted(set(self.remaining_blockers)))
        if blockers != ("runtime_single_writer_registration",):
            raise WriterCutoverReviewError(
                "cutover review must retain runtime single-writer registration blocker"
            )
        object.__setattr__(self, "remaining_blockers", blockers)
        rows = tuple(self.workflow_evidence)
        if any(type(row) is not ExactHeadWorkflowEvidence for row in rows):
            raise WriterCutoverReviewError("cutover review requires typed workflow evidence")
        evidence = tuple(
            sorted(
                rows,
                key=lambda row: (row.event, row.name, row.run_id),
            )
        )
        expected_pairs = {
            (event, name)
            for event in ("pull_request", "push")
            for name in REQUIRED_WORKFLOWS
        }
        observed_pairs = {(row.event, row.name) for row in evidence}
        if observed_pairs != expected_pairs or len(evidence) != len(expected_pairs):
            raise WriterCutoverReviewError("exact-head workflow evidence is incomplete")
        if len({row.run_id for row in evidence}) != len(evidence):
            raise WriterCutoverReviewError("exact-head workflow run IDs must be distinct")
        for row in evidence:
            expected_head = (
                self.pull_request_head_sha
                if row.event == "pull_request"
                else self.merged_main_sha
            )
            if row.head_sha != expected_head:
                raise WriterCutoverReviewError("workflow head drifted from reviewed commit")
        object.__setattr__(self, "workflow_evidence", evidence)
        expected = _digest(self._digest_payload())
        supplied = str(self.review_sha256 or "").lower().strip()
        if supplied and supplied != expected:
            raise WriterCutoverReviewError("cutover review digest mismatch")
        object.__setattr__(self, "review_sha256", expected)

    def _digest_payload(self) -> Mapping[str, Any]:
        return {
            name: (
                tuple(dict(row.to_dict()) for row in value)
                if name == "workflow_evidence"
                else value
            )
            for name, value in (
                (field, getattr(self, field))
                for field in self.__dataclass_fields__
                if field != "review_sha256"
            )
        }

    def to_dict(self) -> Mapping[str, Any]:
        return MappingProxyType(
            {**self._digest_payload(), "review_sha256": self.review_sha256}
        )

    @classmethod
    def bind(
        cls,
        *,
        boundary: WriterRegistrationBoundaryProof,
        reviewed_diff_sha256: str,
        pull_request_head_sha: str,
        merged_main_sha: str,
        clean_deployed_sha: str,
        splendid_deployed_sha: str,
        clean_deployment_id: str,
        splendid_deployment_id: str,
        workflow_evidence: tuple[ExactHeadWorkflowEvidence, ...],
        exact_diff_reviewed: bool,
        unresolved_review_threads: int,
    ) -> "IndependentCutoverReviewArtifact":
        if not isinstance(boundary, WriterRegistrationBoundaryProof):
            raise WriterCutoverReviewError(
                "independent review requires the typed registration boundary"
            )
        if (
            not boundary.boundary_evidence_complete
            or boundary.registration_authorized
            or boundary.runtime_registration
            or set(boundary.remaining_blockers)
            != {"independent_cutover_review", "runtime_single_writer_registration"}
        ):
            raise WriterCutoverReviewError("registration boundary is not review-ready")
        if boundary.deployed_commit_sha != str(merged_main_sha).lower().strip():
            raise WriterCutoverReviewError(
                "registration boundary drifted from reviewed main commit"
            )
        return cls(
            candidate_interface=boundary.candidate_interface,
            registration_boundary_sha256=boundary.proof_sha256,
            reviewed_diff_sha256=reviewed_diff_sha256,
            pull_request_head_sha=pull_request_head_sha,
            merged_main_sha=merged_main_sha,
            clean_deployed_sha=clean_deployed_sha,
            splendid_deployed_sha=splendid_deployed_sha,
            clean_deployment_id=clean_deployment_id,
            splendid_deployment_id=splendid_deployment_id,
            workflow_evidence=workflow_evidence,
            remaining_blockers=("runtime_single_writer_registration",),
            exact_diff_reviewed=exact_diff_reviewed,
            unresolved_review_threads=unresolved_review_threads,
        )

    @classmethod
    def descriptor(cls) -> Mapping[str, Any]:
        return MappingProxyType(
            {
                "target_interface": (
                    "trading.writer_cutover_review.IndependentCutoverReviewArtifact"
                ),
                "registration_boundary_required": True,
                "pr_and_push_exact_head_workflows_required": True,
                "clean_splendid_deployment_parity_required": True,
                "runtime_single_writer_registration_proven": False,
                "registration_authorized": False,
                "runtime_registration": False,
                "production_writes": False,
                "order_authority": False,
                "activation_performed": False,
                "authority": AUTHORITY,
                "version": VERSION,
            }
        )


@dataclass(frozen=True)
class InactiveWriterRegistrationPlan:
    """Bind the reviewed bundle to a default-off paper registration plan.

    This describes a disposition, not an operation: no backend, path, callback,
    or authority-bearing token can be supplied. The underlying disposable proof
    (not the plan) exercised the coordinator restart and rollback canary.
    """

    review: IndependentCutoverReviewArtifact
    boundary: WriterRegistrationBoundaryProof
    rehearsal: Issue84DisposableCutoverProof

    def __post_init__(self) -> None:
        review, boundary, rehearsal = self.review, self.boundary, self.rehearsal
        if not (
            isinstance(review, IndependentCutoverReviewArtifact)
            and isinstance(boundary, WriterRegistrationBoundaryProof)
            and isinstance(rehearsal, Issue84DisposableCutoverProof)
        ):
            raise WriterCutoverReviewError("registration plan requires typed evidence")
        if (
            review.registration_boundary_sha256 != boundary.proof_sha256
            or review.merged_main_sha != boundary.deployed_commit_sha
            or review.candidate_interface != boundary.candidate_interface
            or boundary.candidate_interface != PRODUCTION_ADAPTER_INTERFACE
        ):
            raise WriterCutoverReviewError("reviewed registration boundary drifted")
        if (
            boundary.cutover_proof_sha256 != rehearsal.proof_sha256
            or boundary.rollback_receipt_sha256
            != rehearsal.entrypoint.rollback_receipt_sha256
            or boundary.ledger_file_sha256
            != rehearsal.coordinator.recovered_ledger_file_sha256
            or boundary.state_file_sha256
            != rehearsal.coordinator.recovered_state_file_sha256
        ):
            raise WriterCutoverReviewError("reviewed disposable rehearsal drifted")

    def to_dict(self) -> Mapping[str, Any]:
        payload = {
            "version": "stable-paper-core-v3-inactive-registration-plan-v1",
            "review_sha256": self.review.review_sha256,
            "registration_boundary_sha256": self.boundary.proof_sha256,
            "rehearsal_sha256": self.rehearsal.proof_sha256,
            "reviewed_main_sha": self.review.merged_main_sha,
            "current_ledger_owner": CURRENT_OWNER,
            "default_restart_owner": CURRENT_OWNER,
            "rollback_target_owner": CURRENT_OWNER,
            "rollback_default_armed": True,
            "candidate_interface": self.review.candidate_interface,
            "candidate_registered": False,
            "remaining_blockers": self.review.remaining_blockers,
            "authority": AUTHORITY,
            "runtime_registration": False,
            "registration_authorized": False,
            "production_writes": False,
            "state_store_commit_authority": False,
            "order_authority": False,
            "activation_performed": False,
        }
        return MappingProxyType({**payload, "plan_sha256": _digest(payload)})

    def verify_resume(self, expected_plan_sha256: str) -> Mapping[str, Any]:
        """Check an exact saved plan digest; never restore runtime ownership."""
        payload = self.to_dict()
        if payload["plan_sha256"] != expected_plan_sha256:
            raise WriterCutoverReviewError("saved registration plan drifted")
        return payload
