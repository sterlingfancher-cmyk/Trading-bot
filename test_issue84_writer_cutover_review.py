from dataclasses import replace
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import pytest

from test_issue84_writer_registration_rehearsal import _registration_boundary
from trading.ledger_writer_contract import CURRENT_OWNER, PRODUCTION_ADAPTER_INTERFACE
from trading.writer_registration_rehearsal import WriterRegistrationRehearsalError
from trading.writer_cutover_review import (
    ExactHeadWorkflowEvidence,
    InactiveWriterRegistrationPlan,
    IndependentCutoverReviewArtifact,
    REQUIRED_WORKFLOWS,
    WriterCutoverReviewError,
)


PR_HEAD = "8" * 40
MAIN_HEAD = "9" * 40
CLEAN_DEPLOYMENT_ID = "a1111111-1111-4111-8111-111111111111"
SPLENDID_DEPLOYMENT_ID = "22222222-2222-4222-8222-222222222222"


def _workflows(*, main_head=MAIN_HEAD, conclusion="success"):
    rows = []
    run_id = 100
    for event, head in (("pull_request", PR_HEAD), ("push", main_head)):
        for name in REQUIRED_WORKFLOWS:
            rows.append(
                ExactHeadWorkflowEvidence(
                    name=name,
                    run_id=run_id,
                    event=event,
                    head_sha=head,
                    conclusion=conclusion,
                )
            )
            run_id += 1
    return tuple(rows)


def _review(tmp_path, **overrides):
    boundary = _registration_boundary(tmp_path)[2]
    arguments = {
        "boundary": boundary,
        "reviewed_diff_sha256": sha256(b"four-file-reviewed-diff").hexdigest(),
        "pull_request_head_sha": PR_HEAD,
        "merged_main_sha": MAIN_HEAD,
        "clean_deployed_sha": MAIN_HEAD,
        "splendid_deployed_sha": MAIN_HEAD,
        "clean_deployment_id": CLEAN_DEPLOYMENT_ID,
        "splendid_deployment_id": SPLENDID_DEPLOYMENT_ID,
        "workflow_evidence": _workflows(),
        "exact_diff_reviewed": True,
        "unresolved_review_threads": 0,
    }
    arguments.update(overrides)
    return IndependentCutoverReviewArtifact.bind(**arguments)


def test_review_binds_exact_inactive_boundary_and_deployment_parity(tmp_path):
    review = _review(tmp_path)
    payload = review.to_dict()

    assert review.state == "reviewed_inactive"
    assert review.independent_review_completed is True
    assert review.deployment_parity_passed is True
    assert review.remaining_blockers == ("runtime_single_writer_registration",)
    assert len(review.workflow_evidence) == 8
    assert payload["runtime_single_writer_registration_proven"] is False
    assert payload["registration_authorized"] is False
    assert payload["runtime_registration"] is False
    assert payload["production_writes"] is False
    assert payload["state_store_commit_authority"] is False
    assert payload["order_authority"] is False
    assert payload["activation_performed"] is False


def test_review_is_deterministic(tmp_path):
    first = _review(tmp_path / "first")
    second = _review(tmp_path / "second")
    assert first == second
    assert first.review_sha256 == second.review_sha256


def test_review_rejects_reused_run_id_across_distinct_evidence_slots(tmp_path):
    rows = _workflows()
    reused = replace(rows[-1], run_id=rows[0].run_id)
    with pytest.raises(WriterCutoverReviewError, match="workflow run IDs must be distinct"):
        _review(tmp_path, workflow_evidence=(*rows[:-1], reused))


def test_review_rejects_one_deployment_claimed_for_both_services(tmp_path):
    with pytest.raises(WriterCutoverReviewError, match="deployment IDs must be distinct"):
        _review(tmp_path, splendid_deployment_id=CLEAN_DEPLOYMENT_ID.upper())


@pytest.mark.parametrize(
    ("override", "message"),
    (
        ({"merged_main_sha": "7" * 40}, "registration boundary drifted"),
        ({"clean_deployed_sha": "7" * 40}, "deployed SHA parity"),
        ({"splendid_deployed_sha": "7" * 40}, "deployed SHA parity"),
        ({"exact_diff_reviewed": False}, "evidence is incomplete"),
        ({"unresolved_review_threads": 1}, "evidence is incomplete"),
        ({"workflow_evidence": _workflows()[:-1]}, "workflow evidence is incomplete"),
        (
            {"workflow_evidence": _workflows(main_head="7" * 40)},
            "workflow head drifted",
        ),
    ),
)
def test_review_rejects_boundary_gate_or_deployment_drift(tmp_path, override, message):
    with pytest.raises(WriterCutoverReviewError, match=message):
        _review(tmp_path, **override)


@pytest.mark.parametrize("override", (
    {"exact_diff_reviewed": "false"},
    {"unresolved_review_threads": False},
    {"runtime_registration": None},
))
def test_review_rejects_nonliteral_gate_values(tmp_path, override):
    with pytest.raises(WriterCutoverReviewError):
        replace(_review(tmp_path), review_sha256="", **override)


def test_workflow_run_id_cannot_be_a_boolean():
    with pytest.raises(WriterCutoverReviewError, match="run id"):
        replace(_workflows()[0], run_id=True)


def test_review_rejects_unvalidated_workflow_row(tmp_path):
    rows = _workflows()
    payload = {**rows[0].to_dict(), "conclusion": "failure"}
    unvalidated = SimpleNamespace(**payload, to_dict=lambda: payload)
    with pytest.raises(WriterCutoverReviewError, match="typed workflow evidence"):
        _review(tmp_path, workflow_evidence=(unvalidated, *rows[1:]))


