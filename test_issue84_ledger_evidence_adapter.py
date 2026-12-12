from __future__ import annotations

from dataclasses import replace
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json

import pytest

from trading.ledger import (
    CanonicalLedgerEvidenceAdapter,
    CanonicalLedgerInvariantError,
    LedgerAppendIntent,
    LedgerProjectionObservation,
)
from trading.ledger_writer import SandboxLedgerIntentWriter
from trading.ledger_state_coordinator import SandboxLedgerStateCoordinator
from trading.accounting import ExecutionSnapshot
from trading.risk import RiskLimits
from trading.state import (
    AccountingEpochSnapshot,
    CanonicalStateSnapshot,
    PortfolioSnapshot,
    RiskStateSnapshot,
)
from trading.state_store import CanonicalStateStore
from trading.transaction import CanonicalTransactionInvariantError
from trading.transaction_journal import (
    AppendIntentJournalRecord,
    SandboxAppendIntentJournal,
    SandboxTransactionJournal,
    TransactionJournalInvariantError,
)
from trading.valuation import ProtectedMarkSnapshot


def _coordinator_fixture(tmp_path):
    ledger_path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(ledger_path, (first,))
    state = _state(total_rows=1, epoch_rows=1)
    store = CanonicalStateStore(
        tmp_path / "canonical-state.json", sandbox_io_enabled=True
    )
    store.commit_sandbox(state)
    adapter = CanonicalLedgerEvidenceAdapter(ledger_path)
    intent = adapter.prepare_intent(
        previous=adapter.observe(epoch_id="stable-paper-v5-test"),
        current_state=state,
        executions=(_intended_execution(event="entry", price=100.0),),
    )
    return _open_coordinator(tmp_path), intent


def _open_coordinator(tmp_path):
    return SandboxLedgerStateCoordinator(
        writer=SandboxLedgerIntentWriter(
            tmp_path / "ledger.jsonl", sandbox_io_enabled=True
        ),
        intent_journal=SandboxAppendIntentJournal(
            tmp_path / "append-intent-journal.json", sandbox_io_enabled=True
        ),
        transaction_journal=SandboxTransactionJournal(
            tmp_path / "transaction-journal.json", sandbox_io_enabled=True
        ),
        store=CanonicalStateStore(
            tmp_path / "canonical-state.json", sandbox_io_enabled=True
        ),
    )


def _canonical_json(value):
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    )


def _row(previous_hash, execution_id, action, *, epoch="stable-paper-v5-test"):
    body = {
        "execution_id": execution_id,
        "ledger_version": "test-ledger-v1",
        "recorded_local": "2026-10-10 09:00:00 CDT",
        "accounting_epoch_id": epoch,
        "action": action,
        "symbol": "SPY",
        "side": "long",
        "price": 100.0 if action == "entry" else 101.0,
        "shares": 1.0,
    }
    event_hash = sha256(
        (previous_hash + "|" + _canonical_json(body)).encode("utf-8")
    ).hexdigest()
    return {
        **body,
        "previous_event_hash": previous_hash,
        "event_hash": event_hash,
    }


def _write(path, rows):
    path.write_text(
        "".join(_canonical_json(row) + "\n" for row in rows),
        encoding="utf-8",
    )


def _state(*, total_rows, epoch_rows, epoch_id="stable-paper-v5-test"):
    snapshot = CanonicalStateSnapshot(
        portfolio=PortfolioSnapshot(
            cash=1_000.0,
            equity=1_000.0,
            realized_total=0.0,
            realized_today=0.0,
            unrealized_pnl=0.0,
            positions=(),
            accounting_epoch=AccountingEpochSnapshot(
                epoch_id=epoch_id,
                baseline_type="verified_flat_successor",
                historical_evidence_archived=True,
                validation_hold=False,
            ),
        ),
        risk=RiskStateSnapshot(
            date="2026-10-10",
            day_start_equity=1_000.0,
            day_peak_equity=1_000.0,
            daily_loss_fraction=0.0,
            intraday_drawdown_fraction=0.0,
            halted=False,
        ),
        execution_ledger_rows=total_rows,
        execution_epoch_rows=epoch_rows,
        execution_chain_valid=True,
    )
    return CanonicalStateStore.prepare(
        snapshot=snapshot,
        revision=7,
        created_at="2026-10-10 09:00:00 CDT",
    )


