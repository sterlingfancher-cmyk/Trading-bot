Warning: truncated output (original token count: 109741)
Total output lines: 6488

# Project Handoff — start here (December 12, 2026, Central)

## 2026-12-12 Issue #84 — projection inputs bound before append; PR #334 open

Current main remains `feaa64e09ead6c61cce80c94c23bc31d0f493e04` from the
accepted PR #332 merge. One next bounded sandbox-only restart/idempotency defect
was demonstrated: the append-intent journal bound execution and ledger identity
before mutation, but did not bind the protected marks, projection-state
revision, risk date/limits or StateStore creation time used to construct the
post-append projection. A crash after ledger append and before transaction
journal handoff could therefore accept different projection inputs on a same-ID
retry.

Draft PR #334 on `fix/issue84-projection-input-binding-20261212`, exact published
head `97d5e35439e72befb914166bac6365bd98604605`, adds a canonical pre-append
`projection_input_sha256`, rejects changed inputs before any additional durable
mutation, and preserves terminal committed retry behavior. It remains isolated:
no runtime registration, production writer, broker/order authority, strategy,
AI, risk-threshold, configuration or deployment change. The complete Issue #84
suite passes 134 tests plus 21 subtests; compileall and whitespace checks pass.
A simulated post-append crash regression proves a changed mark is rejected and
the journal, ledger and StateStore bytes remain unchanged. Repository Safety run
`48989391428` passed. At the durable checkpoint Change Safety `48989391420`,
Architecture Debt `48989391348`, and refactor/runtime `48989391386` were still
running, so both provider exact-head Gunicorn smokes remain pending and no merge
or deployment acceptance is claimed. Issue #84 comment `7653923669` and Issue
#325 comment `7653923916` contain the exact checkpoint.

Fresh read-only Railway status at 09:06 CST showed Splendid deployment
`0cc9e3b9-f5bf-49d7-b6bb-4cc922d6bffc` and Clean deployment
`1be0e5ce-a21a-4beb-9e21-7b37c6a93ee0` still SUCCESS/online with one running
replica and an attached volume each, no 24-hour failures, warnings or criticals,
and no applying work. Clean retains the old empty staged patch recorded by the
provider. No deploy, production writer activation, broker/state mutation or
Clean stop occurred. The December 1 stabilization milestone remains failed;
private broker/account evidence still gates broker reconciliation and Clean
retirement and was not re-requested.

Next executable step: inspect all four exact-head runs and both Gunicorn jobs for
PR #334. Merge only after every mandatory gate and exact-diff review pass; then
require merge-head gates and settled read-only Splendid acceptance. Do not
activate a production writer or stop Clean under this work item.

Settled follow-up at 09:15 CST: all four exact-head workflows passed at the
unchanged PR head, including exact Gunicorn bootstrap job `150680183850` and
startup job `150680184070`. PR #334 squash-merged as exact main
`b40d4236205c54cd908cb70f4df2440719491bb4`; all four merge-head workflows
also passed. Railway auto-deployed that exact main without operator action to
Splendid `062d40ce-6f00-4443-8611-db3278ebbd71` and Clean
`0010200d-02c6-4585-aabe-b7cba684046b`, both SUCCESS/online.