@pytest.mark.parametrize("override", (
    {"boundary_evidence_complete": "false"},
    {"runtime_registration": None},
    {"registration_authorized": 0},
    {"production_writes": ""},
))
def test_review_rejects_nonliteral_registration_boundary(tmp_path, override):
    boundary = _registration_boundary(tmp_path / "boundary")[2]
    with pytest.raises(WriterRegistrationRehearsalError, match="cannot grant runtime authority"):
        invalid = replace(boundary, proof_sha256="", **override)
        _review(tmp_path / "review", boundary=invalid)


def test_workflow_evidence_rejects_failed_or_unknown_check():
    with pytest.raises(WriterCutoverReviewError, match="did not succeed"):
        ExactHeadWorkflowEvidence(
            name=REQUIRED_WORKFLOWS[0],
            run_id=1,
            event="push",
            head_sha=MAIN_HEAD,
            conclusion="failure",
        )
    with pytest.raises(WriterCutoverReviewError, match="unexpected"):
        ExactHeadWorkflowEvidence(
            name="combined status",
            run_id=1,
            event="push",
            head_sha=MAIN_HEAD,
        )


def test_review_rejects_authority_or_digest_forgery(tmp_path):
    review = _review(tmp_path)
    with pytest.raises(WriterCutoverReviewError, match="runtime authority"):
        replace(review, runtime_registration=True, review_sha256="")
    with pytest.raises(WriterCutoverReviewError, match="digest mismatch"):
        replace(review, review_sha256="f" * 64)


def test_review_descriptor_is_inactive():
    descriptor = IndependentCutoverReviewArtifact.descriptor()
    assert descriptor["registration_boundary_required"] is True
    assert descriptor["pr_and_push_exact_head_workflows_required"] is True
    assert descriptor["clean_splendid_deployment_parity_required"] is True
    assert descriptor["runtime_single_writer_registration_proven"] is False
    assert descriptor["registration_authorized"] is False
    assert descriptor["runtime_registration"] is False
    assert descriptor["production_writes"] is False
    assert descriptor["order_authority"] is False
    assert descriptor["activation_performed"] is False


def _plan(tmp_path, **review_overrides):
    rehearsal, _, boundary = _registration_boundary(tmp_path / "bundle")
    review = _review(tmp_path / "review", boundary=boundary, **review_overrides)
    return InactiveWriterRegistrationPlan(review, boundary, rehearsal)


def test_registration_plan_retains_current_owner_and_resumes_exactly(tmp_path):
    payload = _plan(tmp_path / "first").to_dict()
    rebuilt = _plan(tmp_path / "restart")
    assert rebuilt.verify_resume(payload["plan_sha256"]) == payload
    assert payload["candidate_interface"] == PRODUCTION_ADAPTER_INTERFACE
    assert payload["current_ledger_owner"] == CURRENT_OWNER
    assert payload["default_restart_owner"] == CURRENT_OWNER
    assert payload["rollback_target_owner"] == CURRENT_OWNER
    assert payload["rollback_default_armed"] is True
    assert payload["remaining_blockers"] == ("runtime_single_writer_registration",)
    for key in (
        "candidate_registered", "runtime_registration", "registration_authorized",
        "production_writes", "state_store_commit_authority", "order_authority",
        "activation_performed",
    ):
        assert payload[key] is False


def test_registration_plan_rejects_replaced_review_on_resume(tmp_path):
    payload = _plan(tmp_path / "first").to_dict()
    replaced = _plan(tmp_path / "restart", reviewed_diff_sha256="a" * 64)
    with pytest.raises(WriterCutoverReviewError, match="saved registration plan drifted"):
        replaced.verify_resume(payload["plan_sha256"])


def test_registration_plan_resumes_in_fresh_process_without_writes(tmp_path):
    original = dict(_plan(tmp_path / "original").to_dict())
    saved = tmp_path / "plan.json"
    saved.write_text(json.dumps(original), encoding="utf-8")
    source = Path(__file__).resolve().parent
    child = subprocess.run(
        [sys.executable, "-c", """
import json
from pathlib import Path
from test_issue84_writer_cutover_review import _plan

def snapshot():
    return {p: p.read_bytes() for p in Path('.').rglob('*') if p.is_file()}

plan = _plan(Path('rebuilt'))
with Path('plan.json').open(encoding='utf-8') as saved:
    expected = json.load(saved)
before = snapshot()
for _ in range(2):
    result = plan.verify_resume(expected['plan_sha256'])
    assert json.loads(json.dumps(dict(result))) == expected
assert snapshot() == before, 'resume changed disposable evidence bytes'
"""],
        cwd=tmp_path,
        env={
            "PYTHONPATH": os.pathsep.join(
                (str(source), str(Path(pytest.__file__).resolve().parents[1]))
            ),
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONHASHSEED": "73",
        },
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert child.returncode == 0, child.stderr


def test_registration_plan_rejects_boundary_or_rehearsal_substitution(tmp_path):
    plan = _plan(tmp_path)
    other_boundary = replace(plan.boundary, state_file_sha256="f" * 64, proof_sha256="")
    with pytest.raises(WriterCutoverReviewError, match="reviewed registration boundary drifted"):
        replace(plan, boundary=other_boundary)
    other_rehearsal = replace(plan.rehearsal, version="different-rehearsal", proof_sha256="")
    with pytest.raises(WriterCutoverReviewError, match="reviewed disposable rehearsal drifted"):
        replace(plan, rehearsal=other_rehearsal)
    with pytest.raises(WriterCutoverReviewError, match="requires typed evidence"):
        replace(plan, rehearsal=dict(plan.rehearsal.to_dict()))