def test_adapter_derives_exact_typed_append_proof_without_writes(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")
    original_prefix = path.read_bytes()

    second = _row(first["event_hash"], "execution-2", "partial_exit")
    _write(path, (first, second))
    observation = adapter.prove_append(
        previous=previous,
        current_state=_state(total_rows=1, epoch_rows=1),
    )

    assert observation.proof.previous_total_rows == 1
    assert observation.proof.next_total_rows == 2
    assert observation.proof.appended_execution_ids == ("execution-2",)
    assert observation.executions[0].sequence == 2
    assert observation.executions[0].event == "exit"
    assert observation.current.ledger_sha256 == sha256(path.read_bytes()).hexdigest()
    assert path.read_bytes().startswith(original_prefix)
    assert observation.production_writes is False
    assert observation.runtime_registration is False
    assert observation.order_authority is False


def test_adapter_rejects_state_or_prefix_boundary_drift(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")
    second = _row(first["event_hash"], "execution-2", "exit")
    _write(path, (first, second))

    with pytest.raises(
        CanonicalLedgerInvariantError,
        match="current StateStore revision",
    ):
        adapter.prove_append(
            previous=previous,
            current_state=_state(total_rows=0, epoch_rows=0),
        )

    with pytest.raises(CanonicalLedgerInvariantError, match="prefix changed"):
        adapter.prove_append(
            previous=replace(previous, ledger_sha256="a" * 64),
            current_state=_state(total_rows=1, epoch_rows=1),
        )

    with pytest.raises(
        CanonicalLedgerInvariantError,
        match="current StateStore revision",
    ):
        adapter.prove_append(
            previous=previous,
            current_state=_state(
                total_rows=1,
                epoch_rows=1,
                epoch_id="stable-paper-v6-other",
            ),
        )


def test_adapter_rejects_tamper_duplicate_and_cross_epoch_append(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")

    tampered = {**first, "price": 999.0}
    _write(path, (tampered,))
    with pytest.raises(CanonicalLedgerInvariantError, match="event hash mismatch"):
        adapter.observe(epoch_id="stable-paper-v5-test")

    duplicate = _row(first["event_hash"], "execution-1", "exit")
    _write(path, (first, duplicate))
    with pytest.raises(CanonicalLedgerInvariantError, match="duplicated"):
        adapter.prove_append(
            previous=previous,
            current_state=_state(total_rows=1, epoch_rows=1),
        )

    other_epoch = _row(
        first["event_hash"],
        "execution-2",
        "exit",
        epoch="stable-paper-v6-other",
    )
    _write(path, (first, other_epoch))
    with pytest.raises(CanonicalLedgerInvariantError, match="crossed"):
        adapter.prove_append(
            previous=previous,
            current_state=_state(total_rows=1, epoch_rows=1),
        )


def test_adapter_rejects_missing_or_empty_append(tmp_path):
    missing = CanonicalLedgerEvidenceAdapter(tmp_path / "missing.jsonl")
    with pytest.raises(CanonicalLedgerInvariantError, match="missing"):
        missing.observe(epoch_id="stable-paper-v5-test")

    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")
    with pytest.raises(CanonicalLedgerInvariantError, match="no new settled append"):
        adapter.prove_append(
            previous=previous,
            current_state=_state(total_rows=1, epoch_rows=1),
        )


def test_adapter_descriptor_has_no_runtime_or_mutation_authority():
    descriptor = CanonicalLedgerEvidenceAdapter.descriptor()
    assert descriptor["authority"] == "shadow_only"
    assert descriptor["runtime_registered"] is False
    assert descriptor["production_writes"] is False
    assert descriptor["reads_environment"] is False
    assert descriptor["places_orders"] is False
    assert descriptor["validates_full_hash_chain"] is True
    assert descriptor["proves_immutable_prefix"] is True
    assert descriptor["prepares_exact_projection"] is True
    assert descriptor["prepares_preappend_intent"] is True
    assert descriptor["binds_settled_append_to_intent"] is True
    assert descriptor["production_writer_accepts_intent"] is False
    assert descriptor["write_ahead_journal_ready"] is False
    assert descriptor["sandbox_durable_intent_writer_ready"] is True


def _intended_execution(
    sequence=2,
    *,
    event="exit",
    price=101.0,
    execution_id="execution-2",
):
    return ExecutionSnapshot(
        sequence=sequence,
        symbol="SPY",
        event=event,
        side="long",
        quantity=1.0,
        price=price,
        timestamp="2026-10-10 09:00:00 CDT",
        execution_id=execution_id,
    )


def _intent_record(intent, *, transaction_id="transaction-84"):
    return AppendIntentJournalRecord(
        transaction_id=transaction_id,
        phase="intent_prepared",
        intent_sha256=intent.intent_sha256,
        projection_input_sha256="1" * 64,
        previous_state_sha256=intent.previous_state_payload_sha256,
        previous_total_rows=intent.previous.total_rows,
        previous_epoch_rows=intent.previous.epoch_rows,
        previous_ledger_sha256=intent.previous.ledger_sha256,
        previous_terminal_event_hash=intent.previous.terminal_event_hash,
        execution_ids=tuple(row.execution_id for row in intent.executions),
        created_at="2026-10-10 09:00:30 CDT",
        updated_at="2026-10-10 09:00:30 CDT",
    )


def _durable_intent_fixture(tmp_path, *, executions=None):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    state = _state(total_rows=1, epoch_rows=1)
    intent = adapter.prepare_intent(
        previous=adapter.observe(epoch_id="stable-paper-v5-test"),
        current_state=state,
        executions=executions or (_intended_execution(),),
    )
    return path, state, intent, _intent_record(intent)


def test_durable_intent_writer_appends_exact_identity_and_restarts_idempotently(
    tmp_path,
):
    path, state, intent, record = _durable_intent_fixture(tmp_path)
    prefix = path.read_bytes()
    writer = SandboxLedgerIntentWriter(path, sandbox_io_enabled=True)

    observation = writer.append_intent(intent, record, state)
    settled = path.read_bytes()

    assert settled.startswith(prefix)
    assert observation.executions == intent.executions
    assert observation.proof.appended_execution_ids == ("execution-2",)
    assert observation.current.total_rows == 2

    restarted = SandboxLedgerIntentWriter(
        path,
        sandbox_io_enabled=True,
    ).append_intent(intent, record, state)
    assert restarted == observation
    assert path.read_bytes() == settled


def _execute_coordinator(
    coordinator, intent, *, transaction_id="transaction-84", mark=101.0
):
    marks = ()
    if mark is not None:
        marks = (
            ProtectedMarkSnapshot(
                symbol="SPY",
                price=mark,
                source="protected-test-mark",
                fresh=True,
                plausible=True,
                observed_at="2026-10-10 09:00:30 CDT",
            ),
        )
    return coordinator.execute(
        intent,
        protected_marks=marks,
        risk_date="2026-10-10",
        risk_limits=RiskLimits(
            max_daily_loss_fraction=0.03,
            max_intraday_drawdown_fraction=0.03,
            hard_realized_loss_fraction=0.02,
        ),
        transaction_id=transaction_id,
        recorded_at="2026-10-10 09:00:30 CDT",
        created_at="2026-10-10 09:00:31 CDT",
    )


def test_sandbox_coordinator_commits_exact_ledger_and_state_once(tmp_path):
    coordinator, intent = _coordinator_fixture(tmp_path)

    receipt = _execute_coordinator(coordinator, intent)
    persisted = coordinator.store.read_sandbox()

    assert receipt.execution_ids == ("execution-2",)
    assert receipt.state_revision == 8
    assert receipt.state_payload_sha256 == persisted.payload_sha256
    assert persisted.snapshot().execution_ledger_rows == 2
    assert persisted.snapshot().portfolio.cash == pytest.approx(900.0)
    assert receipt.runtime_registration is False
    assert receipt.production_writes is False
    assert receipt.order_authority is False
    assert coordinator.intent_journal.read_sandbox().phase == "append_bound"
    assert coordinator.transaction_journal.read_sandbox().phase == "state_committed"


def test_sandbox_coordinator_restart_is_byte_idempotent(tmp_path):
    coordinator, intent = _coordinator_fixture(tmp_path)
    first = _execute_coordinator(coordinator, intent)
    ledger_bytes = coordinator.writer.path.read_bytes()
    state_bytes = coordinator.store.path.read_bytes()

    restarted = SandboxLedgerStateCoordinator(
        writer=SandboxLedgerIntentWriter(
            coordinator.writer.path, sandbox_io_enabled=True
        ),
        intent_journal=SandboxAppendIntentJournal(
            coordinator.intent_journal.path, sandbox_io_enabled=True
        ),
        transaction_journal=SandboxTransactionJournal(
            coordinator.transaction_journal.path, sandbox_io_enabled=True
        ),
        store=CanonicalStateStore(coordinator.store.path, sandbox_io_enabled=True),
    )
    second = _execute_coordinator(restarted, intent)

    assert second == replace(first, recovery_action="already_committed")
    assert restarted.writer.path.read_bytes() == ledger_bytes
    assert restarted.store.path.read_bytes() == state_bytes


def test_sandbox_coordinator_accepts_exact_payload_after_rollback_restore(tmp_path):
    coordinator, intent = _coordinator_fixture(tmp_path)
    committed = _execute_coordinator(coordinator, intent)
    baseline = coordinator.store.read_sandbox()
    ledger_bytes = coordinator.writer.path.read_bytes()
    canary_snapshot = replace(
        baseline.snapshot(),
        risk=replace(
            baseline.snapshot().risk,
            halted=True,
            halt_reason="sandbox rollback drill",
        ),
    )
    canary = CanonicalStateStore.prepare(
        snapshot=canary_snapshot,
        revision=baseline.revision + 1,
        created_at="2026-10-10 09:01:00 CDT",
    )

    rollback = coordinator.store.run_rollback_drill_sandbox(
        tmp_path / "rollback-baseline.json",
        canary_envelope=canary,
        restored_created_at="2026-10-10 09:02:00 CDT",
    )
    restored = coordinator.store.read_sandbox()
    assert rollback.restart_parity_passed is True
    assert restored.revision == baseline.revision + 2
    assert restored.payload_sha256 == baseline.payload_sha256
    assert coordinator.writer.path.read_bytes() == ledger_bytes

    restarted = _open_coordinator(tmp_path)
    retried = _execute_coordinator(restarted, intent)

    assert retried == replace(
        committed,
        state_revision=restored.revision,
        recovery_action="already_committed",
    )
    assert restarted.store.read_sandbox() == restored
    assert restarted.writer.path.read_bytes() == ledger_bytes


def test_sandbox_coordinator_rejects_stale_retry_before_journal_mutation(tmp_path):
    coordinator, first_intent = _coordinator_fixture(tmp_path)
    _execute_coordinator(
        coordinator,
        first_intent,
        transaction_id="transaction-a",
        mark=100.0,
    )
    adapter = CanonicalLedgerEvidenceAdapter(coordinator.writer.path)

    second_intent = adapter.prepare_intent(
        previous=adapter.observe(epoch_id="stable-paper-v5-test"),
        current_state=coordinator.store.read_sandbox(),
        executions=(
            _intended_execution(
                sequence=3,
                event="exit",
                price=101.0,
                execution_id="execution-3",
            ),
        ),
    )
    _execute_coordinator(
        coordinator,
        second_intent,
        transaction_id="transaction-b",
        mark=None,
    )
    durable_paths = (
        coordinator.intent_journal.path,
        coordinator.transaction_journal.path,
        coordinator.writer.path,
        coordinator.store.path,
    )
    before_stale_retry = {path: path.read_bytes() for path in durable_paths}

    with pytest.raises(
        TransactionJournalInvariantError,
        match="intent boundary is no longer current",
    ):
        _execute_coordinator(
            coordinator,
            first_intent,
            transaction_id="transaction-a",
            mark=100.0,
        )

    assert {path: path.read_bytes() for path in durable_paths} == before_stale_retry

    third_intent = adapter.prepare_intent(
        previous=adapter.observe(epoch_id="stable-paper-v5-test"),
        current_state=coordinator.store.read_sandbox(),
        executions=(
            _intended_execution(
                sequence=4,
                event="entry",
                price=102.0,
                execution_id="execution-4",
            ),
        ),
    )
    committed = _execute_coordinator(
        coordinator,
        third_intent,
        transaction_id="transaction-c",
        mark=102.0,
    )
    settled_ledger = coordinator.writer.path.read_bytes()
    settled_state = coordinator.store.path.read_bytes()
    retried = _execute_coordinator(
        _open_coordinator(tmp_path),
        third_intent,
        transaction_id="transaction-c",
        mark=102.0,
    )

    assert committed.execution_ids == ("execution-4",)
    assert committed.state_revision == 10
    assert retried == replace(committed, recovery_action="already_committed")
    assert adapter.observe(epoch_id="stable-paper-v5-test").total_rows == 4
    assert coordinator.writer.path.read_bytes() == settled_ledger
    assert coordinator.store.path.read_bytes() == settled_state


def test_sandbox_coordinator_recovers_crash_after_ledger_append(
    tmp_path, monkeypatch
):
    coordinator, intent = _coordinator_fixture(tmp_path)
    original = coordinator.intent_journal.handoff_projection

    def crash(*args, **kwargs):
        raise RuntimeError("simulated crash after ledger append")

    monkeypatch.setattr(coordinator.intent_journal, "handoff_projection", crash)
    with pytest.raises(RuntimeError, match="simulated crash"):
        _execute_coordinator(coordinator, intent)
    assert CanonicalLedgerEvidenceAdapter(coordinator.writer.path).observe(
        epoch_id="stable-paper-v5-test"
    ).total_rows == 2
    assert coordinator.store.read_sandbox().revision == 7

    monkeypatch.setattr(coordinator.intent_journal, "handoff_projection", original)
    recovered = _execute_coordinator(coordinator, intent)
    assert recovered.state_revision == 8
    assert recovered.recovery_action == "state_commit_replayed"


def test_sandbox_coordinator_rejects_changed_projection_inputs_after_append_crash(
    tmp_path, monkeypatch
):
    coordinator, intent = _coordinator_fixture(tmp_path)

    def crash(*args, **kwargs):
        raise RuntimeError("simulated crash after ledger append")

    monkeypatch.setattr(coordinator.intent_journal, "handoff_projection", crash)
    with pytest.raises(RuntimeError, match="simulated crash"):
        _execute_coordinator(coordinator, intent, mark=101.0)

    durable_paths = (
        coordinator.intent_journal.path,
        coordinator.writer.path,
        coordinator.store.path,
    )
    before_retry = {path: path.read_bytes() for path in durable_paths}
    with pytest.raises(
        TransactionJournalInvariantError,
        match="projection inputs changed on retry",
    ):
        _execute_coordinator(coordinator, intent, mark=102.0)

    assert {path: path.read_bytes() for path in durable_paths} == before_retry


def test_sandbox_coordinator_serializes_competing_retries(tmp_path):
    coordinator, intent = _coordinator_fixture(tmp_path)

    def run(_):
        peer = SandboxLedgerStateCoordinator(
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
        return _execute_coordinator(peer, intent)

    with ThreadPoolExecutor(max_workers=2) as pool:
        receipts = list(pool.map(run, range(2)))

    assert {receipt.state_revision for receipt in receipts} == {8}
    assert CanonicalLedgerEvidenceAdapter(coordinator.writer.path).observe(
        epoch_id="stable-paper-v5-test"
    ).total_rows == 2
    assert coordinator.store.read_sandbox().revision == 8


@pytest.mark.parametrize(
    ("side", "partial_price", "final_price"),
    [("long", 110.0, 105.0), ("short", 90.0, 95.0)],
)
def test_sandbox_coordinator_recovers_complete_lifecycle(
    tmp_path, monkeypatch, side, partial_price, final_price
):
    # An archived row provides a nonempty prefix, but is outside this epoch.
    ledger_path = tmp_path / "ledger.jsonl"
    _write(ledger_path, (_row("", "archived-1", "entry", epoch="archived"),))
    original_prefix = ledger_path.read_bytes()
    coordinator = _open_coordinator(tmp_path)
    coordinator.store.commit_sandbox(_state(total_rows=1, epoch_rows=0))
    adapter = CanonicalLedgerEvidenceAdapter(ledger_path)

    def prepare_fill(sequence, event, quantity, price):
        return adapter.prepare_intent(
            previous=adapter.observe(epoch_id="stable-paper-v5-test"),
            current_state=coordinator.store.read_sandbox(),
            executions=(
                ExecutionSnapshot(
                    sequence=sequence,
                    symbol="SPY",
                    event=event,
                    side=side,
                    quantity=quantity,
                    price=price,
                    timestamp="2026-10-10 09:00:00 CDT",
                    execution_id=f"fill-{sequence}",
                ),
            ),
        )

    entry = prepare_fill(2, "entry", 3.0, 100.0)
    receipt = _execute_coordinator(
        coordinator, entry, transaction_id="entry", mark=100.0
    )
    entry_bytes = ledger_path.read_bytes()
    state = coordinator.store.read_sandbox().snapshot()
    assert receipt.execution_ids == ("fill-2",)
    assert state.portfolio.positions[0].side == side
    assert state.portfolio.positions[0].quantity == 3.0
    assert state.portfolio.cash == pytest.approx(700.0)
    assert state.portfolio.equity == pytest.approx(1_000.0)

    partial = prepare_fill(3, "exit", 1.0, partial_price)
    real_commit = coordinator.store.commit_sandbox

    def lose_acknowledgement(envelope):
        real_commit(envelope)
        raise RuntimeError("simulated interruption after state replacement")

    monkeypatch.setattr(coordinator.store, "commit_sandbox", lose_acknowledgement)
    with pytest.raises(RuntimeError, match="after state replacement"):
        _execute_coordinator(
            coordinator, partial, transaction_id="partial", mark=partial_price
        )

    assert coordinator.transaction_journal.read_sandbox().phase == "ledger_settled"
    persisted = coordinator.store.read_sandbox()
    assert persisted.revision == 9
    partial_bytes = ledger_path.read_bytes()
    partial_state_bytes = coordinator.store.path.read_bytes()
    state = persisted.snapshot()
    assert state.portfolio.positions[0].quantity == 2.0
    assert state.portfolio.cash == pytest.approx(810.0)
    assert state.portfolio.realized_total == pytest.approx(10.0)
    assert state.portfolio.unrealized_pnl == pytest.approx(20.0)
    assert state.portfolio.equity == pytest.approx(1_030.0)

    coordinator = _open_coordinator(tmp_path)
    recovered = _execute_coordinator(
        coordinator, partial, transaction_id="partial", mark=partial_price
    )
    assert recovered.execution_ids == ("fill-3",)
    assert recovered.recovery_action == "already_committed"
    assert recovered.state_revision == 9
    assert coordinator.transaction_journal.read_sandbox().phase == "state_committed"
    assert ledger_path.read_bytes() == partial_bytes
    assert coordinator.store.path.read_bytes() == partial_state_bytes

    final = prepare_fill(4, "exit", 2.0, final_price)
    # A flat projection has no open positions requiring protected marks.
    receipt = _execute_coordinator(
        coordinator, final, transaction_id="final", mark=None
    )
    state = coordinator.store.read_sandbox().snapshot()
    boundary = adapter.observe(epoch_id="stable-paper-v5-test")
    assert receipt.execution_ids == ("fill-4",)
    assert receipt.state_revision == 10
    assert receipt.ledger_sha256 == boundary.ledger_sha256
    assert (boundary.total_rows, boundary.epoch_rows) == (4, 3)
    assert (state.execution_ledger_rows, state.execution_epoch_rows) == (4, 3)
    assert state.execution_chain_valid is True
    assert state.portfolio.positions == ()
    assert state.portfolio.cash == pytest.approx(1_020.0)
    assert state.portfolio.equity == pytest.approx(1_020.0)
    assert state.portfolio.realized_total == pytest.approx(20.0)
    assert state.portfolio.realized_today == pytest.approx(20.0)
    assert state.portfolio.unrealized_pnl == pytest.approx(0.0)
    assert entry_bytes.startswith(original_prefix)
    assert partial_bytes.startswith(entry_bytes)
    assert ledger_path.read_bytes().startswith(partial_bytes)
    rows = [json.loads(line) for line in ledger_path.read_text().splitlines()]
    assert [row["execution_id"] for row in rows] == [
        "archived-1", "fill-2", "fill-3", "fill-4"
    ]
    assert [(row["side"], row["shares"]) for row in rows[1:]] == [
        (side, 3.0), (side, 1.0), (side, 2.0)
    ]


def test_sandbox_coordinator_descriptor_has_no_runtime_authority():
    descriptor = SandboxLedgerStateCoordinator.descriptor()
    assert descriptor["runtime_registered"] is False
    assert descriptor["production_write_enabled"] is False
    assert descriptor["places_orders"] is False
    assert descriptor["ledger_before_state"] is True
    assert descriptor["restart_idempotent"] is True
    assert descriptor["projection_inputs_bound_before_append"] is True
    assert descriptor["rejects_stale_retry_before_journal_mutation"] is True
    assert descriptor["rollback_restored_payload_idempotent"] is True
    assert descriptor["production_writer_connected"] is False


def test_durable_intent_writer_recovers_partial_append(tmp_path, monkeypatch):
    executions = (
        _intended_execution(),
        _intended_execution(
            sequence=3,
            event="entry",
            price=102.0,
            execution_id="execution-3",
        ),
    )
    path, state, intent, record = _durable_intent_fixture(
        tmp_path,
        executions=executions,
    )
    writer = SandboxLedgerIntentWriter(path, sandbox_io_enabled=True)
    original = writer._append_row_locked
    calls = 0

    def fail_second(row):
        nonlocal calls
        calls += 1
        if calls == 2:
            raise RuntimeError("simulated crash after one durable row")
        original(row)

    monkeypatch.setattr(writer, "_append_row_locked", fail_second)
    with pytest.raises(RuntimeError, match="simulated crash"):
        writer.append_intent(intent, record, state)

    assert CanonicalLedgerEvidenceAdapter(path).observe(
        epoch_id="stable-paper-v5-test"
    ).total_rows == 2

    recovered = SandboxLedgerIntentWriter(
        path,
        sandbox_io_enabled=True,
    ).append_intent(intent, record, state)
    assert recovered.executions == executions
    assert recovered.current.total_rows == 3


def test_durable_intent_writer_rejects_substitution_before_mutation(tmp_path):
    path, state, intent, record = _durable_intent_fixture(tmp_path)
    original = path.read_bytes()
    writer = SandboxLedgerIntentWriter(path, sandbox_io_enabled=True)
    substituted = replace(record, intent_sha256="a" * 64, record_sha256="")

    with pytest.raises(CanonicalLedgerInvariantError, match="does not exactly bind"):
        writer.append_intent(intent, substituted, state)
    with pytest.raises(CanonicalLedgerInvariantError, match="StateStore changed"):
        writer.append_intent(
            intent,
            record,
            _state(total_rows=0, epoch_rows=0),
        )

    assert path.read_bytes() == original


def test_durable_intent_writer_rejects_precision_drift_before_mutation(tmp_path):
    path, state, intent, record = _durable_intent_fixture(
        tmp_path,
        executions=(_intended_execution(price=101.0000001),),
    )
    original = path.read_bytes()

    with pytest.raises(CanonicalLedgerInvariantError, match="price.*precision"):
        SandboxLedgerIntentWriter(
            path,
            sandbox_io_enabled=True,
        ).append_intent(intent, record, state)

    assert path.read_bytes() == original


def test_durable_intent_writer_rejects_divergent_partial_append(tmp_path):
    path, state, intent, record = _durable_intent_fixture(tmp_path)
    rows = CanonicalLedgerEvidenceAdapter(path)._read_rows()
    divergent = _row(rows[-1]["event_hash"], "execution-other", "exit")
    _write(path, (*(dict(row) for row in rows), divergent))
    original = path.read_bytes()

    with pytest.raises(CanonicalLedgerInvariantError, match="partial.*diverged"):
        SandboxLedgerIntentWriter(
            path,
            sandbox_io_enabled=True,
        ).append_intent(intent, record, state)

    assert path.read_bytes() == original


def test_durable_intent_writer_serializes_duplicate_callers(tmp_path):
    from concurrent.futures import ThreadPoolExecutor

    path, state, intent, record = _durable_intent_fixture(tmp_path)

    def append(_):
        return SandboxLedgerIntentWriter(
            path,
            sandbox_io_enabled=True,
        ).append_intent(intent, record, state)

    with ThreadPoolExecutor(max_workers=2) as pool:
        observations = list(pool.map(append, range(2)))

    assert observations[0] == observations[1]
    assert observations[0].current.total_rows == 2


def test_durable_intent_writer_completes_journal_handoff_chain(tmp_path):
    intended = _intended_execution(event="entry", price=100.0)
    path, state, intent, _ = _durable_intent_fixture(
        tmp_path,
        executions=(intended,),
    )
    intent_journal = SandboxAppendIntentJournal(
        tmp_path / "append-intent-journal.json",
        sandbox_io_enabled=True,
    )
    record = intent_journal.begin(
        intent,
        transaction_id="transaction-84",
        projection_input_sha256="1" * 64,
        recorded_at="2026-10-10 09:00:30 CDT",
    )

    SandboxLedgerIntentWriter(
        path,
        sandbox_io_enabled=True,
    ).append_intent(intent, record, state)
    projection = CanonicalLedgerEvidenceAdapter(path).prepare_intent_projection(
        intent=intent,
        current_state=state,
        protected_marks=(
            ProtectedMarkSnapshot(
                symbol="SPY",
                price=101.0,
                source="protected-test-mark",
                fresh=True,
                plausible=True,
                observed_at="2026-10-10 09:00:45 CDT",
            ),
        ),
        risk_date="2026-10-10",
        risk_limits=RiskLimits(
            max_daily_loss_fraction=0.03,
            max_intraday_drawdown_fraction=0.03,
            hard_realized_loss_fraction=0.02,
        ),
        created_at="2026-10-10 09:01:00 CDT",
    )
    transaction_journal = SandboxTransactionJournal(
        tmp_path / "transaction-journal.json",
        sandbox_io_enabled=True,
    )
    handoff = intent_journal.handoff_projection(
        intent,
        projection,
        transaction_journal,
        transaction_id="transaction-84",
        recorded_at="2026-10-10 09:01:01 CDT",
    )

    assert handoff.intent_sha256 == intent.intent_sha256
    assert handoff.execution_ids == ("execution-2",)
    assert intent_journal.read_sandbox().phase == "append_bound"
    assert transaction_journal.read_sandbox().phase == "ledger_settled"
    assert state.revision == 7


def test_durable_intent_writer_declares_sandbox_only_authority(tmp_path):
    descriptor = SandboxLedgerIntentWriter.descriptor()
    assert descriptor["authority"] == "shadow_only"
    assert descriptor["runtime_registered"] is False
    assert descriptor["production_write_enabled"] is False
    assert descriptor["sandbox_write_enabled"] is True
    assert descriptor["places_orders"] is False
    assert descriptor["accepts_durable_append_intent"] is True
    assert descriptor["idempotent_partial_append_recovery"] is True
    assert descriptor["append_call_can_override_intent_identity"] is False
    assert descriptor["commits_state_store"] is False
    assert descriptor["production_writer_connected"] is False

    with pytest.raises(PermissionError):
        SandboxLedgerIntentWriter(tmp_path / "ledger.jsonl").append_intent(
            object(),
            object(),
            object(),
        )


def test_preappend_intent_binds_exact_boundary_and_settled_identity(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    state = _state(total_rows=1, epoch_rows=1)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")
    original = path.read_bytes()

    intent = adapter.prepare_intent(
        previous=previous,
        current_state=state,
        executions=(_intended_execution(),),
    )

    assert isinstance(intent, LedgerAppendIntent)
    assert len(intent.intent_sha256) == 64
    assert intent.previous_state_payload_sha256 == state.payload_sha256
    assert intent.production_writes is False
    assert path.read_bytes() == original

    second = _row(first["event_hash"], "execution-2", "exit")
    _write(path, (first, second))
    settled = adapter.prove_intent(intent=intent, current_state=state)

    assert settled.executions == intent.executions
    assert settled.proof.appended_execution_ids == ("execution-2",)
    assert settled.current.total_rows == 2


def test_preappend_intent_rejects_sequence_boundary_and_preparation_drift(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    state = _state(total_rows=1, epoch_rows=1)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")

    with pytest.raises(CanonicalLedgerInvariantError, match="sequences"):
        adapter.prepare_intent(
            previous=previous,
            current_state=state,
            executions=(_intended_execution(sequence=3),),
        )

    second = _row(first["event_hash"], "execution-2", "exit")
    _write(path, (first, second))
    with pytest.raises(CanonicalLedgerInvariantError, match="changed before"):
        adapter.prepare_intent(
            previous=previous,
            current_state=state,
            executions=(_intended_execution(),),
        )


def test_preappend_intent_rejects_substituted_or_changed_append(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    state = _state(total_rows=1, epoch_rows=1)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")
    intent = adapter.prepare_intent(
        previous=previous,
        current_state=state,
        executions=(_intended_execution(),),
    )

    substituted = _row(first["event_hash"], "execution-other", "exit")
    _write(path, (first, substituted))
    with pytest.raises(CanonicalLedgerInvariantError, match="does not exactly match"):
        adapter.prove_intent(intent=intent, current_state=state)

    with pytest.raises(CanonicalLedgerInvariantError, match="StateStore changed"):
        adapter.prove_intent(
            intent=intent,
            current_state=_state(total_rows=0, epoch_rows=0),
        )


def test_preappend_intent_projection_requires_exact_fulfillment(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    state = _state(total_rows=1, epoch_rows=1)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")
    intent = adapter.prepare_intent(
        previous=previous,
        current_state=state,
        executions=(_intended_execution(event="entry", price=100.0),),
    )
    second = _row(first["event_hash"], "execution-2", "entry")
    _write(path, (first, second))

    result = adapter.prepare_intent_projection(
        intent=intent,
        current_state=state,
        protected_marks=(
            ProtectedMarkSnapshot(
                symbol="SPY",
                price=101.0,
                source="protected-test-mark",
                fresh=True,
                plausible=True,
                observed_at="2026-10-10 09:00:30 CDT",
            ),
        ),
        risk_date="2026-10-10",
        risk_limits=RiskLimits(
            max_daily_loss_fraction=0.03,
            max_intraday_drawdown_fraction=0.03,
            hard_realized_loss_fraction=0.02,
        ),
        created_at="2026-10-10 09:01:00 CDT",
    )

    assert isinstance(result, LedgerProjectionObservation)
    assert result.append.executions == intent.executions
    assert result.transaction.ledger == result.append.proof


def test_adapter_binds_observed_append_to_exact_projection(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")
    second = _row(first["event_hash"], "execution-2", "entry")
    _write(path, (first, second))

    result = adapter.prepare_projection(
        previous=previous,
        current_state=_state(total_rows=1, epoch_rows=1),
        protected_marks=(
            ProtectedMarkSnapshot(
                symbol="SPY",
                price=101.0,
                source="protected-test-mark",
                fresh=True,
                plausible=True,
                observed_at="2026-10-10 09:00:30 CDT",
            ),
        ),
        risk_date="2026-10-10",
        risk_limits=RiskLimits(
            max_daily_loss_fraction=0.03,
            max_intraday_drawdown_fraction=0.03,
            hard_realized_loss_fraction=0.02,
        ),
        created_at="2026-10-10 09:01:00 CDT",
    )

    assert isinstance(result, LedgerProjectionObservation)
    assert result.transaction.ledger == result.append.proof
    assert result.transaction.next_envelope.revision == 8
    snapshot = result.transaction.next_envelope.snapshot()
    assert snapshot.execution_ledger_rows == 2
    assert snapshot.execution_epoch_rows == 2
    assert snapshot.portfolio.positions[0].symbol == "SPY"
    assert snapshot.portfolio.cash == pytest.approx(900.0)
    assert snapshot.portfolio.equity == pytest.approx(1_001.0)
    assert result.runtime_registration is False
    assert result.production_writes is False
    assert result.order_authority is False


def test_adapter_projection_fails_closed_without_exact_marks(tmp_path):
    path = tmp_path / "ledger.jsonl"
    first = _row("", "execution-1", "entry")
    _write(path, (first,))
    adapter = CanonicalLedgerEvidenceAdapter(path)
    previous = adapter.observe(epoch_id="stable-paper-v5-test")
    second = _row(first["event_hash"], "execution-2", "entry")
    _write(path, (first, second))

    with pytest.raises(
        CanonicalTransactionInvariantError,
        match="protected marks",
    ):
        adapter.prepare_projection(
            previous=previous,
            current_state=_state(total_rows=1, epoch_rows=1),
            protected_marks=(),
            risk_date="2026-10-10",
            risk_limits=RiskLimits(
                max_daily_loss_fraction=0.03,
                max_intraday_drawdown_fraction=0.03,
                hard_realized_loss_fraction=0.02,
            ),
            created_at="2026-10-10 09:01:00 CDT",
        )