Splendid settled after 152.806 seconds of runtime registration. Read-only
bootstrap was ready/delegating with `places_orders=false`; self-check passed all
10 checked components; compact daily audit passed 11/0/0. Accounting remained
complete at 225 parsed rows with zero coverage/economic issues. Canonical parity
remained exact at 313 total / 225 current-epoch / 225 state rows, digest
`89f4018e3b49335195930e2bb257d42f11f947d5e7048717f9034a819a2dee57`,
last execution `80ca977de6ea41739f59aaa196b100aa`. The internal simulation was
flat at $13,094.56 equity and $13,094.556999 cash, $0 realized/unrealized today,
risk unhalted, market data 108/108 classified, and the enabled runner recorded a
healthy weekend skip. No new lifecycle exists, so the daily reviewed boundary
and explicit missing/unmatched per-execution AI observations remain unchanged.
Issue comments `7654066250` (#84), `7654076009` (#324), and `7654066458`
(#325) record acceptance and the unchanged private-broker blocker.

No production writer was registered or activated; no broker/state/history,
strategy/risk/AI, credential, halt or Clean-stop action occurred. Resume roadmap
#328's isolated comparison/rollback work behind the unregistered contract.
Private broker evidence still gates ownership reconciliation and Clean
retirement; the missed December 1 milestone remains failed.

## 2026-12-11 Issue #84 — PR #332 merged; settled acceptance in progress

PR #332 was re-reviewed at exact amended head
`d013bc0cef785e5f303e4a5f0c14680d96b491e6`. All four mandatory exact-head
workflows passed: repository `48575459041`, architecture `48575458996`, Change
Safety `48575459039`, and refactor/runtime `48575459017`. The exact Gunicorn
startup smoke in refactor job `149254624557` and exact Gunicorn bootstrap smoke
in Change Safety job `149254624933` both passed. The only skipped job was the
draft-only runtime research snapshot. The two-file remote diff remained limited
to the sandbox coordinator and its regression; it added no runtime registration,
production writer, broker/order authority, strategy, risk or configuration
change. The PR was marked ready and squash-merged as exact main
`feaa64e09ead6c61cce80c94c23bc31d0f493e04`.

Railway auto-deployed that exact main to both existing services without an
operator action. Splendid deployment `0cc9e3b9-f5bf-49d7-b6bb-4cc922d6bffc`
and Clean deployment `1be0e5ce-a21a-4beb-9e21-7b37c6a93ee0` reached provider
`SUCCESS` with rollback available. This confirms the still-unresolved duplicate
main auto-deploy dependency; it does not authorize a Clean stop and does not
attribute broker orders. At the first post-deploy read, Splendid bootstrap was
still `loading` in `legacy_wsgi_import` and all read-only paper routes returned
HTTP 503. Therefore provider deployment is proven but settled Splendid runtime
acceptance, the daily lifecycle review, and the exact post-deploy audit remain
pending at this checkpoint. Do not claim runtime acceptance from provider
`SUCCESS` alone.

No production writer was activated, no Clean service was stopped, and no
runner, halt, state, volume, credentials, broker or reporting automation was
changed. The Dec 1 milestone remains failed, now 10 days past due. Next
executable step: wait for this exact Splendid deployment to settle, then capture
read-only deployment identity, audit/accounting/ledger parity, risk, runner,
market data, recent journal lifecycle and shadow-AI bindings. If startup does
not settle, record the exact phase/log evidence and treat that as the active
runtime blocker.

Settled follow-up at 09:09 CST: Splendid reached bootstrap `ready` after
146.608 seconds of runtime registration and reported exact main `feaa64e...`,
deployment `0cc9e3b9...`, `places_orders=false`, advisory-only sentinel pass,
runner enabled/successful and persistent-state richness parity. The compact
audit passed with zero accounting coverage/economic issues across 225 rows,
canonical chain/parity exact at 313 total / 225 current-epoch / 225 state rows,
flat internal simulation equity/cash $13,094.56, realized today -$12.59,
unrealized $0, risk unhalted, and market-data status pass (one request remained
in flight at that snapshot). Last canonical execution was
`80ca977de6ea41739f59aaa196b100aa`. This is settled runtime acceptance of the
sandbox-only code, not broker evidence and not production-writer activation.

Fresh Clean read-only evidence reports the same exact SHA and deployment
`1be0e5ce...`, bootstrap ready, persistent `/data` state and runner enabled, but
the audit still fails: equity/cash -$26,064.31, accounting WARN with 193
coverage and 50 economic issues across 303 rows, canonical 55 rows versus 37
state rows with 18 omissions, and the retained daily-loss halt. Clean was not
stopped or repaired. Its continuing runner and shared-main auto-deploy remain a
separate-writer dependency; neither current runtime exposes broker account
fingerprints or broker order IDs, so current Alpaca ownership remains blocked
on private broker evidence and no broker pause is claimed.

Daily feedback review (observed 09:08-09:10 CST) advanced the durable reviewed
boundary through exact exit `80ca977de6ea41739f59aaa196b100aa` and ledger
digest `89f4018e...` at 313 rows. The four previously open December 10 entries
closed with exact lifecycle bindings: SNDK entry `6b3c4e...` -> exit
`0262aeee...` (-$1.67, structure stop), BTDR `9eb48e...` -> `19d1f8d...`
(-$0.55, tight stop), STX `9ec604c...` -> `e689658b...` (-$41.83, structure
stop), and RIOT `0380ef3...` -> `b1526df0...` (-$0.63, profit-lock exit).
December 11 GLW short `b5376b7f...` -> `80ca977d...` closed -$12.59 at its
structure stop. Partial exits are not counted as additional trades. Exact
path evidence marks STX and GLW quarantined; the other three December 10 paths
are valid. The read-only shadow-AI status proves only an integrity-valid
500-record store and a fresh-process reviewer with zero current results; it
does not expose per-execution records. AI observations for all five lifecycle
pairs are therefore explicitly missing/unmatched.

Supported finding: the four December 10 closures lost $44.68 in total, with
STX contributing $41.83, but that dominant path is quarantined and the sample
is too small for a strategy conclusion. Most useful bounded hypothesis: first
determine whether the STX/GLW stop outcomes have valid quote provenance and an
exact shadow observation before treating the concentration as entry/exit
performance. Disposition **blocked** on read-only price-provenance evidence and
per-execution shadow records; next action is the bounded evidence join, not a
strategy or risk change.

# Project Handoff — start here (December 10, 2026, Central)

## 2026-12-10 Issue #84 — stale retry mutation repaired on PR #332

PR #332 exact head `b74285708d8c6e36d3c88a12a35b4f8651538e6d`
passed all four mandatory workflows (repository `48332710630`, architecture
`48332710653`, Change Safety `48332710623`, refactor/runtime `48332710624`)
including both exact Gunicorn smokes. Independent review then reproduced a
pre-existing coordinator defect: after transactions A and B committed, a
delayed retry of A failed only after replacing the active append-intent slot,
so the next valid C was blocked despite unchanged ledger and StateStore.

The same branch now checks the requested intent's exact StateStore payload and
canonical ledger boundary under the coordinator lock before any journal write
when the active slot belongs to another transaction. A stale retry therefore
fails without changing either journal, the ledger or StateStore; same-ID
recovery retains the reviewed path. The regression byte-compares all four
durable artifacts across the rejected retry, then proves C commits once and an
exact retry is idempotent. Seven affected invariant suites pass 164 tests plus
36 subtests and `git diff --check` passes. Publish the two-file amendment to
PR #332, re-review its exact diff, and require every exact-head workflow and
Gunicorn smoke again before readiness/merge. No runtime registration,
production writer, broker authority, strategy/risk change or deployment is
included.

Fresh Splendid read-only evidence at 09:02 CST remains on accepted main
`065144194cc42b767addcf5bd3f6243a1db2ed03`, deployment
`51d9c791-7bbb-4a76-938c-40ebeb867cb9`. Daily audit passes: accounting has
zero coverage/economic issues across 219 rows; canonical ledger is chain-valid
at 307 total / 219 current-epoch and state rows with exact parity; risk is
unhalted; runner and market-data accounting pass. Internal simulation equity
is $13,156.62 with $10,827.95 cash, $0 realized today, $4.80 unrealized, and
open STX/RIOT/SNDK/BTDR positions. This is not Alpaca evidence.

Daily feedback review checkpoint: reviewed through the prior closed execution
`cea52ed8fcff4e76a1b77e2d59b4aabe` and the four newer exact entry IDs
`9ec604c46eaa44708727f781e83a36c8`,
`0380ef3d50e34cd99aefc2c9970f7ce1`,
`6b3c4e3e61b0425fb333ed7eea94f121`, and
`9eb48e57b8e641be81191bd2bd41cbfe`. These are open entries, not completed
trades; no new completed lifecycle or supported performance finding exists.
The attempted public shadow-AI status routes returned 404, so observations for
all four entries are explicitly missing/unmatched rather than inferred from
collection counts. Actionable hypothesis: exact AI outcome binding remains a
retrieval/integrity gap, not a strategy result; disposition **blocked** pending
the correct read-only evidence route and eventual exit IDs. Next action remains
finish the active PR #332 gate cycle, then perform the bounded journal/AI join.
The Dec 1 milestone remains failed, now 9 days past due; #324/#325 broker,
Clean restore and cost gates are unchanged.

# Project Handoff — start here (December 9, 2026, Central)

## 2026-12-09 Issue #84 — settled merge acceptance; rollback-restored retry proof in review

Splendid settled on exact main `065144194cc42b767addcf5bd3f6243a1db2ed03`
and deployment `51d9c791-7bbb-4a76-938c-40ebeb867cb9`. Read-only evidence at
09:03-09:06 CST showed bootstrap `ready`, accounting coverage complete with
zero coverage/economic issues, canonical chain valid, 303 total / 215 current
epoch and state rows with exact parity, risk unhalted, runner enabled and
successful, market-data accounting complete, and a flat account at $13,151.82.
The canonical ledger's latest committed execution was
`cea52ed8fcff4e76a1b77e2d59b4aabe` at 2026-12-08 14:16:00 CST. This accepts
the merged code on Splendid; it is internal simulation evidence only, not
Alpaca broker evidence. No endpoint, service, runner, state, credential or
broker control was changed.

Branch `fix/issue84-rollback-restored-idempotence-20261209` implements the
smallest remaining sandbox fallback proof. A terminal coordinator retry now
accepts an exact already-committed payload restored under a later monotonic
StateStore revision while still requiring the exact ledger digest/row boundary,
payload digest, intent binding and execution IDs. A new regression commits one
ledger/state transaction, runs the typed archive/canary/restore drill, proves
the canonical ledger is byte-unchanged and the restored payload/restart parity
are exact, then retries through a new coordinator without another ledger or
state write. Production writer registration, order authority, strategy, risk
thresholds and runtime composition remain absent. Focused validation passed
163 tests plus 36 subtests; `git diff --check` passed. Exact head/PR and required
CI are the next checkpoint after commit; do not merge or deploy before every
exact-head gate passes.

Daily feedback review checkpoint: reviewed authoritative ledger evidence
through execution `cea52ed8fcff4e76a1b77e2d59b4aabe` (2026-12-08 14:16 CST).
The ledger advanced by two rows from the prior reviewed boundary (301/213 to
303/215) and is flat/parity-clean, but the compact read-only surfaces did not
expose both rows' exact entry/exit lifecycle binding or any matched shadow-AI
observation. Those two rows and their AI observations are explicitly
missing/unmatched for performance review; no new supported performance finding
is claimed. The actionable hypothesis remains that an exact journal/AI join
will classify the pair without changing strategy; disposition **blocked** on
the two row payloads plus matching AI cycle/candidate/outcome IDs, next action
is a bounded read-only join after the active rollback proof. The missed Dec 1
review remains failed and is now 8 days past due; #325 gates are unchanged.

# Project Handoff — start here (December 8, 2026, Central)

## 2026-12-08 Issue #84 — full sandbox lifecycle/restart proof merged; settled runtime still loading

PR #331 was independently reviewed in place rather than duplicated. Its exact
head `9e69549fe52daf2b3b9e9eceeb391f568be674cd` adds one test-only long/short
lifecycle proof on the accepted #330 coordinator: entry, partial exit and final
exit are separate durable transactions; interruption occurs after StateStore
replacement but before the transaction journal acknowledges completion; a new
coordinator then retries the identical intent byte-idempotently. The proof
checks exact execution IDs and quantities, immutable ledger prefix and valid
chain, no second state revision/write, projected cash/equity/realized and
unrealized P/L, and final flatness for both sides. No runtime registration,
production writer, broker/order authority, strategy, risk or configuration
change was added.

Independent focused validation passed 102 tests. The exact PR head passed all
four required workflows: repository `48067018590`, architecture
`48067018804`, Change Safety `48067018715`, and refactor/runtime
`48067018579`; the impact-aware/canonical suites and both exact Gunicorn smokes
passed. PR #331 was made ready and squash-merged as exact main
`065144194cc42b767addcf5bd3f6243a1db2ed03`. At the checkpoint, GitHub exposed
no push workflow runs for that merge head; do not claim merge-head CI.

Railway read-only inventory now independently confirms both projects are bound
to repo `sterlingfancher-cmyk/Trading-bot`, branch `main`, with one replica in
`us-west2`, no staged changes and separate persistent volumes. Clean is
`dazzling-dedication` / `Clean` / `Trading-bot`, service
`8908449b-3051-4ce1-a265-93626950ea83`, 5 GB volume
`fad31ab5-a2e3-4ea3-a9eb-6d66916343bf` at `/data`; variable names show an
Alpaca endpoint/key pair, `AUTO_TRADING`, `REQUIRE_CONFIRM`, `RUN_KEY` and
`STATE_DIR` are present, but no values were read. Splendid is
`splendid-creativity` / `production` / `web`, service
`e2c3c5df-5b06-4aec-b0a0-25110b13e641`, separate 5 GB volume
`2cb20b10-5ce8-4e4c-ad60-57612a28b036` at `/app/data`; its reported variable
names contain only shadow-AI metadata and no broker key names. This strengthens
the current dependency/account boundary but does not attribute historical
Alpaca orders or prove that no external key client exists.

Main auto-deployed to both services without an operator action. Clean deployment
`b6c8e7d0-a8bc-4ff6-8c06-674eabeed729` and Splendid deployment
`51d9c791-7bbb-4a76-938c-40ebeb867cb9` both reached Railway `SUCCESS` at exact
commit `0651441...` and retain provider rollback. Splendid Gunicorn booted and
listened on port 8080. Public read-only `/bootstrap-status` advanced from
legacy import to `runtime_worker_registration`, with the pre-WSGI risk guard
passing and `places_orders=false`, but remained `loading` after 239 seconds and
reported slow active registration. Therefore deployment success is recorded,
but settled Splendid endpoint acceptance is **not** claimed. Clean runtime
health was not independently accepted; its deploy log tail was dominated by
yfinance/pandas deprecation warnings. No service, volume, variable, runner,
halt, credential, history or broker state was changed.

Next executable step: resume settled read-only Splendid acceptance for exact
main `0651441...`; if startup completes, capture deployment identity, status,
audit, accounting, canonical-ledger parity, risk/runner/market-data and latest
receipt without calling `/paper/run`. If registration remains stuck, record the
exact phase/log evidence and open a bounded runtime-startup repair before the
next architecture proof. Once settled, roadmap #328's next isolated engineering
step is the smallest sandbox rollback/parity rehearsal: prove fallback preserves
the canonical ledger and reconciles restored StateStore state, without
registering a production writer. Broker reconciliation and Clean retirement
remain separately blocked; no production writer activation or Clean stop is
authorized.

# Project Handoff — start here (December 1, 2026, Central)

Repository: sterlingfancher-cmyk/Trading-bot. Owner: primary engineering agent. Read the live [roadmap #328](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/328), current main and open PRs before starting. This section supersedes dated instructions below. Do not reset the missed December 1 deadline or treat scheduled runs as completed engineering.

**Resume here:** [PR #327](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/327) is open, not merged or deployed at this check. Head b059386d72ffaa35c35477e77fe31bb6d628f7c3 pins ledger owner and target interface in the cutover contract. 16 focused tests passed locally; all four exact-head workflows report success. Inspect the published diff, affected invariants, Gunicorn smoke steps and current mergeability against latest main. Revalidate if the head changes. Merge only after required gates; verify settled Splendid deployment and runtime before marking shipped.

**Engineering path (#84):** Next implement the isolated ledger writer adapter and state coordinator. Test long/short entries, partial/final exits, retry after interruption between journal/ledger/state, and competing writers. Require exactly one event per fill, matching quantities, equity and P/L, intact hash chain, and rollback/restart without history edits. Compare projections on identical inputs. No automatic production writer activation. Keep rules sole execution authority, AI shadow-only, paper-only, hard-risk limits intact. Never clear a halt for acceptance or casually call /paper/run.

**Separate operational track (#324/#325):** Splendid (splendid-creativity, web-production-e1796.up.railway.app) is the authoritative INTERNAL simulator. Clean (dazzling-dedication, trading-bot-clean.up.railway.app) is a separate legacy service with a volume and retained halt. Alpaca PAPER is a third accounting context. On Dec 1 morning both services reported 78d36138198eeec0895ecef998539467e4943edb and places_orders=false. Splendid passed with 272 ledger rows and 184 current-epoch rows matching state. Clean had 55 ledger rows, 37 state rows and 18 omissions. Neither current journal provides broker order IDs. Pre-close report: Splendid equity $13,229.83, realized +$9.77 and unrealized +$88.65 (simulation, not broker or final close). Profitability not demonstrated.

The [Dec 1 hard review](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/325#issuecomment-7315311645) accepted 0/5 milestones fully. April API fills, operator confirmation of no manual trades, attribution of the April NVDA order to Clean, and Clean volume evidence were already supplied. Reuse the dated records below. Other April orders must not be attributed as exact matches without evidence. Current broker ownership/open orders/positions, full reconciliation, restorable Clean backup, provider dependencies and measured savings remain separate gates. Preserve evidence; no Clean stop, deletion, broker changes or credentials requested in chat. Verify rollback and obtain required operator cutover decision before stopping compute/auto-deploy; verify next normal release reaches Splendid only and measure actual savings. Unavailable provider evidence does NOT block isolated #84 engineering.

**After stabilization:** #321 owns session performance evidence (net costs, drawdown, holding time, exit reasons; Nov 11 low-participation case). #202 owns the frozen hold_10d comparison. No duplicate jobs, tuning on the forward sample or promotion without VALIDATION_POLICY.md gates.

**Cadence and accountability:** Existing engineering task 6aa2a44f99ec8191bb987523ff3f984b (9 am Central Mon–Sat) now advances the first unblocked architecture dependency. Existing pre-close task 6aa89db639708191b585c791625a71d8 (2:45 pm Central weekdays) reports one concise update in the main chat: trades, P/L, engineering change, test/outcome, next action. Distinguish unavailable from zero and pre-close from final. No repeated screenshot requests. Escalate only a specific owner-only decision; name what it blocks. Do not create duplicate tasks. Update this handoff with actual PRs, tests and deployment evidence.

Historical source: full Dec 1 checkpoint at 48a7899b454514e6f59e615868c1b97f6185ba28, including the November evidence and earlier main history. The following entries and prior summary are archival, not current priorities.

---
# Project Handoff — Authoritative Current Trading Runtime

Last updated: 2026-11-07 (checkpoint consolidation; latest runtime identity evidence below is dated 09:03:10 CST)
Repository: `sterlingfancher-cmyk/Trading-bot`
Current priority: **Issue #325 emergency stabilization and broker/runtime reconciliation**, with related Issue #324.
Latest verified runtime-code commit: `78d36138198eeec0895ecef998539467e4943edb`, recorded on both Clean and Splendid in the November 6 checkpoint.
This documentation update does not establish a new deployment or runtime acceptance.

## Current status and next executable action

Read this section before the historical log. Older entries describe their dated
state and are not current instructions. Later corrections supersede earlier
claims; in particular, the November 2 source review corrects the October 31
historical broker-submit conclusion.

| Context | Latest verified finding | Remaining limitation |
| --- | --- | --- |
| Splendid / `web-production-e1796.up.railway.app` | Authoritative internal paper simulation; November 6 audit passed with 188 chain-valid ledger rows, 100 current-epoch rows, exact projection parity and clean accounting/risk/runner/market data. The MU/MTZ simulated shorts closed and the account was flat. | Internal simulation activity is not evidence of Alpaca broker orders or broker P/L. |
| Clean / `trading-bot-clean.up.railway.app` | Verified historical Alpaca PAPER API-key consumer. Nine successive April 21 ARM/SNOW-capable submit revisions ran successfully only here; current tracked code has no active broker-order path. Legacy state remains halted and unreconciled. | The repeated-deploy mechanism is strong attribution evidence but individual broker fills are not joined; preserve configuration, volume and rollback evidence. |
| Alpaca PAPER brokerage | Screenshots prove displayed April orders were filled market orders from source `access_key`; the user's no-manual-trades statement is retained as operator attestation. The Apr 22 batch is compatible with Clean's broader April revision family, not with only the final revision. | Immutable order/client IDs, key-to-service binding, current open orders, exact timestamp timezone and other credential consumers remain unverified. |
| Historical Tradier integration | Focused November 7 scan found an Apr 9-10 production-endpoint Tradier option-order function in 83 revisions deployed across both Railway projects. The function was dead in every inspected snapshot: exactly one `place_trade(` occurrence (its definition), no scheduler, and the `/webhook` route never called it. A successor without Tradier deployed successfully to both services. | This is evidence of historical provider configuration, not evidence that a Tradier order executed. Current Railway credential presence remains unavailable without authenticated configuration access. |

**Completed investigation:** Alpaca screenshots prove API-key submission but
not deterministic service ownership. At least 24 Apr 22 orders share one
submitted timestamp, mix buys and sells, and include symbols outside final
Clean revision `c24fd2b...`; that one revision cannot explain the complete
batch. Focused history now proves nine successive ARM/SNOW-capable, mixed-order
revisions were successfully deployed on Clean and failed on Splendid. Their
ungated import-started schedulers and lack of open-order deduplication provide a
credible rapid-redeploy duplication path. No revision retained broker IDs, so
this remains strong attribution rather than an exact fill join.

**Next executable action:** obtain read-only Alpaca PAPER April 13–22 order
details with immutable order/client IDs and timestamp timezone, plus current
broker positions/open orders and masked key/client usage. Test the Apr 22 batch
against the nine Clean deployment IDs and bind every order to Clean or an
explicit exception without exposing secrets. Also capture only the presence or
absence (never values) of any retained Tradier credential variables in both
Railway services. Recovered local rows remain optional corroboration only.

**Consolidation remains blocked:** establish current broker ownership and
reconciliation, then capture Railway cost baseline, Clean configuration/volume
attachment and retained-volume rollback proof before proposing a compute stop.
No service stop, broker pause, credential change, halt release, history rewrite
or new execution authority is implied by this handoff.

**Deferred work:** Issue #321 evidence adapter, Issue #84 architecture/cutover,
Issue #202 frozen `hold_10d` validation and AI/ML promotion remain subordinate
to emergency stabilization. Historical Issue #222 evidence remains preserved;
the prior unresolved discrepancy is non-promotable. Do not use older held-v5
or restart descriptions as permission to manually change current state.

**Provenance:** consolidated the complete November 4 handoff checkpoint from
`checkpoint/emergency-stabilization-20261104`, commit
`1e31ba7eae628503cf266cc5f2224a4b31a7ef80`, source blob
`58f3ec31dce4db0fcaed2ce4282ae7cff46a2dec`.
Latest issue records:
https://github.com/sterlingfancher-cmyk/Trading-bot/issues/324#issuecomment-6708711400
and
https://github.com/sterlingfancher-cmyk/Trading-bot/issues/325#issuecomment-6708711708.
The November 7 checkpoint is on
`checkpoint/emergency-stabilization-20261107`.
The existing main history and all checkpoint sections are preserved below.
When resuming, read current main and the latest Issue #325 checkpoint; verify
fresh runtime evidence before any operational decision.

## Historical evidence log — dated entries, superseded where corrected

## 2026-10-20 Issue #84 — production-writer interface contract — IN PROGRESS

Exact main remains `b7a2a99b931c24642800698dd94252ad63bee802` and no
competing repair PR is open. Scheduled run `39355742816`, runtime job
`118409979777`, passed on exact main. Artifact `12235675564` is bound to that
commit; its connector digest independently matches the downloaded ZIP SHA-256
`8f39638295d14b80611a37fa1e8bcd821da6d704ae54427b951fb6815488d3ff`.
The 2026-10-19 20:51:47 CDT observational snapshot is PASS with 13/13
reachable, sentinel quiet on exact main, self-check/audit/accounting/canonical
chain/parity/risk/runner/market data passing, and the account flat at cash
`13047.46948294168` / equity `13047.47`. The fresh risk day is not halted. The
immutable ledger remains chain-valid and parity-clean at 118 rows, digest
`0c521518fabcbd90745d8a61f78aec8a2ba2e7f3c9d1523f7843dd076047998b`.
Governed v5 remains active/pass. V1 remains running at 1200 rows; V2 and
ablation remain not-run; forward shadow is ineligible; Issue #202 / `hold_10d`
remain frozen. Standard capture still omits X-Ray, so whole-session no-entry
attribution remains inconclusive; no duplicate capture or research job was
launched.

The active branch is
`fix/issue84-production-writer-interface-20261020`. It adds the typed
`LedgerIntentWriter` protocol and a digest-bound
`ProductionWriterCutoverContract`. Inspection is read-only and requires a
candidate to accept the exact durable intent plus its journal record and
unchanged StateStore envelope; validate the full chain; recover partial appends
idempotently under an interprocess lock; and forbid caller-selected identity,
StateStore commit, order authority, runtime registration and production writes.
The resulting contract retains the existing
`canonical_execution_ledger.append_execution` owner and records five mandatory
blockers: independent cutover review, production adapter implementation,
single-writer runtime registration, StateStore commit coordination and a
default-armed rollback switch. It cannot self-approve, activate or hold paper,
live or AI execution authority, and inspection never invokes the candidate.

Focused production-contract, ledger-adapter, atomic-journal and single-owner
regressions pass 77/77. The staged full structural audit remains at 80 duplicate
groups, 137 informational findings, 32 critical findings and 104 warnings—the
same counts as accepted main—with no finding in the new module. Compile and
exact-diff checks pass. Impact-aware validation, remote publication and every
mandatory exact-head gate remain pending.

Next executable step: complete local impact-aware validation, publish one
focused PR and require every exact-head gate including both Gunicorn smokes.
This contract does not implement or activate a production adapter; that remains
a separately reviewed future seam after this contract is accepted.

## 2026-10-19 Issue #84 — durable-intent sandbox writer — MERGED; SETTLED DEPLOYMENT ACCEPTED

PR #311 was squash-merged as exact main
`b7a2a99b931c24642800698dd94252ad63bee802`. Its exact repaired PR head
`1f1ac5b7f76b422219e99f6f0f7edd1836697ca4` passed repository validation
`39268068336`, architecture debt `39268068476`, change safety `39268068428`
and refactor/runtime `39268068533`; both exact-head Gunicorn smokes passed.
Merge-head repository validation `39268428949`, architecture debt
`39268429099`, change safety `39268429082` and refactor/runtime
`39268429303` also passed, including both merge-head Gunicorn smokes. Runtime
job `118114801446` passed exact-head Splendid acceptance, read-only capture,
governed evidence build and artifact upload. Artifact `12193854528` has
independently verified ZIP SHA-256
`756f578562feded350b2f930f75683c922b1e7a856038c9067dfa84994a90dd9`.
The 2026-10-19 09:29:18 CDT settled snapshot is PASS with 13/13 reachable,
sentinel quiet on exact main, self-check/audit/accounting/chain/parity/risk,
runner and market data passing. The account is flat at cash
`13047.46948294168` / equity `13047.47`; the fresh risk day is not halted.
The immutable ledger remains chain-valid and parity-clean at 118 rows, digest
`0c521518fabcbd90745d8a61f78aec8a2ba2e7f3c9d1523f7843dd076047998b`.
Governed v5 is active/pass. V1 remains running at 1200 rows; V2 and ablation
remain not-run; forward shadow remains ineligible; Issue #202 / `hold_10d`
remain frozen. Standard capture still omits X-Ray, so whole-session no-entry
attribution remains inconclusive. No duplicate capture was launched.

The active branch is `fix/issue84-durable-intent-writer-20261019`. It adds a
separate `SandboxLedgerIntentWriter` that requires explicit sandbox I/O, the
typed `LedgerAppendIntent`, its exact digest-valid
`AppendIntentJournalRecord`, and the unchanged prior StateStore envelope. The
writer verifies the full existing chain and exact prior boundary, fixes every
row identity and hash from the durable intent, appends only the missing suffix
under an interprocess lock, fsyncs each row and directory, and deterministically
recovers a crash after any partial multi-row append. An already-complete retry
is byte-idempotent. Substituted records, StateStore drift, prefix/boundary drift,
precision drift, extra rows and any non-exact partial row fail closed before a
new mutation.

The focused proof now covers exact identity, restart idempotence, partial-append
recovery, substitution and divergent-prefix rejection, duplicate concurrent
callers, sandbox authority, and the full durable-intent → append → projection →
settled-journal handoff. Ledger-adapter, atomic-journal and single-owner tests
pass 63/63 locally. This remains a bounded shadow seam: it is not runtime
registered, cannot target production without explicit sandbox enablement, does
not call the production writer, commit StateStore, place orders, clear risk,
or change strategy/live/AI authority. PR #311's first exact head
`f9b92b92093d02283b3b5af765e594c1216c5375`
failed architecture run `39267264575`, job `118109993615`: artifact
`12194031586` proved that the new writer's nine-line process-lock body
duplicated the transaction-journal implementation, adding exactly one
duplicate-function group and one informational finding, with no new critical
or warning findings. The bounded repair uses an equivalent context-managed
file lock. Focused writer tests pass 19/19, and the full structural report
returns duplicate groups from 81 to the base 80 and info findings from 138 to
137 while critical/warning totals remain unchanged. The validated final writer
blob is `f1898c9215846660ef5cf70da1c55698ab44c3e1`; no failed old-head workflow
was rerun. The next separately reviewed interface contract is active above;
PR #311 did not activate a production writer or StateStore commit.

## 2026-10-17 Issue #84 — recoverable intent-to-transaction handoff — MERGED; SETTLED DEPLOYMENT ACCEPTED

PR #310 was squash-merged as exact main
`3d4b478c290a5b10cda2e93aba8b7abea3b7eea9`. Its exact PR head
`f75ee82bb4dd3e5cb633be068c5df6fc4d6c2cb1` passed all mandatory gates:
repository validation `39039053176`, architecture debt `39039053185`, change
safety `39039053114`, and refactor/runtime `39039053113`; both exact-head
Gunicorn smokes passed. Merge-head repository validation `39039174616`,
architecture debt `39039174540`, change safety `39039174663`, and
refactor/runtime `39039174553` also passed their code gates and both Gunicorn
smokes. Runtime job `117415182117` passed the explicit exact-head Splendid
deployment-acceptance step for `3d4b478c...`, completed its read-only capture,
governed evidence build and artifact upload, and settled successfully. Artifact
`12103532158` has verified ZIP SHA-256
`9acdf00c50477b80ae9d8941342c67df67d4bd5745f1ba4e9f890cf4099cd2cd`.

The pre-merge fresh scheduled workflow
`38990420815`, runtime job `117271370876`, completed successfully on that
then-current main `d424db...`. Artifact `12084343044` has independently
verified ZIP SHA-256
`51125ee010906559e14595352ef5389eab72647c8b3caa43a6c48d24312b4e6d`.
Its observational snapshot was generated 2026-10-16 at 20:20:30 CDT and is
WARN solely because the hard daily-loss protection is active. All 13 surfaces
are reachable; application/listener readiness, sentinel, runner, market data,
accounting and canonical chain/projection pass. The account is flat at cash
`13047.46948294168` / equity `13047.47`, with realized-today P/L `-723.82`.
The canonical ledger is chain-valid and parity-clean at 118 rows with digest
`0c521518fabcbd90745d8a61f78aec8a2ba2e7f3c9d1523f7843dd076047998b`.
The terminal SNOW short entered at `310.80` and exited at `528.61`, realizing
`-723.82`; the 3% absolute daily-loss halt correctly latched at 5.256% realized
loss / 5.337% peak drawdown. No halt was cleared and no state, history, risk
limit or execution evidence was changed. Performance V1 remains running at
1200 rows; V2 and ablation remain not-run; forward shadow remains ineligible;
Issue #202 / `hold_10d` remain frozen. The standard capture still omits X-Ray,
so it does not prove whole-session coverage or the cause of the prior all-day
no-entry session.

The merged implementation adds a digest-bound
`TransactionJournalHandoffReceipt` and a sandbox-only
`SandboxAppendIntentJournal.handoff_projection(...)` transition. After an
exact immutable append has already been observed and projected, the handoff
serializes one coordinator lock, verifies the original intent and transaction
identity, durably binds the intent, prepares the exact canonical transaction
journal and advances it to `ledger_settled`. Each write is independently
idempotent, so retry closes crashes after intent binding, transaction prepare
or transaction settlement. Substitution, conflicting identity, cross-directory
journals and divergent ledger/execution evidence fail closed.

This is a bounded shadow architecture repair, not production writer
activation. It does not call the canonical ledger writer, commit StateStore,
register runtime authority, place orders, change strategy/risk behavior, clear
the retained halt, rewrite evidence or grant live/AI authority. The descriptor
continues to report `invokes_production_writer=false` and
`commits_state_store=false`; it now reports only the reviewed journal-to-journal
handoff as ready with `handoff_recovery=idempotent_stepwise_retry`. Focused
atomic-journal, ledger-adapter and single-owner regressions pass 55/55 locally.
Local impact-aware validation also passed at its exact local commit: 99
architecture/policy tests plus 55 focused regressions, with zero new critical
findings. The remote branch was exactly one commit ahead / zero behind main,
and the three published blobs matched their local Git object IDs.

The subsequent separately reviewed writer-adapter seam is now active above;
no runtime cutover or StateStore commit is authorized by this handoff.

## 2026-10-16 Issue #84 — durable pre-append intent journal — ACCEPTED; HANDOFF NEXT

PR #309 was squash-merged as exact main
`d424db053363dc05a5f56b3945cdfcdbb075853a`. Its exact PR head
`8f5a68d20d7490177a99bc21e8eaf72f2fe32e37` passed Repository workflow
`38912964748`, Architecture workflow `38912964772`, Change Safety workflow
`38912965023` and Refactor/runtime workflow `38912964700`. Both required
exact-head Gunicorn smokes passed. The merge head passed Repository workflow
`38913329582`, Architecture workflow `38913329320`, Change Safety workflow
`38913330056` and Refactor/runtime workflow `38913329220`. Runtime job
`117014941259` completed successfully: exact-head Splendid deployment
acceptance, the read-only capture, governed evidence build and artifact upload
all passed. Acceptance artifact `12052105469` has independently verified ZIP
SHA-256
`89dba92b640fefbbda3dde28e338a7bf7b2ab0d3438ed4ca9334721ddf828ce5`,
acceptance digest
`dd688437b025854f7646d7431afb8ceddac0baad5a40a7ad03a35ca72065ea32`
and decision digest
`54863f7ecec955730cc464d5e6743fa9ec7a269c85a7ea21f86f20e09a3738b0`.

The settled acceptance capture was generated on 2026-10-16 at 09:14:49 CDT.
All 13 read-only surfaces are reachable; listener/application readiness,
self-check, compact audit, accounting, canonical chain/projection, risk,
runner, market data and sentinel pass. The account is flat at cash
`13771.293025192768` / equity `13771.29`, with realized-today P/L `0.0`.
Risk is not halted and the fresh risk baseline is clean at the same equity.
The canonical ledger is chain-valid and parity-clean at 116 rows with digest
`ad1b56f81fa98efb98419d6695352c2129d2cb80cbb4cd747297e824dc3406d1`;
the latest MRNA entry/exit lifecycle is terminal. Governed v5 remains
active/pass. Performance V1 remains running at 1200 rows; V2 and ablation
remain not-run, and forward shadow remains ineligible, so Issue #202 /
`hold_10d` stay frozen. The standard capture again omitted the X-Ray endpoint.
It cannot establish whole-session X-Ray coverage or the cause of an all-day
no-entry session; that investigation remains inconclusive.

The accepted change adds a separate sandbox-only
`SandboxAppendIntentJournal` for the typed
`LedgerAppendIntent` introduced by PR #308. The journal durably records the
pre-append identity contract before any append, binds only the exact settled
`LedgerProjectionObservation`, permits an abort only while both the immutable
ledger boundary and StateStore payload remain exact, serializes the active
owner across processes, is restart-idempotent and archives terminal records
immutably before slot reuse. Record digests cover the intent, prior boundary,
StateStore digest, execution identities, phase and settled ledger digest.
Substitution, tampering, boundary drift, StateStore drift and conflicting
owners fail closed.

This is still an intermediate shadow architecture repair. It deliberately
does not hand off to the existing settled transaction journal, invoke the
production writer, commit StateStore, register in the runtime, place orders,
change risk/strategy behavior, clear a halt or grant live/AI authority. Its
descriptor reports `transaction_journal_handoff_ready=false`,
`invokes_production_writer=false` and `commits_state_store=false`. Focused
atomic-journal, ledger-adapter and single-owner regressions pass 49/49;
the impact-aware audit passed 99 canonical invariants plus the 49 focused
tests. Exact-diff review, every mandatory exact-head and merge-head gate, both
Gunicorn smokes, review, merge and settled Splendid acceptance are complete.

Next executable step: implement the subsequent bounded seam on a fresh branch
from exact current main—an explicit atomic handoff from this durable intent
journal through the production append into the settled transaction journal.
Require focused crash-window, duplicate, restart and concurrency regressions;
do not claim write-ahead completeness or activate the writer before that
separately reviewed transition exists.

## 2026-10-15 Issue #84 — settled projection recovery; pre-append intent — IN PROGRESS

PR #307 is fully settled on exact main
`957d418f90fda012eaf475916b77a8d48aa808c2`. Merge-head Refactor/runtime
workflow `38579024169`, job `115904303637`, completed successfully with every
step passing, including exact-head Splendid acceptance, the 13/13 read-only
capture, governed evidence construction and artifact upload. Artifact
`11901713838` has independently verified ZIP SHA-256
`36433024dca4f61251b3290ddbad85e96fb79e1007c6d44bba5e65324372fbd9`,
acceptance digest
`0383a18c15396c367dd01c8b826552f6e0847507eb5a2a173708ac89f49c80c4`
and decision digest
`52ca9111aef5cff16f4a0a98e2967af6ad44078d657ee2675c054c861b887703`.

The observational capture is clean: self-check, compact audit, sentinel,
runner, market data, accounting, canonical chain/projection and risk pass;
governed v5 is active/pass; risk is not halted; and the account is flat at
cash `13772.372185594942` / equity `13772.37`, with realized-today P/L
`-5.15`. The canonical ledger is chain-valid and parity-clean at 112 rows with
digest `0bdbbca838c5a9f901eb583fe7761c6464644ad2c7bd2142dbb7c9cd3081b52d`.
The two new terminal rows form an ordinary ZS entry/exit lifecycle. Performance
V1 remains running at 1200 rows; V2 and ablation remain not-run, and forward
shadow remains ineligible, so Issue #202 / `hold_10d` stay frozen. The standard
capture still did not request `/paper/entry-pipeline-xray-status`; it does not
establish whole-session X-Ray coverage or the cause of an all-day no-entry
session.

The active branch is `fix/issue84-preappend-intent-20261015`. The next bounded
gap is now explicit: the reviewed journal can bind and recover an already
settled immutable append, but the production ledger writer still creates its
UUID, timestamp and hashes internally, so the system has no typed pre-append
identity contract. The branch adds a shadow-only `LedgerAppendIntent` that
binds the exact current StateStore payload, immutable ledger boundary, strict
next sequences and complete execution identities before an append. Intent
preparation rereads and verifies the full ledger and refuses a stale boundary.
A later append can be promoted to projection evidence only when its prior
boundary, StateStore digest and every execution field exactly match the
intent; substitution, sequence drift, ledger movement and StateStore drift
fail closed.

This is an intermediate architecture repair, not writer activation or a
completed write-ahead journal. The descriptor explicitly reports
`production_writer_accepts_intent=false` and `write_ahead_journal_ready=false`.
It performs no ledger/state write, runtime registration, order action, risk or
strategy change, live action or AI authority grant. Focused ledger adapter,
single-owner transaction and atomic-journal regressions pass 42/42; compile
and whitespace checks pass. Exact-diff review, impact-aware validation,
mandatory exact-head workflows, both Gunicorn smokes, review, merge and
settled Splendid acceptance remain pending.

Next executable step: publish this exact branch as the single Issue #84 repair
path, open its PR, run every mandatory exact-head gate, and review the exact
diff. If all gates pass, merge and require merge-head gates plus settled
read-only Splendid acceptance. The subsequent bounded seam is persistence of
the typed intent in the sandbox journal and an explicit writer handoff; do not
claim write-ahead readiness or production activation before those separately
reviewed stages exist.

## 2026-10-14 Issue #84 — PR #306 accepted; projection-bound recovery — IN PROGRESS

PR #306 is fully settled on exact main
`f0efd1fee7887a90cda4609c0f8986f8df6d7045`. Runtime workflow
`38411546562`, job `115345596302`, completed successfully after the prior
checkpoint. Every job step passed, including exact-head Splendid acceptance,
the 13/13 read-only runtime capture, governed evidence construction, artifact
upload and research snapshot status. Artifact `11821698070` has ZIP SHA-256
`fccb792dc66f36c8bb8f47df604126c53f6b28288fb4d0aa93ccdd3f08a72b41`;
its deployed commit is exact, acceptance digest is
`3b83e1e3f0ac9bd81de137872fec170ffb4123869da09e6db57bf8c285fef026`
and decision digest is
`3cbc1645bbcec8b41359187d4263c382e3e0fcc1b4b68e3e6198b8524802ad56`.

The accepted capture is clean and observational: self-check, compact daily
audit, sentinel, runner, market data, accounting, ledger chain/projection and
risk all pass; the account is flat at cash/equity approximately
`13777.52048 / 13777.52`; risk is not halted; governed v5 is active/pass; and
the canonical ledger remains 110 rows / 22 current-epoch rows with digest
`bf7bf548ddf0562e015e32d60f52b5a7839792b3bac756b111d52029c22b2d4a`.
Performance V1 remains running at 1200 rows; V2 and ablation remain not-run,
and forward shadow remains ineligible, so Issue #202 / `hold_10d` stay frozen.
The capture did not request `/paper/entry-pipeline-xray-status`; consequently
the new 120-cycle X-Ray retention is deployed but no whole-session coverage or
all-day cause is claimed. Ordinary cycles must populate and a later read-only
observation must inspect that exact endpoint.

The next bounded Issue #84 seam was then resumed on branch
`fix/issue84-projection-recovery-binding-20261014`, implementation commit
`623e7b4ff40b9bf729e64779fa68516d7d9a0016`. The sandbox journal's post-append
settlement and recovery can no longer pair a reviewed `LedgerProjectionObservation`
with a separately caller-constructed `ObservedLedgerState`; new typed methods
derive the row counts, epoch counts, digest and execution IDs directly from the
already validated projection observation. Existing journal binding and
StateStore revision checks remain fail-closed. This is shadow/sandbox-only: it
does not append or rewrite the canonical ledger, register with runtime, change
production state, place orders, change strategy or risk, or grant live/AI
authority.

Local compile and three direct focused regressions pass. The 21-test Change
Safety gate suite, repository/Railway validation, structural audit,
architecture ownership, typed configuration and architecture-debt checks pass
with zero new critical or warning findings. The local environment has no
pytest, so the complete focused pytest suite and all exact-head workflows,
including both exact Gunicorn smokes, remain required on the published PR.
No `/paper/run`, halt clear, runtime mutation or order action was attempted.

Next executable step: publish this exact branch/head, open the single Issue #84
repair PR, and require every mandatory exact-head workflow and both exact
Gunicorn smokes. Review the exact diff and merge only if all gates pass; then
require merge-head gates and settled exact-commit Splendid acceptance.

## 2026-10-13 Issue #84 — all-day entry diagnostics — ACCEPTED

The October 12 evidence review is complete. The reason-bearing Entry Pipeline
X-Ray persisted only 25 full cycles, approximately 125 minutes at the configured
five-minute cadence. Runtime shadow capture retains 30 cycles but its history
rows omit terminal rejection reasons. Scanner and blocked-entry audit surfaces
are latest-snapshot oriented. Therefore the existing durable evidence cannot
attribute the entire October 12 no-entry day; the 15:40 CDT late-day cutoff and
quality/extension reasons remain valid only for that observed late cycle.

Active branch `fix/issue84-all-day-entry-diagnostics-20261013` adds compact,
timestamped reason rows to the existing X-Ray telemetry owner. It retains at
most 120 rows (ten hours at five-minute cadence), excludes full symbol and
blocked previews, declares first/last observation and maximum observed gap,
and refuses whole-session attribution unless retained rows span 08:30 through
the last expected 14:55 invocation without a gap beyond 2.5 configured
intervals. The status contract says explicitly that the latest cycle alone
never proves a whole-session cause. The existing reliability overlay delegates
to the same helper inside its reviewed transactional `update_state` boundary;
no new writer, route, wrapper, report compiler, order path, trading threshold,
risk limit, live authority or AI authority is introduced.

Focused compile, exact-diff/whitespace review and six direct state/coverage
regressions pass locally. The mandatory audit's 104 unittest invariants pass;
the local environment does not contain pytest, so its pytest phase stopped
before running the three standing Issue #84 suites or the new focused suite.
The focused suite is now selected explicitly for decision-path changes, and its
canonical pytest execution remains an exact-head CI requirement. A fresh
read-only runtime attempt was rejected before network access because the only
repository URL is a Railway-hosted domain and this execution environment
prohibits treating Railway access as the authoritative Splendid reader. This
is a specific runtime-read access-path failure, not a claim that GitHub or all
Splendid evidence is unavailable, and it does not supersede the accepted
October 12 Splendid capture. Exact-head workflows, both Gunicorn smokes,
review, merge-head gates and settled post-deploy Splendid acceptance remain
pending. No `/paper/run` call, halt clear or runtime mutation was attempted.

Next executable step: publish this exact branch/head and open the single repair
PR; run every exact-head mandatory workflow and both smokes. If all pass,
review and merge, require merge-head gates and settled Splendid acceptance, then
resume Issue #84's composition-to-journal/recovery dependency.

## 2026-10-12 reporting retrieval repair and entry investigation

PR #305 is settled on main `75d4b95fc44fb70b8cca2e8c9027416506295ec1`;
Issue #84 comment 6126363791 records exact-head and merge-head acceptance.
Do not repeat its implementation or interpret pending architecture cutover as
a halt on current governed paper execution.

Fresh observational Splendid reads at 15:36–15:42 CDT succeeded through direct
HTTPS using Python urllib/curl. Compact daily audit: cash 13777.52047869751,
equity 13777.52, realized today 0, unrealized 0, no positions; risk not halted,
runner enabled without active error, complete accounting coverage and clean
110-row/22-current-epoch ledger parity. Journal timestamps establish six
executions on October 9 (SNOW entry/partial/full exit; QQQ/ANET/ZS full exits),
and none October 12. Missing report retrieval is not evidence of zero trades.

Updated the existing pre-close automation, without changing cadence: collect
runtime first; bounded direct HTTPS and one alternate transport; parse compact
and full audit schemas; filter journal timestamps in America/Chicago; retain
successful account fields even when GitHub or a separate P/L field fails.
Save confirmed by automation update. Future scheduled delivery is not yet
verified, and the prior task's precise transport error remains unknown.

The stored /paper/reports?full=1 payload is historical: last end-of-day report
September 12, no intraday history. Current-source run_report_guard.py defers
store_compiled_report during ordinary cycles to protect runner latency. Do not
turn heavy inline reports back on or call compiling routes to manufacture a
fresh report. Use live observational account/journal evidence for summaries.

At 15:40 CDT the blocked-entry and quality diagnostic surfaces showed the last
cycle's late-day cutoff plus extension/quality rejections. app.py explicitly
sets feedback self-defense during the final 30 minutes and drops that cutoff
after close; this explains the late-cycle reason versus post-close risk status.
It does not prove the cause of all earlier October 12 no-entry cycles. The
existing scanner audit overwrites the last cycle; shadow history retains counts
but not historical rejection reasons. No demonstrated execution defect or
justification for changing thresholds/hard-risk limits was established.

Next executable work: add bounded, timestamped, read-only-consumed per-cycle
rejection evidence through the existing telemetry owner, with a day/session
coverage declaration so a partial last-cycle snapshot cannot explain an entire
day. Check existing durable research captures before adding storage; retain
paper/risk/ledger authority boundaries. Then resume Issue #84's reviewed
composition-to-journal/recovery dependency. No production code or state was
changed in this reporting repair; this checkpoint is not deployment evidence.

## 2026-10-12 Issue #84 — exact ledger-to-projection composition — IN PROGRESS

Fresh read-only Splendid evidence on exact deployed main
`9d529ad23078bd35dc99d55c42f0737cf9f03859` is clean: 13/13 endpoints are
reachable; self-check and daily audit pass; sentinel is quiet/pass with zero
incidents; runner and market-data accounting pass; governed v5 is active/pass;
risk is not halted; and the account is flat at cash/equity approximately
`13777.52048 / 13777.52`. The canonical ledger remains chain-valid and
projection-parity-valid at 110 rows / 22 current-v5 rows with digest
`bf7bf548ddf0562e015e32d60f52b5a7839792b3bac756b111d52029c22b2d4a`
and zero accounting coverage/economic issues. Performance V1 remains running
at 1200 forward rows; V2, ablation and regime are not-run, so Issue #202 /
`hold_10d` remain frozen.

The active branch is `fix/issue84-single-owner-orchestration-20261012`. The
next bounded single-owner gap is the remaining caller-controlled seam between
the reviewed immutable-ledger adapter and the reviewed projection transaction:
a caller could derive an append observation, then separately construct the
transaction inputs. The repair adds one shadow-only adapter composition method
that derives the typed append observation and immediately feeds those exact
executions and that exact proof into the single-owner accounting / protected
valuation / risk / next-StateStore-revision transaction. A typed composition
receipt proves that the transaction retained the observed append proof. It
does not append or rewrite the ledger, commit state, register with the runtime,
place orders, activate a production writer, change risk limits, or grant live
or AI authority. Missing marks and all existing malformed, tampered,
duplicate, cross-epoch or boundary-drift evidence continue to fail closed.

Focused adapter, projection and atomic-journal regressions pass 35/35; compile
and whitespace checks pass. Impact-aware repository validation, mandatory
exact-head CI, review, merge-head gates and settled Splendid acceptance remain
pending. No paper cycle was forced, `/paper/run` was not called, no halt was
cleared and no immutable runtime evidence changed.

## 2026-10-10 Issue #84 — merge-head acceptance receipt vocabulary — IN PROGRESS

PR #303 exact head `93072b0b7c069406d82c713468b1ba737598d07e`
passed all four mandatory exact-head workflows and both exact Gunicorn smokes,
then squash-merged as `0b5ca049fb7a9ddfc9ad25e53a191256ab5fc769`.
All merge-head code gates and both smokes passed, exact Splendid deployment
settled, and the 13/13 read-only capture passed. The governed evidence builder
then failed closed only on
`latest_execution_receipt_matches_ledger`. Artifact `11672363322` has ZIP
SHA-256
`80506c6a75cee535f65b…79741 tokens truncated…oves that revision had no scheduler, so deployment success cannot explain
   invocation.

If unintended PAPER activity cannot be excluded, the safe operator-controlled
pause procedure is: first export current Alpaca positions, open orders, recent
immutable order IDs/timestamps and masked active-key/client usage; then export
Railway variable names, relevant logs and retained-volume/backup evidence.
Bind the active client to an exact service before acting. Do not treat
`AUTO_TRADING` as a proven pause for the Apr 21 background revision because
that source did not enforce it. Only after dependency and rollback verification
should an operator pause the exact verified submitter or rotate only the
implicated PAPER key, then verify zero new broker orders while preserving all
volumes and exports. No pause was performed or claimed.

Acceptance remains fail closed. Broker/internal reconciliation, current
positions/open orders, historical masked key ownership, Railway volume
backup/restore and measured cost evidence remain open. Clean compute must not
be stopped and duplicate auto-deploy must not be disabled until those gates
pass. There are 14 days to the 2026-12-01 hard review. The next executable step
is the scoped authenticated Railway/Alpaca capture above; absent that access,
the Apr 21 runtime tie is an irreducible evidence exception rather than a
basis for consolidation.


## 2026-11-18 Issues #324/#325 — Clean volume, credential and cost boundary captured

Emergency stabilization remains the only objective. This run reconciled the ten
new Railway screenshots uploaded on 2026-11-17 at approximately 20:38-20:45
CST with fresh read-only deployment identities. It closes the Clean
volume-attachment and project-cost observation gaps, and exposes a specific
auto-deploy risk. It does not prove current broker activity or complete the
backup/restore gate. No service, runner, halt, variable, credential, order,
volume, deployment, strategy, ML, research or automation state was changed.

At 08:56 CST on 2026-11-18, GitHub main, Clean and Splendid still matched exact
SHA `78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged, had both been running
since 2026-11-05, and both declared `places_orders=false`. Only each runtime's
read-only `/paper/deployment-info` endpoint was called.

The screenshots establish these dated Clean configuration facts without
revealing any secret value:

- Clean has 11 service variables. A PAPER Alpaca endpoint variable is visible,
  two APCA credential variables are present but masked, `AUTO_TRADING=true`,
  and `STATE_DIR=/data`.
- The Clean service is connected to repository
  `sterlingfancher-cmyk/Trading-bot`, branch `main`; automatic deploys on
  GitHub push are enabled and `Wait for CI` is disabled.
- Clean's public domain routes to port 8080. Static outbound IP is disabled.
- A persistent volume named `trading-bot-volume` is attached to the Clean
  `Trading-bot` service at mount path `/data`, matching `STATE_DIR`.
  The configured maximum is 5.00 GB and the volume region is US West
  (California, USA).
- The service was online, and the dated deployment log showed repeated
  `yfinance`/Pandas deprecation warnings on Nov 17. Those warnings prove a
  running market-data workload, not broker-order submission.
- The Railway usage view showed current project costs of $15.91 for
  `splendid-creativity` and $13.94 for `dazzling-dedication`, a combined
  observed baseline of $29.85. The expanded Splendid graph showed roughly 3 GB
  of volume usage. The screenshot did not expose Clean's actual stored-byte
  usage, billing-period boundaries or a cost forecast.

This materially changes the dependency map. Clean is a credential-bearing
PAPER environment with durable state and an automatic main-branch deployment
path, while the currently deployed code has no tracked broker submitter.
Therefore `AUTO_TRADING=true` is not evidence of present order activity, but
the combination of retained credentials, auto-deploy enabled and CI gating
disabled is a latent broker-reactivation risk if a future main revision
reintroduces a submit path. The masked variables do not identify the active
Alpaca key client, and an external consumer of the same PAPER key remains
unexcluded. Current single-writer acceptance still fails closed.

The acceptance checklist is now:

| gate | status on 2026-11-18 |
| --- | --- |
| authoritative broker versus simulation source/date | explicit: Alpaca PAPER, Clean legacy broker context and Splendid internal simulation remain separate |
| matched orders/fills/positions | unchanged: 1 exact Clean binding, 27 high-confidence Clean-lineage rows, 5 runtime-unassigned; current private broker positions/open orders unavailable |
| risk/accounting/ledger | both current deployments declare no order authority; historical Clean WARN/FAIL exceptions remain unresolved |
| deployed SHA parity | freshly accepted for observation: main, Clean and Splendid all `78d3613…` |
| rollback/durable evidence | Clean volume attachment, mount path, maximum and region are proven; backup/export contents and restore test remain missing |
| cost impact | dated baseline now measured at $29.85 combined ($15.91 Splendid, $13.94 Clean); prospective savings remain unverified and past accrued cost is not recoverable |
| auto-deploy/single writer | fail closed: Clean retains masked PAPER credentials, auto-deploys `main`, and does not wait for CI; active key/client ownership is unknown |

The safe consolidation sequence remains conditional: export and checksum the
Clean volume, prove a restore into a non-writing sandbox, capture current Alpaca
positions/open orders/recent immutable order IDs and masked key-client use,
resolve or retain every ledger exception, and verify no independent credential
consumer. Only then may the operator disable Clean's duplicate auto-deploy and
stop Clean compute while retaining the volume and a tested rollback path. The
screenshots identify where those controls are located; they do not authorize or
prove any change.

There are 13 days to the 2026-12-01 hard review. The next executable step is a
read-only backup/export and restore-proof capture for
`trading-bot-volume`, plus the authenticated Alpaca PAPER state/key-client
export. Until those exist, no stop, pause, credential rotation, auto-deploy
change, consolidation or single-writer acceptance is claimed.


## 2026-11-19 Issues #324/#325 — exact Clean restore boundary from fresh dual-runtime audits

Emergency stabilization remains the only objective. This run used only the
curated read-only `/paper/daily-audit` and `/paper/deployment-info` surfaces
to bind the two current state systems and define what a non-destructive Clean
volume backup/restore must reproduce. It did not call `/paper/status`,
`/paper/journal`, `/paper/run`, report compilation or any repair endpoint.
No service, runner, halt, variable, credential, order, volume, deployment,
strategy, ML, research or automation state was changed.

At 08:59 CST, GitHub main, Clean and Splendid still matched exact SHA
`78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged and both declared
`places_orders=false`.

The fresh compact audits prove the runtimes remain separate:

| field | Clean / dazzling-dedication | Splendid / splendid-creativity |
| --- | --- | --- |
| generated | 2026-11-19 08:58:57 CST | 2026-11-19 08:59:08 CST |
| internal account | cash/equity `-26064.308325 / -26064.31`; flat | cash `12179.642219`; equity `13168.35`; open internal JOBY position; unrealized `1.17` |
| epoch | `stable-paper-v1-20260810-clean01`; blocked legacy fallback | `stable-paper-v5-20260914-issue222-flat-successor01`; active successor |
| accounting | WARN; 193 coverage issues, 50 economic issues, 303 parsed rows | PASS; zero coverage/economic issues, 147 parsed rows |
| canonical ledger | chain valid; 55 rows; SHA-256 `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0` | chain valid; 235 rows; SHA-256 `13592260a505cb37de07f3edde096dc73d2f510272971bc254ad316260110c25` |
| state projection | FAIL; 37 current rows vs 55 ledger rows; 18 missing from state | PASS; 147 current rows; zero omissions; exact parity |
| risk | halted on retained 3% daily-loss latch; self-defense active | not halted; self-defense clear |
| runner | enabled; no active error; last successful cycle 08:57:11 CST | enabled; no active error; last successful cycle 08:57:32 CST |
| market data | PASS; no in-flight/unclassified requests | PASS; no in-flight/unclassified requests |
| overall | FAIL, fail-closed | PASS |

Both services are actively cycling their own internal paper systems. That fact
does not contradict `places_orders=false`: the current runners are not
tracked Alpaca broker submitters. Clean remains credential-bearing and its
active runner plus automatic main-branch deploy path preserve the latent
reactivation risk documented on Nov 18. Private Alpaca state and active
key-client identity remain unavailable.

A valid Clean backup must copy and checksum the **entire** mounted `/data`
tree as one evidence unit. A selective state-only copy is unsafe. Known critical
members include `state.json`, `trade_journal.json`,
`trade_journal_backup.json`, `canonical_execution_ledger.jsonl`,
state backups and recovery-status files, `runtime_controls.json`,
`state_snapshots/`, `forensic_archives/`, and successor/reconciliation
markers. Lock files may be transient, but they must not be used as a reason to
omit any immutable or recovery evidence.

Restore acceptance is deliberately non-repairing. In an isolated non-writing
sandbox with broker credentials absent, the restored Clean tree must reproduce:

1. canonical ledger hash
   `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0`
   and exactly 55 rows;
2. exactly 37 state-projected current rows and all 18 missing-from-state
   execution identifiers;
3. the blocked legacy epoch, 193 accounting coverage issues, 50 economic
   issues and the retained risk halt;
4. zero broker-order authority and no outbound broker credentials;
5. a byte-manifest/hash for every exported file, plus the volume identity,
   mount `/data`, configured 5.00 GB maximum and US West region.

A restore that silently achieves parity, clears the halt, changes the negative
internal balance or drops forensic files is a failed restore because it has
rewritten evidence. Splendid's independent hash/row/position boundary above is
the control proving the restored Clean sandbox did not attach or read the
Splendid volume.

One reporting defect is now explicit: the Clean compact audit's `full_audit`
field points to the Splendid public domain. Following that link would silently
switch account contexts. Clean evidence must be captured from the Clean domain
directly and labeled by deployment ID; the embedded cross-runtime link is not
accepted as provenance. No code repair is authorized until identity and
reconciliation gates are complete.

The acceptance checklist remains fail closed. Deployed SHA parity, separate
runtime identities, the Clean volume attachment and the exact restore
invariants are now documented. Still missing are the provider-side export,
file manifest/checksums, isolated restore proof, current Alpaca positions/open
orders/recent immutable order IDs, masked active key-client binding and verified
prospective cost reduction. There are 12 days to the 2026-12-01 hard review.
The next executable step is an operator/provider read-only export of the full
Clean volume and a credential-free sandbox restore that demonstrates the five
invariants above. No pause, stop, credential rotation, auto-deploy change,
consolidation or single-writer acceptance is claimed.


## 2026-11-20 Issues #324/#325 — broker-order join remains unobservable; exact internal boundaries refreshed

Objective: close the order-ownership gap as far as current read-only surfaces permit. Observation window: 2026-11-20 09:01–09:03 CST. No strategy/research work, state mutation, `/paper/run`, report compilation, deployment, service/volume setting, credential, runner or halt change was performed. Exact deployed commit on both runtimes remained `78d36138198eeec0895ecef998539467e4943edb`; Clean deployment `e3f17e68-caab-4694-977b-928d8fc878cd`, Splendid deployment `878d4a63-044a-46b2-bb8c-10ca8b2884ab`. Both deployment-info surfaces still declare `places_orders=false`.

### Read-only execution map

| Boundary | Clean | Splendid |
|---|---|---|
| Status authority | read-only; `places_orders=false` | read-only; `places_orders=false` |
| Runner | enabled; last success 2026-11-20 08:59:37 CST; no error; new entries blocked by retained halt | enabled; last success 2026-11-20 08:55:48 CST; no error |
| Internal positions at observation | 0 | 0 |
| Broker positions/open orders | **not exposed; unverified** | **not exposed; unverified** |
| Last internal execution | HOOD exit `e746b3e674654f9199402c8904df1f43`, legacy epoch, 2026-08-14 08:51:07 CDT | JOBY exit `fb3098a9badb41ab867df6ee3bc0da31`, path `JOBY|short|1795185944|3.938600`, successor epoch, 2026-11-20 09:01:34 CST |
| Current internal equity | -$26,064.31; halted | $13,187.91; clear |
| Journal broker join fields | none in 30-row full journal | none in 30-row full journal |

Splendid's exact new internal lifecycle was entry `3399679a532d4a93adf5d340833c50ad` at 08:45:44 CST and exit `fb3098a9badb41ab867df6ee3bc0da31` at 09:01:34 CST, producing internal realized P/L -$12.72; the runtime was internally flat afterward. This proves only a simulation lifecycle. Neither full journal contains `broker_order_id`, `order_id`, `client_order_id`, Alpaca ID or another immutable broker binding. Clean's journal remains legacy-only and its last row remains August 14. Therefore no current runtime endpoint can prove that either runtime placed, owns or did not place an Alpaca paper order. Internal flatness must not be reported as broker flatness.

### Fail-closed ownership and consolidation decision

Single-writer acceptance remains **blocked**. The required independent join is the Alpaca PAPER account's current positions, open orders and recent immutable order/activity IDs plus timestamps and a masked account fingerprint, compared to runtime execution IDs and Railway request/log provenance. The installed Alpaca connector exposes market data only, not account/order history. No account number, key or secret was read or printed.

If the operator elects to pause possible independent Clean generation before that join is available, use this reversible sequence: (1) export/checksum the entire Clean `/data` volume and record the current deployment/variable inventory with values masked; (2) retain the volume and service; (3) set only Clean `AUTO_TRADING=false` and redeploy under operator control; (4) verify Clean `/paper/status` reports `auto_runner.enabled=false`, no new journal/ledger rows, the retained halt, and unchanged state/ledger hashes; (5) keep the Alpaca PAPER credentials unchanged until dependency and ownership evidence is captured; (6) rollback only by restoring the recorded variable after single-writer acceptance. This is a recommendation, **not an action taken or a pause claimed**.

Acceptance checklist remains fail-closed: authoritative broker vs simulation source/date labeled; positions/open orders/order IDs matched or exceptions enumerated; exact SHA/deployment parity recorded; accounting/ledger/risk checks retained; full-volume export and credential-free restore proven; rollback and measured monthly cost captured. Only then may stopping Clean compute while retaining its volume and disabling duplicate auto-deploy be proposed.

Missing evidence / next executable step: obtain a read-only Alpaca PAPER order/activity export and masked account fingerprint, then join by immutable order/client-order ID and timestamp against both runtime journals and Railway logs. If no join field exists, classify each broker order as unmatched rather than inventing ownership. **11 days remain to Dec 1.** No consolidation, broker ownership, pause, cost saving or profitability acceptance is claimed.


## 2026-11-21 Issues #324/#325 — exact deployed code has no broker writer; historical/external ownership still unverified

Objective: close the code-side half of the broker-to-runtime execution map at the exact deployed SHA. Observation window: 2026-11-21 08:57–09:02 CST. Read-only repository inspection plus `/paper/status` and `/paper/deployment-info` only. No `/paper/run`, report compilation, state/history mutation, deploy, merge, credential, variable, runner, halt, service or volume change.

### Exact deployed identity and runtime boundary

Both environments remain on `78d36138198eeec0895ecef998539467e4943edb`: Clean deployment `e3f17e68-caab-4694-977b-928d8fc878cd`; Splendid deployment `878d4a63-044a-46b2-bb8c-10ca8b2884ab`. Both deployment/status surfaces declare `places_orders=false`. Both runners skipped on 2026-11-21 because the market is closed for the weekend.

Clean remains internally flat, equity -$26,064.31, risk halted, and its last internal execution remains legacy HOOD exit `e746b3e674654f9199402c8904df1f43` (2026-08-14 08:51:07 CDT). Splendid is not internally flat: it retains a PL short with 57.50043379042731 shares after a partial exit, entry 11.524999618530273 and last internal mark 10.524999618530273; internal unrealized P/L $57.50 and equity $13,241.50. Splendid's last internal execution is PANW exit `5925394ba8e54d31b62605d10f0dbc81`, path `PANW|short|1795190620|348.255000`, from 2026-11-20. These are simulation facts only; neither endpoint exposes Alpaca PAPER positions or open orders.

### Exact-SHA broker capability inspection

A fresh archive of deployed SHA `78d361...` was inspected without importing the application or reading secrets.

- `repository_validation.py`: PASS; 357/357 tracked Python files parsed, 0 compile errors, 0 static contract errors.
- AST scan excluding tests: **0 production broker SDK imports** across Alpaca, Tradier, Robinhood, IBKR, Coinbase, Kraken, Binance and CCXT tokens.
- AST scan: **0 production order-call sites** for `submit_order`, `place_order`, `send_order`, `create_order`, `execute_order`, market/limit submitters or `broker_submit_order`.
- Full exact-tree text search found no production Alpaca/Tradier/Robinhood client, broker endpoint, credential-read or client/broker order-ID implementation. The only Alpaca references outside tests/docs are independent market-price evidence strings.
- `requirements.txt` still declares `alpaca-trade-api`, but the exact production tree does not import it.
- 70 literal references to `LIVE_TRADING_ENABLED`/`BROKER_MODE`-class guards exist across 36 production files. Those guards reject live/broker contexts; they do not instantiate a broker client.
- Railway startup is exactly the tracked `railway.json`/Procfile Gunicorn command: `bootstrap_wsgi:app`, one worker, four threads. No alternate tracked startup script or broker worker exists.
- No other tracked broker integration was found. FinancialModelingPrep and market-data access are research/price dependencies, not execution brokers.

**Conclusion:** the current tracked application at the exact SHA deployed to both Railway services has no code path that can submit a broker order. Therefore current internal executions, including PL/PANW, are simulation lifecycle rows and cannot be the source of a new Alpaca order through this tracked build. This materially lowers present order-generation risk but does **not** prove historical Alpaca order ownership, revoke the credential-bearing Clean environment, exclude an external/untracked client using the same keys, or establish the broker account's current positions/open orders.

### Acceptance impact and next executable step

The code-side “no tracked broker writer” gate now passes for `78d361...`. Single-writer and consolidation acceptance remain blocked on the independent Alpaca PAPER export: masked account fingerprint, positions, open orders and immutable order/activity IDs with timestamps, joined against Railway logs and both runtime journals. Any broker order lacking an exact join remains an enumerated unmatched exception; never infer ownership from ticker, time proximity or internal P/L.

The reversible operator-controlled Clean pause sequence recorded on 2026-11-20 remains recommended after full `/data` export/checksum; it was not executed here. Stopping Clean compute or disabling duplicate auto-deploy remains prohibited until volume restore, dependency, rollback and broker-account gates pass. **10 days remain to Dec 1.** No broker ownership, pause, consolidation, cost reduction, broker flatness or profitability acceptance is claimed.


## 2026-11-23 — emergency stabilization: deployed paper/broker-mode boundary verified

### Objective and read-only method

Resolve the remaining runtime-mode ambiguity without changing either service. Exact deployed source at `78d36138198eeec0895ecef998539467e4943edb` defines `clean_epoch_validation_release._paper_only()` as true only when both `LIVE_TRADING_ENABLED` is not truthy and `BROKER_MODE` is not one of `live`, `real`, or `production`. The public read-only `/paper/clean-epoch-validation-release-status` endpoint exposes that derived value as `last_result.checks.paper_runtime` and separately declares `authority.paper_only` and `authority.places_orders`; it exposes no credential value. I read that endpoint and `/paper/deployment-info` on both runtimes at 2026-11-23 09:02-09:03 CST (15:02-15:03 UTC). No state-mutating endpoint, report compilation, broker action, runner change, credential change, deploy, merge, volume action, halt clear, or service stop occurred.

### Captured execution map evidence

| Runtime | Deployment | Exact SHA | Derived environment mode | Endpoint authority | Risk state |
| --- | --- | --- | --- | --- | --- |
| Clean (`trading-bot-clean.up.railway.app`) | `e3f17e68-caab-4694-977b-928d8fc878cd` | `78d36138198eeec0895ecef998539467e4943edb` | `paper_runtime=true` (therefore neither live flag nor live broker mode requested) | `paper_only=true`, `places_orders=false` | halted; `daily loss limit hit (3.0%)` |
| Splendid (`web-production-e1796.up.railway.app`) | `878d4a63-044a-46b2-bb8c-10ca8b2884ab` | `78d36138198eeec0895ecef998539467e4943edb` | `paper_runtime=true` (therefore neither live flag nor live broker mode requested) | `paper_only=true`, `places_orders=false` | not halted; empty halt reason |

Both processes report startup on 2026-11-05 within 13 seconds of one another and remain at exact SHA parity. This closes the specific current-runtime configuration gap: neither deployed process has requested live execution or a live/real/production broker mode, and both self-declare no order-placement authority. Combined with the 2026-11-21 exact-tree proof that the deployed tracked build has no production broker client or submission call site, current tracked Railway code cannot submit an Alpaca order.

### Remaining blockers, acceptance checklist, and next action

This does **not** prove historical Alpaca PAPER order ownership, exclude another untracked/external client using the same credentials, or provide the broker account fingerprint, positions, open orders, activities, or immutable broker order IDs. Internal Clean/Splendid positions and P/L remain non-comparable to Alpaca and are not broker evidence.

Acceptance remains blocked until an independent Alpaca PAPER export supplies a masked account fingerprint plus positions, open orders and order/activity IDs with timestamps; each broker item must be joined exactly to Railway logs and runtime journal/execution IDs, with every unmatched item retained as an exception. Only then can one writer be designated and Clean compute/auto-deploy consolidation be proposed after full `/data` export, checksum, dependency/restore proof, rollback rehearsal and measured cost baseline. The previously documented operator-controlled Clean pause remains recommended but was **not** executed. **8 days remain to the Dec 1 review.** No broker ownership, pause, consolidation, cost reduction, broker reconciliation, profitability or milestone acceptance is claimed.


## 2026-11-24 — emergency stabilization: Alpaca API-source orders and historical writer path isolated

### Objective and evidence scope

Resolve the highest-value remaining ownership question using only read-only evidence. No broker call, state-mutating endpoint, report compilation, deploy, merge, runner/halt/credential/volume/service change, or order action occurred.

Evidence reviewed:

- user-supplied Alpaca dashboard screenshots captured 2026-11-23, showing historical PAPER orders and API configuration;
- the now-complete Git history for the repository through the April order dates;
- the connected Alpaca capability inventory, which is market-data-only and cannot read private account identity, positions, orders, or activities.

### New broker-side facts

1. The Alpaca configuration screenshot shows the endpoint `https://paper-api.alpaca.markets/v2`. This independently confirms the pictured account activity is PAPER, not live.
2. The order-table screenshots show filled market orders with `Source: access_key`. Therefore those pictured orders were submitted through an Alpaca API key, not entered manually in the dashboard.
3. The screenshots include fills on April 13, April 21, and April 22, 2026. The latest visible fill is April 22 at 08:33:01 AM. The user reports no activity after April 22; the screenshots are consistent with that statement but are not a complete machine-readable export.
4. The screenshots do not expose an account fingerprint or immutable Alpaca order IDs. They therefore cannot alone bind an order to Clean, Splendid, a particular Railway deployment, or an external client that shared the key.

### Historical repository writer evidence

The prior current-tree conclusion remains correct only for the present deployed SHA: `78d36138198eeec0895ecef998539467e4943edb` has no broker client or submission call site. Full Git history proves that older revisions did contain real Alpaca PAPER order writers on the relevant dates:

- Commit `495d9e70f9161f9c58205f2f13d5a4978908398b` (2026-04-12 17:14 CDT), the latest repository commit before the April 13 pictured orders, instantiated Alpaca `TradingClient(..., paper=True)`, read `AUTO_TRADING`, called `submit_order` for buys and sells, and started an automatic loop every 300 seconds.
- Commit `8203d8a8817db38f634d6431b8bb8e574e1998d1` (2026-04-21 13:21 CDT) used `https://paper-api.alpaca.markets`, read Alpaca API credentials, and called `submit_order` on multiple lifecycle paths.
- Numerous April 21 revisions retained an active broker writer. The last writer-bearing revision before removal was `c24fd2b482257fb60dbede38fa77d833c6d4da31` at 20:59 CDT; it instantiated `REST` against the Alpaca PAPER endpoint, submitted liquidation and entry market orders, and ran continuously every 300 seconds. Main removed the submission calls at `82cee66fbf322e95234bfa1160bbfab8d1f12238` at 21:03 CDT.
- By the April 22 03:01 submission timestamps visible in Alpaca, repository main was already on a no-writer revision. By the April 22 08:30 fills, main was at `6e920466decaeae51643ca85879c32a1183bc74f`, also no-writer. This creates a specific deployment-lag/alternate-client discrepancy: an older writer-bearing Railway deployment may have remained active after main changed, or another client using the same key submitted the orders. Git commit time alone cannot distinguish those possibilities.

### Ownership conclusion and acceptance impact

**Supported:** the April Alpaca PAPER orders were API-key originated, and the Trading-bot repository had a capable automatic Alpaca PAPER writer on the same dates. The historical bot deployment is therefore a strong candidate source.

**Not yet proven:** exact Clean versus Splendid ownership, the deployed SHA at each submission time, exact broker-to-journal lifecycle bindings, current broker positions/open orders, and whether any external/untracked client also used the key. Do not promote “strong candidate” to verified ownership without an exact order-ID/log join.

The missing decisive evidence is now narrow and explicit: (a) immutable Alpaca order/activity IDs plus masked account fingerprint, current positions and open orders; and (b) Railway deployment history/logs for April 13, 21 and 22 showing the running deployment SHA and request/order evidence. Exact-join those fields to runtime journals/execution IDs; retain every unmatched item as an exception. If neither source can be recovered, record historical ownership as unresolved rather than fabricate a match.

The reversible operator-controlled Clean pause remains recommended after full `/data` export/checksum, but it was not executed. Stopping Clean compute or duplicate auto-deploy remains prohibited until restore/dependency/rollback and current broker-state gates pass. **7 days remain to the Dec 1 review.** No exact broker ownership, pause, consolidation, cost reduction, broker reconciliation, profitability, or milestone acceptance is claimed.


## 2026-11-25 — emergency stabilization: April 22 order-batch fingerprint rules out one writer instance

### Objective and read-only method

Fingerprint the broker-visible April 22 batch against the exact historical writer constraints, then verify present Clean/Splendid identity parity. Evidence was limited to the user-supplied Alpaca PAPER screenshots, immutable Git history, and public read-only `/paper/deployment-info`. No broker call, state-mutating endpoint, report compilation, deploy, merge, runner/halt/credential/volume/service change, or order action occurred.

### Exact broker-batch reconstruction

The horizontally scrolled Alpaca order-table screenshots are complementary views of the same rows. They expose **26 filled market orders submitted at exactly 2026-04-22 03:01:15 AM**, all with `Source: access_key`:

- **18 buys:** ARM 85; PANW 12, 100, 1, 1, 12; CRWD 1, 1, 4, 1, 4, 1, 1; MSFT 5, 1, 5, 1; SNOW 100.
- **8 sells:** NVDA 78; AVGO 1; AMD 154; META 25; INTC 327; NFLX 1, 1, 1.

Repeated same-symbol orders within one second are material: CRWD appears in seven separate buys, PANW in five buys, MSFT in four buys, and NFLX in three sells. The screenshots do not expose immutable order IDs, so these rows remain broker-visible observations rather than exact lifecycle joins.

### Historical writer comparison

The last writer-bearing main revision before the no-writer transition, `c24fd2b482257fb60dbede38fa77d833c6d4da31`, cannot by itself generate this batch:

- it allowed at most four entry orders per cycle (`MAX_TRADES_PER_CYCLE = 4`), while the batch contains 18 buys in one second;
- it capped each entry quantity at 50 shares, while the batch contains ARM 85 and PANW/SNOW 100-share buys;
- it ran one Python process from `Procfile: web: python app.py`, not a tracked multi-worker Gunicorn topology.

The April 12 writer `495d9e70f9161f9c58205f2f13d5a4978908398b` also selected at most three new symbols per loop. Therefore neither a single instance of that writer nor a single instance of the final April 21 writer explains the 26-order fingerprint. The supported hypotheses are now bounded to: concurrent writer instances/services using the same key; a different historical writer revision still deployed; an external/untracked API client; or a combination. The current existence of two Railway projects makes concurrent historical writers plausible, but no April deployment record currently proves that Clean and Splendid both existed or were both active then.

### Current runtime check

At 2026-11-25 09:02 CST (15:02 UTC), public deployment evidence remained unchanged:

| Runtime | Deployment ID | Exact SHA | Declared order authority |
| --- | --- | --- | --- |
| Clean | `e3f17e68-caab-4694-977b-928d8fc878cd` | `78d36138198eeec0895ecef998539467e4943edb` | `places_orders=false` |
| Splendid | `878d4a63-044a-46b2-bb8c-10ca8b2884ab` | `78d36138198eeec0895ecef998539467e4943edb` | `places_orders=false` |

Both processes still report the same Nov 5 startups. Present tracked Clean and Splendid remain simulation-only at the exact same SHA; this does not exclude an external client that retains the Alpaca key.

### Acceptance impact and next action

This fingerprint materially strengthens the historical duplicate-writer risk finding and rules out one specific single-instance explanation, but it does **not** establish exact Clean/Splendid ownership. The decisive next action remains recovery of April Railway deployment records/logs and Alpaca immutable order IDs/account fingerprint. Join the 26 rows by exact order ID and submission time to deployed SHA, service/deployment ID, and runtime journal/execution ID. If unavailable, retain all 26 as an enumerated unresolved API-origin batch; do not infer ownership from ticker/quantity/time alone.

Current positions/open orders also remain unverified because the connected Alpaca capability is market-data-only. The operator-controlled Clean pause remains recommended after full `/data` export/checksum, but was not executed. Stopping Clean compute or duplicate auto-deploy remains prohibited until restore/dependency/rollback and current broker-state gates pass. **6 days remain to the Dec 1 review.** No exact ownership, pause, consolidation, cost reduction, reconciliation, profitability, or milestone acceptance is claimed.


## 2026-11-26 — emergency stabilization: single-process self-duplication ruled out

### Objective and read-only method

Test the narrow remaining hypothesis that one historical Railway process could have multiplied its own Alpaca writer through Flask debug/reloader behavior. Evidence was limited to immutable Git objects for the three bounded historical writer revisions and current `origin/main`. No runtime or broker endpoint was called; no state, report, deploy, runner, halt, credential, volume, service, automation, or order action occurred.

### Exact startup-path findings

The three inspected writer revisions each used `Procfile: web: python app.py`, invoked `app.run(...)` without `debug=True` or an explicit reloader, and started exactly one background trading thread per OS process:

- `495d9e70f9161f9c58205f2f13d5a4978908398b`: one `auto_trader` thread; at most three held/new symbols by its own `MAX_POSITIONS = 3` boundary.
- `8203d8a8817db38f634d6431b8bb8e574e1998d1`: one `bot_loop` thread; one new buy per cycle, plus exits for qualifying existing positions.
- `c24fd2b482257fb60dbede38fa77d833c6d4da31`: one `scheduler` thread; at most four entries per cycle and 50 shares per entry.

Therefore a normal single process at any of these bounded revisions does not explain the April 22 fingerprint of 18 buys and 8 sells submitted in the same second, including seven CRWD buys, five PANW buys, four MSFT buys, three NFLX sells, and buy quantities above 50. The batch still requires one or more of: multiple OS processes/deployments sharing the key, a different historical revision/client, or an external/untracked API client. This rules out single-process self-duplication; it does not identify Clean or Splendid as the owner.

Current repository main is unchanged at `78d36138198eeec0895ecef998539467e4943edb`. The Nov 21/23 exact-tree and runtime-mode findings therefore remain applicable: the current tracked build has no broker submitter and both last-observed runtimes declared paper-only/no-order authority. No fresh runtime claim is made from today's repository-only check.

### Fail-closed acceptance checklist

| Gate | Status | Required evidence before consolidation |
| --- | --- | --- |
| Authoritative source labeling | PASS for known observations | Keep Alpaca PAPER broker state separate from Clean/Splendid simulation state with source and timestamp. |
| Exact order/fill ownership | BLOCKED | Alpaca immutable order/activity IDs and masked account fingerprint joined to April Railway deployment/service logs and runtime execution IDs; retain unmatched rows. |
| Current broker positions/open orders | BLOCKED | Read-only Alpaca PAPER positions/open-orders export with observation time. |
| Current tracked writer boundary | PASS at SHA `78d361...` | Reverify only if SHA/config changes; no tracked broker client or submit call exists. |
| Risk/accounting/ledger preservation | PARTIAL/BLOCKED | Preserve Clean halt, 55-row ledger/hash, 37 state rows, 18 omissions and all evidence; obtain full `/data` export/checksum and credential-free restore proof. |
| Deployed SHA/service parity | PASS at last observation; no change in main today | Any later deployment requires exact service/deployment/SHA recapture. |
| Rollback | BLOCKED | Record masked variable inventory and prove the full-volume restore before any pause or stop. |
| Cost impact | BLOCKED | Capture current Clean monthly compute/storage baseline and projected retained-volume cost before proposing compute shutdown. |

### Ownership boundary, blocker, and next executable action

No single execution writer can yet be accepted because the active Alpaca key-client identity and historical service/deployment join are unavailable. The operator-controlled Clean pause sequence already recorded remains the safest reversible containment recommendation after a full `/data` export/checksum: set only Clean `AUTO_TRADING=false`, retain service/volume/credentials, redeploy, and verify runner-disabled plus unchanged evidence hashes. It was **not executed** and no pause is claimed.

The next executable action is the minimum independent retrieval: export the Alpaca PAPER account's masked fingerprint, current positions, open orders, and immutable April 22 order/activity IDs, plus Railway deployment history/logs covering April 22 03:01 CDT. Exact-join them to service/deployment SHA and any journal/execution IDs; enumerate every unmatched item. Only after that join, full-volume restore proof, rollback evidence, and measured cost baseline may stopping Clean compute while retaining its volume and disabling duplicate auto-deploy be proposed. **5 days remain to the Dec 1 review.** No exact ownership, pause, consolidation, cost reduction, reconciliation, profitability, or milestone acceptance is claimed.


## 2026-11-27 — emergency stabilization: current two-runtime boundary refreshed; broker join still absent

### Objective and read-only method

Refresh the present Clean/Splendid execution boundary after the historical writer finding and test whether either public journal now exposes an exact broker-order join. Observation window: 2026-11-27 08:59–09:02 CST. Read-only calls were limited to `/paper/deployment-info`, `/paper/status`, `/paper/daily-audit`, `/paper/canonical-execution-ledger-status`, and `/paper/journal`. No `/paper/run`, report compilation, broker call, state mutation, deploy, merge, runner/halt/credential/volume/service/automation change, or order action occurred.

### Current execution map

| Boundary | Clean | Splendid |
| --- | --- | --- |
| Project / environment / service | `dazzling-dedication` / `Clean` / `Trading-bot` | `splendid-creativity` / `production` / `web` |
| Deployment ID | `e3f17e68-caab-4694-977b-928d8fc878cd` | `878d4a63-044a-46b2-bb8c-10ca8b2884ab` |
| Exact deployed SHA | `78d36138198eeec0895ecef998539467e4943edb` | same |
| Declared order authority | `places_orders=false`; status read-only | `places_orders=false`; status read-only |
| Runner | enabled; last success 08:58:31 CST; entries blocked by `risk_halted,self_defense_feedback_loop` | enabled; last success 08:57:10 CST; no runner error |
| Internal positions | 0 | 0 |
| Internal equity / cash | -$26,064.31 / -$26,064.3083 | $13,131.02 / $13,131.0232 |
| Risk | halted; daily loss limit; self-defense active | not halted; feedback loop clear |
| Accounting | WARN; 193 coverage issues, 50 economic issues | PASS; 0 coverage/economic issues |
| Canonical ledger | FAIL; 55 rows, 37 state rows, 18 missing from state; hash `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0` | PASS; 268 total rows, 180 current/state rows, 0 missing; hash `9abd568ca46a1a505c40653c9af30eeb99ee8781ecf91cebda3167e7b83af949` |
| Latest internal execution | HOOD exit `e746b3e674654f9199402c8904df1f43`, 2026-08-14 08:51:07 CDT, legacy epoch | MCHP exit `e9f1e1a53c904a83b200eb4839ef131a`, 2026-11-25 11:08:03 CST, successor epoch |
| Broker positions/open orders | not exposed; unverified | not exposed; unverified |

Both services are independently cycling simulation runners, but current main remains unchanged and the exact deployed tree still has no tracked broker submission path. Internal flatness is not broker flatness. Neither 30-row journal exposes `broker_order_id`, `order_id`, `client_order_id`, or any broker/client join field. Clean's journal remains legacy-only; Splendid's latest rows are internal successor executions. Consequently no public runtime surface can bind the April Alpaca API orders to either service or exclude an external client that retains the key.

The Clean compact audit still embeds Splendid's `full_audit` URL. It is not accepted as Clean provenance; Clean evidence above came directly from the Clean domain and deployment identity.

### Acceptance checklist and Dec 1 status

| Gate | Result on 2026-11-27 |
| --- | --- |
| Broker vs simulation sources/date labeled | PASS for captured observations |
| Exact orders/fills/positions matched | BLOCKED: private Alpaca IDs/fingerprint/positions/open orders and April Railway logs unavailable |
| Risk/accounting/ledger checks | PASS for capture; Clean remains fail-closed and unreconciled, Splendid passes its current epoch |
| Deployed SHA parity/no tracked writer | PASS at `78d361...`; recheck on any SHA/config change |
| Single writer | BLOCKED: active key-client identity and historical deployment join unavailable |
| Full Clean backup/restore and rollback | BLOCKED: provider export/checksum and credential-free restore proof unavailable |
| Cost impact | BLOCKED: no measured Clean monthly compute/storage baseline or retained-volume projection |

### Next executable action

Retrieve the minimum independent evidence package: Alpaca PAPER masked account fingerprint, current positions, open orders and immutable April 22 order/activity IDs; April 22 Railway deployment/service/SHA history and logs; full Clean `/data` export with file hashes; and current Clean compute/storage cost. Exact-join broker rows to service/deployment and runtime execution IDs, preserving every unmatched exception. The reversible operator-controlled Clean pause previously specified remains recommended only after the full export/checksum; it was **not executed**. Do not stop compute or disable duplicate auto-deploy until broker ownership, restore, dependency, rollback and cost gates pass. **4 days remain to Dec 1.** No ownership, pause, consolidation, reconciliation, cost reduction, profitability, or milestone acceptance is claimed.


## 2026-11-28 — emergency stabilization: tracked inter-service dependency sub-gate cleared

### Objective and read-only method

Determine whether the exact deployed repository requires Clean compute for Splendid runtime or mandatory GitHub validation, before any future consolidation proposal. Evidence was limited to current main at `78d36138198eeec0895ecef998539467e4943edb`, tracked production/workflow domain references, and public read-only `/paper/deployment-info` and `/paper/status` on both services at 2026-11-28 09:04–09:05 CST. No state/broker call, `/paper/run`, report compilation, deploy, merge, runner/halt/credential/volume/service/automation change, or order action occurred.

### Dependency map

The exact tracked tree contains **no production outbound HTTP call from Clean to Splendid or from Splendid to Clean**:

- `daily_operational_audit.py`, `daily_self_check_compactor.py`, `one_link_check.py`, `self_check.py`, and `final_daily_audit_compactor.py` use the domains only to construct operator-facing links/default URLs. They do not import or invoke an HTTP client.
- Hard-coded Clean `/paper/run` strings in `app.py` are inert curl examples, not executed calls. They remain hazardous operator guidance and are not evidence of a dependency or permission to invoke the endpoint.
- `runtime_research_snapshot.py` is a standalone CLI HTTP collector. Its only tracked invoker is `refactor-audit.yml`, which explicitly passes the Splendid base URL.
- `daily-operational-audit.yml` and `refactor-audit.yml` perform live validation against Splendid only. No tracked workflow calls the Clean domain.
- Both runtimes expose their own `RAILWAY_PUBLIC_DOMAIN`, so the Clean fallback URLs in self-check modules are not the active base for Splendid.

Therefore the **repository-internal app/workflow dependency sub-gate passes**: the tracked code does not require Clean compute to keep Splendid or exact-head live validation operating. This does not prove that untracked external automations, Railway service dependencies, health checks, manual tooling, or shared credentials do not depend on Clean.

### Current identity and safety boundary

| Runtime | Deployment / SHA | Weekend state |
| --- | --- | --- |
| Clean | `e3f17e68-caab-4694-977b-928d8fc878cd` / `78d361...` | running, internally flat, equity -$26,064.31, retained halt, runner enabled but skipped at 09:02:30 CST because weekend, `places_orders=false` |
| Splendid | `878d4a63-044a-46b2-bb8c-10ca8b2884ab` / `78d361...` | running, internally flat, equity $13,131.42, not halted, runner enabled but skipped at 09:05:19 CST because weekend, `places_orders=false` |

Main and both deployment identities remain unchanged. Internal flatness remains simulation-only and does not establish Alpaca broker flatness.

### Consolidation acceptance impact and next action

The dependency checklist now distinguishes a passed tracked-code sub-gate from unresolved external gates:

- **PASS:** no tracked Clean-to-Splendid/Splendid-to-Clean runtime call; mandatory workflows target Splendid.
- **BLOCKED:** external automation and Railway dependency inventory; Alpaca masked fingerprint, positions/open orders and immutable order IDs; April deployment/log ownership join; full Clean `/data` export/checksum and credential-free restore; rollback proof; current and projected Railway cost.

The next executable action remains an operator/provider evidence export, not a compute stop: capture Railway service dependency/health-check/automation inventory plus current Clean cost; export and checksum all of Clean `/data`; retrieve the private Alpaca read-only package; then exact-join orders and rehearse restore without credentials. Only after those gates pass may stopping Clean compute while retaining its volume and disabling duplicate auto-deploy be proposed. The documented operator-controlled `AUTO_TRADING=false` containment remains a recommendation after export/checksum and was **not executed**. **3 days remain to Dec 1.** No ownership, pause, consolidation, reconciliation, cost reduction, profitability, or milestone acceptance is claimed.


## 2026-11-30 — Dec 1 acceptance dry-run and conditional shutdown/export plan

### Objective and read-only evidence

Run the five-milestone acceptance review one day before the hard date and pre-stage a safe preservation/consolidation plan without changing either environment. Observation window: 2026-11-30 09:03–09:05 CST. Read-only calls were limited to `/paper/deployment-info`, `/paper/status`, `/paper/daily-audit`, and `/paper/journal`; current main and the latest handoff were inspected. No broker call, `/paper/run`, report compilation, state/history mutation, deploy, merge, pause, runner/halt/credential/volume/service/automation change, or order action occurred.

Both services remain on exact SHA `78d36138198eeec0895ecef998539467e4943edb` and their unchanged deployment IDs. Both declare `places_orders=false`; the exact tree still has no tracked broker submitter. Clean completed a runner cycle at 09:00:24 CST with entries blocked by its retained risk halt/self-defense. It remains internally flat at -$26,064.31, accounting WARN with 193 coverage/50 economic issues, and ledger FAIL with unchanged 55 rows, 37 projected state rows, 18 omissions and hash `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0`.

Splendid completed its last reported cycle without runner error, is internally flat at $13,131.42, and passes risk/accounting/ledger checks. Its ledger advanced from 268 to 270 rows after one matched internal BWXT lifecycle on 2026-11-27: entry `ee96f69d0ab347fbb2e0cfa6bf2f5509` at 09:42:37 CST and exit `947b0822a5dd4b4bba891200e76562fa` at 09:49:33 CST for internal P/L +$0.40. Current-epoch ledger/state parity is exact at 182 rows; current ledger hash is `c4ffc1a04d9eee61828ab2492397a08599174b0e8a3ea27c6892fde859973ab2`. The journal still exposes no broker/order/client ID field, so this lifecycle is simulation evidence only.

### Dec 1 milestone dry-run

| Required outcome | Status on Nov 30 | Evidence / blocker |
| --- | --- | --- |
| 1. Verified Alpaca PAPER order ownership and one safe writer | **FAIL/BLOCKED** | April orders are proven PAPER and `access_key` sourced; current tracked code has no writer; exact Clean/Splendid ownership, active key client and immutable order/log join remain unavailable. |
| 2. Broker/internal ledger reconciled or remaining exceptions documented | **PARTIAL** | Clean's 18 projection omissions, 193 accounting gaps and the unmatched 26-order April API batch are explicitly preserved; no broker-to-runtime reconciliation or current broker position/open-order proof exists. No P/L is fabricated. |
| 3. Verified guards/runtime stability and no live orders | **PARTIAL/PASS for tracked runtimes only** | Same exact paper-only/no-writer SHA, Clean halt works, Splendid checks pass and both runners are stable. An external/untracked client using the key remains unexcluded; private broker state is unavailable. |
| 4. Measured Railway monthly cost reduction without evidence loss | **FAIL/BLOCKED** | No provider-measured Clean baseline, retained-volume projection, or realized saving is recorded; no service was stopped. |
| 5. Independently verified net paper performance after costs with complete closed-trade coverage | **FAIL/BLOCKED** | Broker-verified complete coverage and fees/slippage are unavailable. Splendid's current 30-row internal journal sample is net -$33.27, profit factor 0.75 and 38.89% win rate; it cannot support positive expectancy or profitability. |

Unless the missing provider/broker package arrives before the review, the milestone set must be reported failed on Dec 1 rather than extended.

### Conditional shutdown/export plan — prepared, not executed

1. **Freeze evidence first:** record both deployment/service/project IDs, exact SHA, masked variable names, public status/audit/journal snapshots, April Alpaca screenshots/activity, and April Railway deployment/log history if recoverable.
2. **Export Clean completely:** copy the entire mounted `/data` tree, including state, journals/backups, canonical ledger, runtime controls, snapshots, forensic archives and recovery/successor markers. Produce per-file hashes and a manifest with volume ID, `/data` mount, region and capacity. Do not omit or rewrite failed evidence.
3. **Prove restore without authority:** attach a copy to an isolated credential-free, non-writing sandbox. Require ledger hash `7f587d15...`, 55 rows, 37 state rows, all 18 omissions, retained halt, 193/50 accounting exceptions, and zero broker authority. Any automatic repair or cleared halt fails restore acceptance.
4. **Capture broker and dependency state:** obtain a masked Alpaca PAPER fingerprint, current positions/open orders, immutable April order/activity IDs, and Railway dependency/health-check/automation inventory. Exact-join or enumerate every unmatched exception.
5. **Contain Clean reversibly:** only after steps 1–4, operator sets only Clean `AUTO_TRADING=false` and redeploys the same reviewed SHA while retaining service, volume and credentials. Verify runner disabled, no new rows, unchanged hashes/halt, and Splendid health. This is a recommended operator action, not executed here.
6. **Measure before shutdown:** capture Clean compute/storage monthly baseline and the projected cost with compute stopped but volume retained. No cost-saving claim until an actual billing delta is observed.
7. **Stop compute last:** only after broker ownership, restore, dependency, containment and cost gates pass, stop Clean compute and disable duplicate auto-deploy while retaining the volume and export. Preserve rollback metadata; never delete the project or volume.
8. **Rollback:** if an accepted dependency fails, restart the same Clean service at the recorded SHA with its retained volume. Do not re-enable `AUTO_TRADING` until broker ownership/single-writer acceptance is independently re-established.

**1 day remains to Dec 1.** No pause, shutdown, consolidation, cost reduction, ownership, broker reconciliation, positive expectancy, profitability, or milestone acceptance is claimed.


## 2026-12-01 — hard-review outcome: milestone set FAILED; preservation-first shutdown/export plan

### Outcome and evidence scope

The Dec 1 milestone set is **FAILED**. The date is not extended and no replacement target is invented. Read-only review at 2026-12-01 09:01–09:03 CST used current main plus `/paper/deployment-info`, `/paper/status`, `/paper/daily-audit`, and `/paper/journal` on both services. No broker call, `/paper/run`, report compilation, state/history mutation, deploy, merge, pause, shutdown, runner/halt/credential/volume/service/automation change, or order action occurred.

Both services remain on exact SHA `78d36138198eeec0895ecef998539467e4943edb`, retain their prior deployment IDs, and declare `places_orders=false`. The exact tracked tree still has no broker submission path.

- **Clean:** runner completed successfully at 09:01:12 CST but new entries remained blocked by `risk_halted,self_defense_feedback_loop`; internally flat at -$26,064.31. Accounting remains WARN with 193 coverage/50 economic issues. Ledger remains FAIL and unchanged: 55 rows, 37 state rows, 18 omissions, hash `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0`.
- **Splendid:** runner remained error-free and opened internal paper positions in AMD and NRG. Entry `43bbe1d7945749a59b95a90f3e388d30` (`AMD|long|1796136368|441.950000`) was recorded at 08:46:08 CST; entry `400b4041bbab4570a6e61c7bad003bd5` (`NRG|long|1796136938|97.180000`) at 08:55:38 CST. Daily audit showed internal equity $13,141.19, unrealized +$9.77, accounting PASS, and exact 184-row current-epoch ledger/state parity within 272 total rows; hash `fa8d8d0faf3fb6951d729d1e497a7f61a54de7e879cb40f1fa2e96148a1017dc`.

Neither journal exposes a broker/order/client ID field. The two Splendid positions and all P/L above are simulation facts, not Alpaca positions or broker P/L.

### Final milestone disposition

| Dec 1 requirement | Final disposition | Exact basis |
| --- | --- | --- |
| 1. Verified Alpaca order ownership and one safe execution writer | **FAILED** | April orders are PAPER and API-key sourced, but immutable Alpaca IDs, masked fingerprint, active key-client identity, and April Railway service/SHA/log join remain unavailable. Current tracked runtimes cannot submit, but an external/untracked client is not excluded. |
| 2. Broker/internal ledger reconciled or exceptions documented | **PARTIAL, not accepted as reconciliation** | The unmatched 26-order April batch, Clean's 18 state omissions and 193/50 accounting exceptions are durably enumerated without fabricated P/L. Broker positions/open orders and exact lifecycle joins remain unavailable. |
| 3. Risk guards/runtime stability/no live orders | **PARTIAL** | Clean's hard halt works; Splendid risk/accounting/ledger and both runners are stable; current tracked code is paper-only/no-writer. Private broker state and any external key client remain unverified. |
| 4. Measured Railway cost reduction without evidence loss | **FAILED** | No provider-measured Clean baseline/projection, full-volume restore proof, compute shutdown or realized billing reduction exists. |
| 5. Independently verified net paper performance after costs with complete coverage | **FAILED** | No broker-complete matched sample or fee/slippage coverage exists. Splendid's current 30-row internal sample is net -$61.66, profit factor 0.54 and 31.25% wins; open positions do not establish profitability. |

Overall result: **FAILED — 0/5 fully accepted; 2 partial safety/evidence outcomes; 3 failed outright.** Profitability is not demonstrated or claimed.

### Shutdown/export plan — required next path, not executed

1. **Preserve identities and read-only evidence:** record both project/environment/service/deployment IDs, exact SHA, public domains, masked variable names, dependency/health-check inventory, current status/audit/journal payloads, April Alpaca screenshots/activity, and any recoverable April Railway deployment/log records.
2. **Export all Clean durable evidence:** copy the entire mounted `/data` tree through an operator/provider-controlled backup path. Include state and backups, trade journals, canonical ledger, runtime controls, snapshots, forensic archives, recovery/successor markers, and a per-file SHA-256 manifest plus volume ID, mount, region and capacity. Do not delete or rewrite the source volume.
3. **Verify credential-free restore:** restore a copy into an isolated non-writing sandbox with no Alpaca credentials. It must reproduce the Clean ledger hash, 55 rows, 37 state rows, all 18 omissions, retained halt, and 193/50 accounting exceptions. Any automatic repair, cleared halt, or changed balance/hash fails acceptance.
4. **Close or freeze the broker exception:** obtain the Alpaca PAPER masked fingerprint, current positions/open orders and immutable April order/activity IDs via an operator-authorized read-only account/API/support export. Join them to Railway service/deployment/SHA/log evidence and runtime IDs; retain every unmatched row explicitly.
5. **Contain Clean reversibly:** only after steps 1–4, operator sets only Clean `AUTO_TRADING=false`, redeploys the same reviewed SHA, and verifies runner disabled, no new journal/ledger rows, unchanged hashes/halt, and healthy Splendid. Retain service, volume and credentials. This was not performed.
6. **Measure cost before consolidation:** capture Clean compute/storage monthly baseline and the projected retained-volume-only cost. A future saving requires an observed billing delta, not a promise.
7. **Stop compute last:** only after broker ownership, restore, dependency, containment and cost gates pass, stop Clean compute and disable its duplicate auto-deploy while retaining the project, volume, external export and rollback record. Never delete the volume or historical evidence.
8. **Rollback:** restart the same service/SHA against the retained original volume if an accepted dependency fails. Do not re-enable `AUTO_TRADING` until single-writer ownership is independently re-established.

### Immediate blocker and next executable action

The next action requires operator/provider access not available through public endpoints: full Clean `/data` backup plus masked Railway inventory/cost, and private Alpaca read-only order/account state. Until that package exists, do not stop Clean, disable auto-deploy, rotate credentials, clear the halt, change balances, or claim consolidation. Continue stabilization under the existing cadence; no new deadline is substituted for the failed Dec 1 review.
