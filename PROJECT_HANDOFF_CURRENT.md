# Project handoff — 2027-01-02 CST

## Issue #84 — reproduced and fixed Jan 1 boundary finding

- Existing [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344), `fix/issue84-reviewed-registration-plan-20261224`, fast-forwarded from `8e592ff735947293b0648a7a9392ef9eac87802b` to `5cb70db1d9cebab44fc62a515ccd06c5554afc5f` against unchanged main `cb15e5fd6a6443c746df82d3d93becb348f20129`. Two-file delta +16/-2 (`trading/writer_registration_rehearsal.py`, `test_issue84_writer_cutover_review.py`); cumulative PR +230/-9. Published tree `86a9d4c088d631bca9db03556aafb58bc53899b8` equals tested local commit `af41dd2b946b2ae97d91c666ff2bfa4e50dd88bb`.
- Reproduced with the real disposable registration-boundary fixture and actual review bind: string "false" for completion, None for runtime registration, integer zero for registration authorization, and empty string for production writes each passed at the prior head. All four new negative regressions failed as expected before the change. The constructor now accepts only literal True for complete evidence and literal False for all six authority flags. **63 focused tests passed** after the change (including valid control and fresh-process resume); diff check clean. This is inactive evidence validation only.
- New exact-head Actions triggered for the changed candidate: [Repository Safety and Performance Audit Validation](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/53314304026) — success; [Architecture Debt Regression Gate](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/53314304092) — success; [Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/53314304023) — in_progress; [Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/53314304067) — in_progress. Previous-head CI and prior technical comments are not approval of this head. No new hosted startup passage assumed without completed jobs. Next: check outstanding exact-head CI and independently review this exact diff. The Jan 1 finding was independent technical input, not approval; the precise owner/delegate inactive-code release decision and settled acceptance remain separate as documented below. No merge, deployment, activation or newly accepted runtime item.

## Issues #324/#325 — preservation

- No fresh runtime, broker or billing snapshot; carried forward Dec 29 dated Railway identity/status only. Exact PAPER account linkage/endpoint, who submitted, independent submitters, and broker orders/fills/positions/open orders joined to execution and journal IDs remain unverified. Retain the separate account contexts and prior conditional operator-only pause procedure (identified submitter, preserve pre-state and verify rollback); no pause, stop, credential or state change and no repeat private-evidence request.
- **Dec 1 milestone failed; 0 days remaining, 32 days overdue.** Deployed/accepted this run: none. Preserve checklist and shutdown/export/restore plan without executing it; do not infer single broker writer, verified no-live orders, savings or net performance. No strategy, ML, risk or reporting/engineering cadence change.

---

# Project handoff — 2027-01-01 CST

## Issue #84 — exact release decision, not a CI rerun

- [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344) remains open at `8e592ff735947293b0648a7a9392ef9eac87802b` against unchanged main `cb15e5fd6a6443c746df82d3d93becb348f20129`; two technical COMMENT reviews, zero approvals and zero review threads observed. No HEAD/base drift or new change request. Today's work reviewed release authority and staged the decision below; no code change, duplicate test, workflow trigger, merge, deployment, activation or new settled acceptance.
- **Satisfied pre-merge technical gate:** [VALIDATION_POLICY.md — Mandatory Exact-Head Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/blob/cb15e5fd6a6443c746df82d3d93becb348f20129/VALIDATION_POLICY.md#mandatory-exact-head-change-safety-audit) requires passing Change Safety at the exact PR head; the Dec 31 handoff already confirms [that run](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464524), the other exact-head workflows including hosted startup, and the skipped PR runtime snapshot. Reuse these results only while head/base are unchanged. Dec 31 reported main protected=false, empty ruleset listing, and inaccessible detailed protection; today's operational hold is not a claim that GitHub branch protection rejected the PR. No override inferred.
- **Outstanding for this candidate:** the Dec 31 release instruction requires independent review; no acceptance by a non-author was observed. Repository owner account `sterlingfancher-cmyk` has verified admin permission, but admin is not independent approval. The smallest next safe step is for the owner to designate an authorized reviewer who did not author the change to review the exact diff, confirm no app wiring/writer authority and record an independent acceptance or concrete findings on #344. This is ordinary review, not a time-sensitive owner alert. Preserve the green head; fix only demonstrated issues and revalidate only if head/base or relevant evidence changes.
- **Separate release decision and consequence:** after independent review, the repository owner or explicitly delegated release authority must confirm whether the specified **inactive, code-only** head can be merged under the standing release gates. Main has previously auto-deployed both services, so a merge can initiate deploys even when the module is inactive. No such exact-head release decision was found. Hold merge/deploy while the governing approvals and applicable reconciliation/release gates are unresolved. If later authorized, verify exact merge-head checks, intended deployment SHA, and settled read-only checks including Splendid `/paper/self-check`; no production writer registration or broker/Clean action is included.
- **Separate architecture stage:** [#84](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/84) and [#328 milestone 3](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/328) require reviewing the parity/rollback proof and then a separately authorized bounded Splendid paper transition with a single writer and settled lifecycle/restart/risk/accounting acceptance; this run has no activation authority. Do not treat private broker evidence as a prerequisite to continuing isolated code/review; it gates broker reconciliation and Clean retirement. An in-code typed review artifact, two technical comments, and green CI do not themselves supply a release or transition decision.

## Issues #324/#325 — preservation and accountability

- No new runtime, broker, or billing snapshot: Dec 29 deployment/SHA and internal status remain dated prior observations. Broker mode/account attribution, matched order/fill IDs and timestamps, open orders, positions and independent submitters remain unverified; no private evidence re-request. No service was stopped, paused, or reconfigured. The conditional operator pause procedure remains in the handoff for a positively identified submitter; no speculative halt or credentials change.
- **Dec 1 milestone failed; 0 days remaining, 31 calendar days overdue.** Done: exact release-gate review and owner permission check. Newly tested/deployed/accepted: none. Broker writer attribution/reconciliation, current risk and no-live proof, measured cost reduction, and complete net paper performance remain unaccepted. Preserve the existing checklist and export/restore/rollback plan below; do not estimate an architecture-completion date while independent review, release and settled acceptance are unresolved. No changes to either schedule.

---

# Project handoff — 2026-12-31 CST

## Issue #84 — exact-head verification and technical review

- Existing [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344) remains open at `8e592ff735947293b0648a7a9392ef9eac87802b` against main `cb15e5fd6a6443c746df82d3d93becb348f20129`, unchanged. Verified the exact cumulative +214/-7 diff across `trading/writer_cutover_review.py` and `test_issue84_writer_cutover_review.py`, matched both remote blobs against the local tree, and ran the diff whitespace check. Today's code delta: none. The last code change rejects unvalidated workflow observations before evidence assembly. Targeted import check confirms no application wiring to the candidate module; this is inactive evidence code, not an execution writer.
- Closed the outstanding Dec 30 verification: four exact PR workflows passed: [Architecture Debt Regression Gate](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464456); [Repository Safety and Performance Audit Validation](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464577); [Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464648); [Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464524). Exact base/head resolution and impact-aware/canonical regressions passed. Both hosted Gunicorn startup steps passed (jobs `163350759513` and `163350765382`); PR runtime snapshot `163351548581` skipped, not deployed acceptance. The 59 focused local passes are Dec 30 evidence; no duplicate test or CI run today.
- Recorded an [exact-head technical review comment](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344#pullrequestreview-6575520693), not an independent approval. No approval or review threads were present at inspection. No merge, deployment, writer activation or settled production acceptance. Next: hold the verified head and respond to concrete review findings or changed evidence; preserve existing authorization and release gates. Do not create a repeat CI run or additional code changes merely to produce activity.

## Issues #324/#325 — deadline and preservation

- Carry forward, not a new account or runtime read: Dec 29 Railway metadata listed Clean `55033ef0-46e4-4afb-8efd-a44a01791bc8` and Splendid `89373e74-863d-49e4-99fa-e8f79bb557cc` SUCCESS at `cb15e5fd6a6443c746df82d3d93becb348f20129`, rollback listed, and read-only status showed internal position counts 0 and 10. Broker mode and open-order fields were absent/null, not zero. The Oct 27 Alpaca PAPER dashboard, Splendid simulation, and Clean audit are separate accounts or ledger contexts; no comparable P/L follows from them.
- Still missing: redacted broker account/endpoint binding, matched order/fill/position/open-order evidence against journal/execution IDs and times, and verification of who can independently submit. No fresh broker/risk/accounting/billing read and no repeated request for private evidence. No sole broker writer, absence of live or independent paper orders, billing reduction, or complete net paper results established. Conditional operator-only pause of a positively identified submitter remains documented and unexecuted; no Clean stop, credential change or history edit.
- **Dec 1 milestone failed; 0 days remaining, 30 days overdue.** Done: exact review and CI verification. Deployed/accepted this run: none. Keep the dated acceptance checklist and preservation-first shutdown/export plan below: preserve volumes and immutable history; capture and hash dated evidence, reconcile or explicitly retain exceptions, verify credential-free restore and rollback, and obtain approval before containment or retirement. No deployment, schedule, strategy, risk, ML, or runtime changes.

---

# Project handoff — 2026-12-30 CST

## Issue #84 — require validated workflow observations

- Existing [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344) advanced from `9b3be2cd53b14a471c097adbb58a09b5ddf13f53` to `8e592ff735947293b0648a7a9392ef9eac87802b`, base/main `cb15e5fd6a6443c746df82d3d93becb348f20129` unchanged. Prior review was a technical comment, not approval; no review threads. Today's two-file delta +13/-1 (`trading/writer_cutover_review.py`, `test_issue84_writer_cutover_review.py`); cumulative PR +214/-7. Published tree `8ac0e41965e2b3f02ee27475ebbeacbfa3d8cff9` matches tested local `5238928bc69c797f3f4f8dc313dc15c58c66c26c`.
- A lookalike workflow object with a failure conclusion could bypass the observation constructor and count as a required check. The regression reproduced acceptance before the fix. The review artifact now rejects unvalidated row types before sorting or computing its digest. This does not authenticate GitHub artifacts, enable a writer, or change any application path. **59 focused tests passed** (review, rehearsal, change safety); diff check clean.
- New exact-head CI: [Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464648) — in_progress; [Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464524) — in_progress; [Repository Safety and Performance Audit Validation](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464577) — success; [Architecture Debt Regression Gate](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52775464456) — success. Refactor and Change Safety, including their startup checks, remained pending at this capture. Old head's green CI is not acceptance of this commit. No merge, deploy, writer activation or settled acceptance; next verify outstanding exact-head checks and applicable review/release gates without repeat runs.

## Issues #324/#325 — preservation

- Carried forward the dated Dec 29 Railway deployment and read-only status observations, not a fresh runtime, account, or risk audit. Clean and Splendid were then at `cb15e5fd6a6443c746df82d3d93becb348f20129` with rollback listed, and 0/10 internal positions respectively. Broker fields were absent/null, not zero; Alpaca paper dashboard and the simulations cannot be compared for P/L.
- Still missing: redacted broker account binding/endpoint, attributed paper submitter, matched dated broker orders/fills/positions/open orders against execution journal, and independent writer inventory. No repeated private evidence request, no source-history or credential change, and no pause or stop. Use the existing operator-only, target-verified pause procedure and preserve pre-state; no bypass or unverified Clean action.
- **Dec 1 milestone failed; 0 days remaining, 29 days overdue.** Deployed/accepted: none. Preserve the existing checklist and shutdown/export/restore/rollback plan below; no verified broker owner, cost reduction, or complete net paper performance. Do not change either reporting/engineering cadence, strategy, risks, ML, ledger, or runtime.

---

# Project handoff — 2026-12-29 CST

## Issue #84 — exact-head technical review and outstanding CI closed

- [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344) stays open at `9b3be2cd53b14a471c097adbb58a09b5ddf13f53` against unchanged main `cb15e5fd6a6443c746df82d3d93becb348f20129`. Reviewed exact two-file +201/-6 diff; both GitHub blobs match local, and diff check is clean. The change is default-off review/proof code plus tests; tracked Python import search found the review module only in the focused test, not wired to the application. No code change, duplicate test run, or repeat workflow trigger today.
- The two formerly pending workflows passed; the exact-head four-workflow set is green: [Architecture Debt Regression Gate](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52320723965); [Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52320724023); [Repository Safety and Performance Audit Validation](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52320723870); [Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52320724006). Confirmed exact base/head resolution, impact-aware regression with canonical invariants, and both hosted exact Gunicorn startup checks (jobs `161814530919` and `161814531343`). PR runtime snapshot `161815453719` was skipped; this is not settled deployment acceptance. The 58 local tests are Dec 28 evidence, not a new local run.
- Recorded [technical review comment](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344#pullrequestreview-6546750973) at the exact head, not approval. No independent approval or release authority was observed. No merge, deployment, activation, or new settled acceptance. Next: preserve the green branch, address concrete review findings or new evidence/head drift if any, and re-evaluate applicable approval/release gates before changing main. Do not rerun unchanged tests or make edits solely to advance the date.

## Issues #324/#325 — read-only map and preservation

- Dec 29 ~09:00 CST: Railway read-only metadata lists Clean `55033ef0-46e4-4afb-8efd-a44a01791bc8` and Splendid `89373e74-863d-49e4-99fa-e8f79bb557cc` as SUCCESS at `cb15e5fd6a6443c746df82d3d93becb348f20129`, with rollback listed. GET `/paper/status` returned OK and runner enabled on both, with 0 Clean and 10 Splendid **internal simulated positions** at capture. Open-order and broker-mode fields were absent/null in the selected responses. These counts do not describe Alpaca positions or order permissions. Prior accounting/risk findings remain dated and were not re-audited today.
- No new broker account/endpoint binding or order/fill IDs/timestamps and journal/execution match; no sole writer established and independent broker orders cannot be excluded. No private evidence re-request. Keep the dated account contexts separate; no P/L, net profitability, or cost reduction inferred. No forbidden endpoints used.
- Dec 1 milestone **failed; 0 days remaining, 28 days overdue.** No new deployed or accepted item. Preserve the existing acceptance checklist and conditional operator pause/export/restore/rollback runbook below; no pause or shutdown was performed. Targeted operator pause remains conditional on a verified submitter and preserved pre-state/control/rollback; it is not permission to stop Clean, cancel orders, or change credentials. No risk, history, strategy, ML, runner, or schedule changes.

---

# Project handoff — 2026-12-28 CST

## Issue #84 — review metadata fails closed on invalid gate types

- Existing [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344), branch `fix/issue84-reviewed-registration-plan-20261224`, moved from `19b589a6ed404fc3ac559e9ded793e5ad8971a50` to `9b3be2cd53b14a471c097adbb58a09b5ddf13f53`. Main/base `cb15e5fd6a6443c746df82d3d93becb348f20129` was unchanged on inspection. Prior head had no submitted reviews or review threads. Today’s diff: two existing files, +19/-4 (`trading/writer_cutover_review.py`, `test_issue84_writer_cutover_review.py`); cumulative PR +201/-6. Published Git tree `d3d930c24f43dd72f7978d8027c14fdc32888759` matched tested local commit `3a1a163468fa9cd3d7b64ca233aaa2e61f4dbe01`.
- Reproduced four invalid observations accepted by the previous code: a string "false" as successful review, False as unresolved-thread count, None as a disabled registration flag, and True as a workflow run ID. Review gates and disabled-authority fields now require literal booleans of the expected value; thread count and run ID require integers (not booleans). This validates evidence shape only; it neither authenticates upstream evidence nor grants registration, order or other runtime authority.
- Four targeted regressions failed before the fix as expected. **58 focused tests passed after it** (cutover review, registration rehearsal, change safety); diff check passed. Exact new-head CI: [Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52320724023) — in_progress; [Architecture Debt Regression Gate](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52320723965) — success; [Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52320724006) — in_progress; [Repository Safety and Performance Audit Validation](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/52320723870) — success. Hosted Gunicorn and the full new-head gate were not yet confirmed at checkpoint. No merge, deployment, runtime activation, or settled production acceptance. Next: confirm current head and applicable review/release gates; do not count the prior head's CI as new-head approval.

## Issues #324/#325 — preservation, unchanged external gate and deadline

- Reused the Dec 26 read-only Railway observations rather than claiming a new capture: Clean `55033ef0-46e4-4afb-8efd-a44a01791bc8` and Splendid `89373e74-863d-49e4-99fa-e8f79bb557cc` both listed SUCCESS at `cb15e5fd6a6443c746df82d3d93becb348f20129` with rollback. Their internal account/ledger snapshots and the Alpaca paper dashboard remain separate dated contexts. No fresh runtime, broker, or billing evidence this run.
- Exact redacted paper account binding/endpoint, broker submitter, matched order/fill/client IDs and timestamps vs execution journal, open orders/positions and independent submitters remain unverified. Private evidence not requested again. The Dec 24 operator-only pause protocol remains conditional on identifying a submitter and preserving pre-state/rollback; no pause or stop was performed. No stale balance-derived P/L, profitability, or Railway cost savings claim.
- **Dec 1 milestone failed; 0 days remaining, 27 calendar days overdue.** No new deployed/accepted items. The existing checklist and preservation-first shutdown/export/restore plan are retained below: preserve volumes and ledgers, export and hash complete dated evidence, verify credential-free restore and rollback, keep exceptions explicit, and obtain approval before any containment or compute retirement. No strategy, risk, ML, credentials, runner, ledger, or schedule changes.

---

# Project handoff — 2026-12-26 CST

## Issue #84 — fresh-process resume regression on existing PR #344

- Started from unchanged main `cb15e5fd6a6443c746df82d3d93becb348f20129` and active [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344), prior head `892d294e364fbda53b35c3c5c2d41fef093d6dab`; no submitted reviews or unresolved threads on that head.
- Published `19b589a6ed404fc3ac559e9ded793e5ad8971a50` to the existing branch `fix/issue84-reviewed-registration-plan-20261224`. Test-only delta: `test_issue84_writer_cutover_review.py`, +43/-0; cumulative PR +182/-2. Published tree `053a1a4794b5d4cb258267f36528fdee2d742d5f` matches tested local commit `2845cd50b08cfef4c1253d89b677ee838fe306fd`.
- Added a fresh Python process regression using temporary disposable proofs and a serialized plan. The process rebuilds the proof in a separate directory, resumes twice against the saved plan digest, checks the full default-off payload (including restart/rollback owner), and checks every disposable file byte remains unchanged across resume. The child does not receive broker/production credentials. This establishes cross-process determinism and read-only idempotency for plan verification only; it is not a production restart, rollback, or broker proof. No application code changed today.
- Local focused module: **18 passed**, diff check clean. New exact-head CI: [Architecture Debt Regression Gate](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51964863591) — success; [Repository Safety and Performance Audit Validation](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51964863649) — success; [Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51964863603) — success; [Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51964863612) — success. Both hosted Gunicorn startup steps passed (jobs `160666192627` and `160666192650`); the PR runtime snapshot job was skipped. Prior results apply only to the prior SHA. No merge, deployment, production writer registration, or new settled production acceptance. Next: exact diff and review-state confirmation on this head and applicable approval/release gates; no merge/deploy or activation on CI alone.

## Issues #324/#325 — preservation and deadline

- 2026-12-26 09:00 CST Railway metadata only: Clean `55033ef0-46e4-4afb-8efd-a44a01791bc8` and Splendid `89373e74-863d-49e4-99fa-e8f79bb557cc` remain SUCCESS on main `cb15e5fd6a6443c746df82d3d93becb348f20129`, rollback listed for each. Prior runtime/accounting observations remain dated; not re-polled or claimed as a new audit. No runtime change.
- Missing broker evidence still prevents assigning even one paper submitter: redacted account binding and endpoint mode; broker IDs, submit/fill times, open orders and positions; matching journal/execution IDs; independent writer inventory. No unchanged private evidence requested. Do not infer no independent orders, a single broker writer, comparable P/L, or savings. Conditional operator pause protocol in the Dec 24 checkpoint remains limited to identifying a submitter, capturing pre-state, using that verified control, and verifying no unauthorized new submissions; no pause or stop performed.
- **Dec 1 failed; 0 days remaining, 25 days overdue.** No new deployed or accepted item. The consolidation checklist and preservation-first export/restore/rollback plan below remain in force and unexecuted. Keep ledgers and volumes intact; no changes to risk, strategy, ML, credentials, runner, or reporting cadence.

---

# Project handoff — 2026-12-25 CST

## Issue #84 — existing PR #344 review finding fixed; production unchanged

- Current main and PR base: `cb15e5fd6a6443c746df82d3d93becb348f20129`. The other open PR #333 is unrelated. Reviewed prior #344 head `3a546c4902fd75606700a265ad2305941a99319a`; no submitted reviews or unresolved threads were present at that head. This is a technical review by the implementing agent, not independent or owner approval.
- Found two reproducible acceptance gaps in the evidence consumed by the inactive registration plan: a GitHub workflow run ID could be assigned to two separate required workflow/event slots, and both runtimes could claim the same Railway deployment UUID. Synthetic regressions reproduced both on the pre-fix code (2 failures). Fixed by requiring distinct run IDs and distinct normalized deployment IDs, with no change to the writer, runner, ledger, StateStore or rollback behavior.
- Fast-forwarded the existing [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344) branch `fix/issue84-reviewed-registration-plan-20261224` to `892d294e364fbda53b35c3c5c2d41fef093d6dab`. Today's delta against the previous PR head is two files, +17/-1; full PR +139/-2. Files: `trading/writer_cutover_review.py` and `test_issue84_writer_cutover_review.py`. Both remote blobs and the published Git tree match tested local commit `4c0aad961b2bb9feade74f854931188828f71566`. Focused review/rehearsal/canary/ledger/change-safety: **88 passed**; diff check clean.
- New exact-head PR CI: [Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51803850506) — success; [Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51803850629) — success; [Repository Safety and Performance Audit Validation](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51803850521) — success; [Architecture Debt Regression Gate](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51803850501) — success. Dec 24 CI applies only to the superseded head. Both hosted exact Gunicorn steps passed (jobs `160153015215` and `160153015385`); PR runtime-snapshot job `160153431282` was skipped. No merge, deployment, new settled acceptance, writer activation or runtime change. Next: inspect current exact head and review threads and require all mandatory exact-head gates; review approval and applicable release gates still control. Do not use branch CI to claim production or broker acceptance.

## Issues #324/#325 — read-only scope, deadline and preservation

- Dec 25 ~09:02 CST, Railway metadata only: Clean `55033ef0-46e4-4afb-8efd-a44a01791bc8` and Splendid `89373e74-863d-49e4-99fa-e8f79bb557cc` remain SUCCESS on the unchanged main SHA above, with rollback listed. No new deployment occurred. Dec 24 runtime observations (retained below; not sampled again) showed enabled internal runners for both and 0 Clean / 5 Splendid internal positions. Dec 23 settled checks and Clean exceptions are retained as dated evidence, not a fresh health claim.
- Exact privately attributable Alpaca PAPER order/fill/client IDs, submit timestamps, redacted account binding, broker positions/open orders and the runtime journal/execution match remain missing. Neither ownership nor absence of independent paper orders is proved; historical submit-capable code is not attribution. No additional broker integration was verified. No unchanged private evidence re-request, credentials read, or forbidden runtime endpoint calls.
- Acceptance stays gated on dated broker vs internal evidence, matched fills/positions and explicit exceptions, risk/accounting/ledger and exact deploy checks, retained-volume restore/rollback, and measured billing impact. Do not compare the account contexts or claim savings/net performance without complete evidence. The preserved Dec 24 pause runbook verifies the internal switch `AUTO_RUN_ENABLED` and pre-state/control/post-check sequence only for an identified internal submitter; it cannot pause independent broker clients or cancel pending broker orders. No pause, stop, or auto-deploy change occurred.
- Dec 1 milestone **failed: 0 days remaining, 24 days overdue.** No broker reconciliation, verified broker writer, Clean exception resolution, measured cost reduction or complete net paper performance accepted. Preservation-first shutdown/export plan remains recorded but unexecuted: retain both volumes and histories; export/hash the full Clean mount and dated source evidence; verify a credential-free restore, documented exceptions and rollback; only then seek approval for targeted containment or compute retirement. No risk, strategy, ML, history or reporting cadence changes.

---

# Project handoff — 2026-12-24 CST

## Issue #84: default-disabled registration plan published; no merge or deployment

- Exact current main: `cb15e5fd6a6443c746df82d3d93becb348f20129`. Resumed the Dec 23 handoff; the only other open PR was unrelated #333.
- [PR #344](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/344), branch `fix/issue84-reviewed-registration-plan-20261224`, exact head `3a546c4902fd75606700a265ad2305941a99319a`. Two files, +122/-1: `trading/writer_cutover_review.py` and `test_issue84_writer_cutover_review.py`; both remote blobs match the tested local commit `2bec4c9948f9b91aec903f87de4f601ace423859`.
- The inactive plan accepts only the exact typed review, boundary and disposable cutover bundle. It binds rollback receipt and restored ledger/StateStore hashes, preserves the canonical ledger append owner as the restart default and rollback target, leaves the candidate unregistered, and rejects substituted review/boundary/rehearsal evidence or a mismatched saved plan digest. The underlying existing disposable tests exercise interruption/restart, idempotent replay, competing transaction rejection and rollback; plan resume itself is only a digest check. No real activation, runtime registration, writer exclusivity or broker ownership is proved.
- Focused regressions: **86 passed**, including writer cutover review, registration rehearsal, entrypoint/canary, ledger evidence adapter and change-safety selection. `git diff --check` clean. The existing impact-aware selector includes the modified review regression file.
- At checkpoint publication the exact PR head runs were: [Repository Safety and Performance Audit Validation](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51610202110) — success; [Architecture Debt Regression Gate](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51610202368) — success; [Refactor, Ownership, Configuration, State, Decision, Runtime, Startup, and Research Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51610202111) — success; [Change Safety Audit](https://github.com/sterlingfancher-cmyk/Trading-bot/actions/runs/51610202286) — success. Hosted Gunicorn startup step succeeded in job `159520301087`; the PR runtime snapshot job was skipped, as distinct from deployed acceptance. PR is unmerged, not deployed or runtime-accepted. Next: resume #344 at this SHA, review exact diff and review threads, confirm all mandatory gates on the still-current head and resolve any findings. No merge/deploy while the governing approval/identity gates remain unmet; no production registration.

## Issues #324/#325: read-only deployment identity and preservation

Observation ~09:02 CST. Railway latest deployments and both `GET /paper/deployment-info` responses agreed on main `cb15e5fd6a6443c746df82d3d93becb348f20129`, not PR #344.

| Service identity | Deployment (Railway SUCCESS) | Scope of `GET /paper/status` |
|---|---|---|
| Clean — dazzling-dedication / Clean / Trading-bot | `55033ef0-46e4-4afb-8efd-a44a01791bc8` | Internal runner enabled; 0 internal positions |
| Splendid — splendid-creativity / production / web | `89373e74-863d-49e4-99fa-e8f79bb557cc` | Internal runner enabled; 5 internal positions |

Rollback remains listed by Railway for both. No broker mode, account fingerprint, broker position/open-order count, or order/fill/client ID linkage was exposed by these two routes. These counts are internal and do not show whether broker orders are possible or pending. Dec 23 settled evidence remains separate: Splendid internal audit PASS; Clean retained its halt and accounting/ledger exceptions (not retested or cleared by this run). Dec 23 financial snapshots and the user-verified Alpaca paper dashboard remain distinct dated contexts, not interchangeable P/L. The April source-level Alpaca PAPER submitter and later removal remain documented in the preserved Nov 2 checkpoint; source capability is not deployment/order attribution. No new evidence of another broker integration; independent clients cannot be excluded. No repeated request for unchanged private evidence.

Correction to the Dec 1 conditional pause runbook: at this deployed source, `app.py` and bootstrap/worker registration show that `AUTO_RUN_ENABLED` governs the internal automatic loop; the historical `AUTO_TRADING` label is not a verified switch for it. An operator should first identify the actual submitter and preserve pre-state (exact SHA, mounted volume, runner setting, pending orders and journal/ledger checkpoints). If Clean’s **internal** runner is specifically the confirmed target, after dependency/safety/rollback review, the operator can set only Clean’s `AUTO_RUN_ENABLED=false` and apply on the same approved SHA, verify `/paper/status` reports `auto_runner.enabled=false`, and verify no new auto cycles or unauthorized broker submissions across the next eligible window using the paper broker order history. This does not cancel existing broker orders, block external clients or prove a broker pause. For an external submitter, use its verified owner control only; no external submitter or control was verified today. Do not stop either service or alter credentials to compensate for missing attribution. No pause was performed.

Consolidation acceptance remains: dated authoritative Alpaca paper identity and orders/fills/positions reconciled to runtime journal/execution IDs (including exceptions); explicit verified broker writer/no live authority; exact-SHA internal accounting, ledger and risk acceptance; verified retained-volume backup/restore and rollback; authoritative compute/storage cost baseline and measured post-change cost. Only then seek authorization to remove duplicate auto-deploy/stop Clean compute while retaining its volume. Deployment parity is the only new re-verification here; no savings or performance claim.

**Dec 1 hard review: failed; 0 days remaining, 23 calendar days overdue.** Broker attribution/reconciliation, verified single broker writer/no unintended orders, Clean exceptions, measured cost reduction and complete net paper performance remain unaccepted. The preservation-first shutdown/export plan remains controlling and unexecuted: retain both volumes and histories, export the full Clean mount plus broker/runtime source records and deployment/config metadata, hash/index and verify a credential-free restore, reconcile or retain matching exceptions, confirm rollback and obtain approval before containment or compute retirement. No strategy/ML/risk change, credential change, runtime mutation, halt clear, forced cycle, EOD call, shutdown or reporting cadence change.

---

# Project handoff — 2026-12-23 CST

## Issue #84 isolated paper writer architecture: independent cutover review merged; runtime registration still disabled

Observation window: 2026-12-23 09:00–09:18 CST. Repository source: `sterlingfancher-cmyk/Trading-bot`. Exact accepted main: `cb15e5fd6a6443c746df82d3d93becb348f20129`.

### Concrete engineering completed

- PR #343, `fix/issue84-independent-cutover-review-20261223`, reviewed exact head `33f829ed753817c184b32248e7ab4645b36cb082`, base `3a655665671c20060de24e83e406a4901f3221cf`.
- Guarded squash merge produced exact main `cb15e5fd6a6443c746df82d3d93becb348f20129`.
- Exact diff: four files, +442/-1:
  - new `trading/writer_cutover_review.py`
  - new `test_issue84_writer_cutover_review.py`
  - `change_safety_audit.py`
  - `test_change_safety_audit.py`
- The inactive typed review artifact consumes the prior `WriterRegistrationBoundaryProof`; binds exact reviewed diff SHA-256, eight named PR/push workflow observations, zero unresolved threads, exact Clean/Splendid deployment IDs, deployed-SHA parity, and the prior boundary/main SHA. It rejects missing/failed/unknown checks, head drift, boundary/main drift, deployment drift, unresolved threads, and authority/digest forgery.
- It discharges only `independent_cutover_review`. The sole remaining blocker is `runtime_single_writer_registration`.
- Registration, runtime calls, production writes, StateStore authority, order authority, and activation remain false. No strategy, risk threshold, brokerage, credential, state/history, volume, reporting cadence, Clean runtime, or production writer setting changed.

### Exact validation and provenance

Local source commit before connector publication: `a4f7f39a1cd76cf2084f9a628450fdef5892d175`. Published branch head: `33f829ed753817c184b32248e7ab4645b36cb082`.

Local completed validation:

- focused cutover/registration/entrypoint/ledger suite: 62 passed;
- all Issue #84 tests: 187 passed plus 21 subtests;
- change-safety unit suite: 21 passed;
- exact impact-aware selection: 99 unittest plus 113 pytest passed; exact-head true; zero failures; zero new critical findings;
- repository validation, config validation, structural audit, ownership audit, typed-config audit, and architecture-debt audit passed with zero new critical/warning findings.

Two local attempts are explicitly not passes:

1. The first broad test collection lacked Flask in the lightweight environment; no test result was claimed.
2. The exact local Gunicorn declared-dependency smoke remained `loading` in `legacy_wsgi_import` after 93 seconds because sandbox control-server creation returned `EPERM`; it is incomplete, not a pass.
3. The first change-safety wrapper call supplied the literal string `HEAD` as expected SHA and correctly failed closed on head mismatch; the rerun used the resolved commit and passed.

Exact-head GitHub Actions all succeeded.

PR-head runs:

- Refactor / exact Gunicorn: `51364846869`
- Repository Safety: `51364846994`
- Architecture Debt: `51364846828`
- Change Safety: `51364846975`

Merge-head runs:

- Refactor / runtime snapshot: `51365318447`
- Repository Safety: `51365318872`
- Architecture Debt: `51365318888`
- Change Safety: `51365318508`

Hosted exact Gunicorn job `158695880297` passed. Settled runtime-snapshot job `158696836069` passed and uploaded artifact `17676292821` (zip digest `d64085206fd839763c1ecc8ab92ac30485bda7e19fac90bb2ec43d875a7d4272`). Governed evidence remained `active_pending_forward_observations`, sole blocker `post_start_forward_observations`; bundle digest `4be71b9dc5651a9c23fc963299b9a82910310439765ff3e97ad4f981a13e8c20`.

### Read-only Railway deployment and settled runtime evidence

Both same-repository services independently auto-deployed the merge SHA. Deploy parity does not prove broker-order ownership or a single broker writer.

| Environment | Deployment | Status | Exact commit | Observed |
|---|---|---:|---|---|
| Clean | `55033ef0-46e4-4afb-8efd-a44a01791bc8` | SUCCESS | `cb15e5fd6a6443c746df82d3d93becb348f20129` | 2026-12-23 09:11–09:12 CST |
| Splendid | `89373e74-863d-49e4-99fa-e8f79bb557cc` | SUCCESS | `cb15e5fd6a6443c746df82d3d93becb348f20129` | 2026-12-23 09:11–09:12 CST |

Splendid settled GET-only evidence at 09:17 CST:

- 13/13 read endpoints reachable; snapshot PASS; generated commit equals exact main.
- self-check, compact audit, accounting, canonical chain, market data, risk and runner passed.
- canonical rows 361; canonical ledger SHA-256 `ff6d3111c699e56e95319c0baaa5edc9c8559db005fd80975021622d18321cc0`; zero coverage/economic issues.
- internal simulation cash `11241.444914996517`, equity `13316.27`, positions RKT/AVGO/OKTA.
- These are internal simulation values, not broker P/L and not comparable to Clean or the Alpaca dashboard.

Clean settled GET-only evidence at 09:18 CST:

- 13/13 read endpoints reachable; deployed sentinel SHA equals exact main.
- daily audit FAIL; accounting WARN; risk FAIL/halted for preserved daily-loss condition; runner status PASS.
- legacy canonical rows 55; canonical ledger SHA-256 `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0`; 193 coverage issues and 50 economic issues.
- internal simulation cash/equity `-26064.308324919723` / `-26064.31`; positions empty.
- canonical chain remains valid; state-write and halt-clear probes remain unauthorized. No repair, reset, stop, pause, or halt clear was performed.

### Broker-to-runtime map: current auditable boundary and gaps

- Clean and Splendid are distinct persisted internal contexts and both can independently receive same-repository deploys.
- Exact deploy identity is proved for both. Exact Alpaca paper account fingerprint, broker endpoint binding, recent broker order IDs/timestamps, open-order count, broker position match, and broker-order-to-journal/execution ownership are not exposed by the permitted public GET-only runtime evidence.
- No other broker integration was proved by this run.
- Therefore broker ownership, absence of unintended paper-order generation, and the production single-writer boundary remain unverified. Do not claim either service placed or did not place the Alpaca orders.
- Private account evidence remains the unchanged gate for broker reconciliation and Clean retirement. It was not re-requested.
- Operator-controlled pause remains recommended if the operator cannot independently verify no unintended paper-order generation, but no pause is claimed or performed.

### Small consolidation acceptance checklist

- [x] Dated authoritative internal simulation source captured separately for Clean and Splendid.
- [ ] Dated authoritative Alpaca paper source with redacted account fingerprint, endpoint mode, positions, open orders, and recent orders/fills.
- [ ] Exact broker order/fill IDs matched to journal and execution IDs, including ownership by runtime and exceptions.
- [ ] Broker positions/open orders reconciled to the intended authoritative runtime; no fabricated P/L.
- [x] Exact deployed-SHA parity for both Railway services.
- [x] Splendid internal accounting/ledger/risk/runner checks settled at exact SHA.
- [ ] Clean accounting/ledger exceptions reconciled or formally retained as non-promotable exceptions.
- [x] Rollback capability retained; no project, service, credential, volume, or history removed.
- [ ] Monthly Railway cost baseline and projected savings measured from authoritative billing evidence.
- [ ] Explicit approved single-writer registration/cutover and rollback decision. Code proof exists; runtime registration remains prohibited and disabled.
- [ ] Only after all gates: propose disabling Clean duplicate auto-deploy and stopping compute while retaining its volume. No such action is authorized or performed.

### Deadline and next executable step

The December 1 review date was missed. As of December 23, the milestone is 22 days overdue with zero days remaining. Broker ownership, broker/internal reconciliation, a verified production single writer, measured cost reduction, and independently verified net paper performance remain incomplete; this is a plain milestone failure, not a profitability claim.

Next bounded engineering step under the December 1 directive: add an inactive, sandbox-only single-writer registration rehearsal/plan that consumes this exact independent-review artifact and proves default-disabled registration, explicit owner identity, restart/idempotency, rollback-to-current-owner, and fail-closed drift handling. It must not register a production writer, invoke order paths, mutate state/history, alter Clean, or activate anything. Private broker evidence remains a separate gate for reconciliation and Clean retirement.

---

# 2026-12-22 09:17 CST — Issue #84 registration-boundary proof merged; exact-head deployment and settled acceptance passed

## Controlling scope and outcome

- Emergency stabilization remains controlling. No strategy, ML, risk-threshold, brokerage, credential, state/history, volume, reporting-automation, Clean-stop, or production-writer activation change was made.
- December 1 Issue #84 engineering authority was used only for the smallest sandbox-only tested proof behind the accepted observational writer contract.
- The December 1 review date is missed: 0 days remain and this checkpoint is 21 days overdue. The milestone remains failed because broker order ownership, broker/internal reconciliation, Clean retirement/cost reduction, and independently verified net paper expectancy remain unresolved.
- Private broker/account evidence was not re-requested. It remains the unchanged gate for broker reconciliation and any Clean retirement.

## Engineering change

- PR #342 `Bind Issue #84 writer registration boundary proof` was opened from `fix/issue84-registration-boundary-proof-20261222`.
- Exact PR head: `0ad96094c02a80a0962442932d71aca071892f7e`.
- Exact base: `main` `9421cec879f75f15c1562d8d34559dc87c4d8458`.
- Exact reviewed diff: four files, +345/-2:
  - `trading/writer_registration_rehearsal.py`
  - `test_issue84_writer_registration_rehearsal.py`
  - `change_safety_audit.py`
  - `test_change_safety_audit.py`
- Added `WriterRegistrationBoundaryProof`, which consumes the typed combined disposable cutover/recovery proof and binds its exact bundle digest, exact deployed Git SHA, rollback receipt, recovered ledger file digest, recovered StateStore file digest, and observational production-backend binding.
- The proof fail-closes on drift of any bound value and remains explicitly incapable of registration, runtime calls, production writes, StateStore commits, orders, or activation.
- Remaining blockers are deliberately retained: `independent_cutover_review` and `runtime_single_writer_registration`.
- Change-safety routing now selects the focused registration-boundary regression for future changes to this authority seam.

## Validation and merge

- Focused writer-registration/entrypoint/ledger suite: 50 passed.
- All Issue #84 tests: 175 passed.
- Change-safety unit suite: 21 passed.
- Exact impact-aware regression: 99 unittest + 101 pytest passed.
- Repository and Railway configuration validation: passed.
- Structural, ownership, typed-configuration, and debt-growth gates: passed with zero new critical or warning findings.
- Local exact Gunicorn attempt was **not a pass**:
  - first attempt failed because the base shell lacked the declared `gunicorn` executable;
  - dependency-backed retry remained `loading` in `legacy_wsgi_import` for 93 seconds; sandbox control-server creation was denied with `EPERM` and the VIX provider timed out.
- PR-head exact workflows all passed:
  - Architecture Debt Regression Gate run 419 (`51090952026`)
  - Repository Safety and Performance Audit Validation run 642 (`51090952736`)
  - Change Safety Audit run 523 (`51090952178`)
  - Refactor/Ownership/Configuration/State/Runtime/Startup/Research Audit run 768 (`51090952116`)
- Exact diff was rechecked and PR #342 had no reviews or unresolved threads.
- Expected-head guarded squash merge succeeded to main `3a655665671c20060de24e83e406a4901f3221cf`.
- All four merge-head workflows passed:
  - Architecture Debt Regression Gate run 420 (`51091687592`)
  - Repository Safety and Performance Audit Validation run 643 (`51091687141`)
  - Change Safety Audit run 524 (`51091687303`)
  - Refactor/Ownership/Configuration/State/Runtime/Startup/Research Audit run 769 (`51091688425`)
- Hosted exact Gunicorn startup smoke passed in job `157763113851`. This is the exact-head startup result; the incomplete local attempts were not promoted to passes.

## Railway exact-head deployment evidence

- Clean deployment `fb83d1f7-4251-4f15-bb1a-8ca3eb1cf966`: terminal `SUCCESS`, main commit `3a655665671c20060de24e83e406a4901f3221cf`, created 2026-12-22 09:09:37 CST, updated 09:10:14 CST.
- Splendid deployment `64a55e94-e365-4cce-879e-af272f1f4024`: terminal `SUCCESS`, same exact main commit, created 09:09:37 CST, updated 09:10:41 CST.
- No Railway setting, variable, credential, service state, volume, deployment, or auto-deploy configuration was mutated by this run.

## Settled read-only runtime evidence

### Splendid authoritative internal paper runtime

- Observation completed 2026-12-22 09:15:30 CST in merge-head workflow run `51091688425`, job `157763974466`; runtime snapshot status `pass`.
- Exact generated commit SHA: `3a655665671c20060de24e83e406a4901f3221cf`.
- Bootstrap `ready`; root `ok`; paper status `ok`.
- Accounting integrity `ok`; canonical ledger digest `dfdfdc471794ab45e0544c3251ea25314eb26cd242fc482d96ca1ddc13fce4af`; 358 ledger rows; 0 coverage issues.
- Market data `pass`; risk `pass`; not halted; runner `pass`; last successful cycle 2026-12-22 09:04:44 CST.
- Internal simulated equity/cash: $13,323.74 / $11,378.417393478896; these are not Alpaca broker account values.
- Successor replay remains non-promotable: diagnosis `canonical_ledger_epoch_lineage_not_exactly_verified_v2`, 11 known invalid executions, although the latest canonical execution is not one of them.
- The governed forward bundle remains `active_pending_forward_observations`; this does not authorize strategy promotion or replace the broker reconciliation gate.

### Clean separate context

- GET-only observation completed 2026-12-22 09:16:50 CST with `runtime_research_snapshot.py`; status `warn`.
- Exact system-sentinel generated commit SHA: `3a655665671c20060de24e83e406a4901f3221cf`.
- Bootstrap `ready`; root `ok`; paper status `ok`; 12/13 endpoints reachable.
- Self-check endpoint remained the single classification failure; no equity/cash/position result was available from it.
- Canonical ledger digest `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0`; 55 rows; chain valid; epoch lineage remains legacy/successor-split.
- Accounting `warn`: 193 coverage issues and 50 economic issues.
- Risk `fail`, halted for daily loss limit; governed restart `blocked`; paper execution disabled; recovery gate `fail`; no halt clear or state write authorized.
- Runner status `pass` only establishes observation/cycle health, not order ownership or safe writer exclusivity.
- Clean and Splendid remain different account contexts. Their balances and P/L must not be compared or combined.

## Stabilization acceptance checklist

1. Authoritative broker vs simulation reporting labeled by source and date: **partial**. Internal simulations are labeled; private Alpaca paper identity/order evidence is still unavailable.
2. Broker orders/fills/positions matched to journal/execution IDs: **blocked** on unchanged private broker evidence.
3. Risk/accounting/ledger checks: **partial**. Splendid passes current checks; Clean remains halted with 193 coverage and 50 economic issues plus self-check classification failure.
4. Exact deployed SHA parity: **pass** for Clean and Splendid at `3a655665671c20060de24e83e406a4901f3221cf`.
5. Rollback: **code proof advanced**. Exact bundle/receipt/ledger/state drift rejection is tested; no production writer registration or rollback activation was attempted.
6. Cost impact and safe Clean retirement: **blocked**. No Clean compute stop or auto-deploy change is authorized until broker ownership/dependency reconciliation passes and rollback/evidence retention is approved.

## Next executable step

- Continue Issue #84 on a new focused branch with the next smallest **sandbox-only** review-boundary proof: consume `WriterRegistrationBoundaryProof` in an independent cutover-review artifact that verifies exact main/deployment parity and leaves `runtime_single_writer_registration` as the only explicit unproven blocker.
- Do not add a runtime registration API, call production registration, activate a writer, stop Clean, alter credentials, clear the halt, or mutate any persistent evidence.
- Broker reconciliation and Clean retirement remain gated on private account evidence; do not repeat the unchanged request.

---

# 2026-12-21 09:26 CST — Issue #84 coordinator recovery proof merged and settled; production activation remains prohibited

## Outcome

- PR #341 merged by guarded expected-head squash after all mandatory exact-head PR workflows passed. Exact reviewed head: `f95305d98d0cf061616e3491060305c903582772`; exact main/merge SHA: `9421cec879f75f15c1562d8d34559dc87c4d8458`.
- The sandbox-only immutable cutover proof now binds the independent current-adapter/candidate-transaction/rollback-canary evidence to the exact `SandboxLedgerStateCoordinator` transaction path. It injects a deterministic interruption after the first durable row of a two-row append, resumes the missing ledger row and StateStore commit, proves the next identical restart returns `already_committed` without changing either file, and rejects a stale competing transaction without byte changes.
- Exact execution IDs are bound across both proof halves; missing or duplicated IDs, receipt drift, state-envelope drift, rollback-canary drift, restart byte drift, and stale-writer mutation all fail closed. Runtime registration, production writes, order authority, activation, strategy, risk, ML, credentials, broker state, history, services, volumes, and schedules remain unchanged.
- The mandatory change-safety selector now includes the focused entrypoint/coordinator parity regression, eliminating the prior exact-head coverage gap.

## Validation and deployment evidence

- Local exact validated commit `d7772ed0b0d1d36b03ebf97bccaee53dcda867c7`; all four published remote file blobs matched local Git object hashes exactly.
- Local: focused recovery/ledger 35 passed; all Issue #84 tests 166 passed plus 21 subtests; exact-head impact-aware suite 104 unittest plus 92 pytest; repository/config/structural/ownership/typed-config/debt gates passed with 0 new criticals or warnings; exact diff check passed.
- Local Gunicorn attempt did not pass and was recorded: at 93.09 seconds it remained `loading` in `legacy_wsgi_import` and the sandbox logged control-server `Operation not permitted`. No local pass was claimed.
- PR-head workflows all passed: architecture debt `50831205552`, change safety `50831205447`, refactor/startup `50831205449`, repository safety `50831205466`; the exact PR-head Gunicorn smoke passed.
- Merge-head workflows all passed after one bounded failed-job retry once the runtime settled: repository `50831629677`, architecture debt `50831629682`, change safety `50831629793`, refactor/startup/settled runtime/governed evidence `50831629792`. The initial governed-evidence attempt failed during bootstrap/snapshot transition; a fresh exact-head snapshot reproduced a passing artifact before the bounded retry. No code or configuration changed for the retry.
- Clean deployment `22e5cde0-40c4-4968-8285-00f276bdbc13`: terminal SUCCESS at exact main SHA, rollback available. Settled read-only snapshot at 2026-12-21 09:22 CST reached 13/13 endpoints and exact sentinel SHA but remains deliberately degraded/halted: canonical ledger 55 rows, digest `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0`, 193 coverage issues, 50 economic issues, no positions, internal equity/cash `-26064.31`, canonical-state parity failure. Clean was not stopped, retired, repaired, or made authoritative.
- Splendid deployment `b6211365-1295-4218-8648-1181e5740802`: terminal SUCCESS at exact main SHA, rollback available. Settled read-only snapshot at 2026-12-21 09:22 CST: ready/delegating, self-check/daily audit/accounting/ledger/risk/runner/market data passed; canonical chain true, 347 rows, digest `bb7e729f45112bfce8148ad9adccad33027eab092988833eb5f1546f911d372e`, 0 coverage/economic issues, equity `13334.41`, cash `9734.115135314489`, positions RKT/VRT, risk not halted. System sentinel was transiently unavailable in one independent capture; the mandatory bounded rerun subsequently accepted an exact-SHA 13/13 snapshot.
- Governed artifact state is `active_pending_forward_observations`; sole blocker `post_start_forward_observations`; locally reproduced bundle digest `e01a0187c7960b25dbbac7a8e4e179e428ad3852f373921eb5c6afa54aa7bc14`. This is evidence, not production-writer activation.
- Both Clean and Splendid continue to auto-deploy `main`, so independent paper execution remains possible. Alpaca order ownership, broker reconciliation, an enforced broker single writer, and safe Clean retirement are not established by this architecture proof.

## Stabilization and deadline accountability

- December 1 review remains missed: 0 days remaining; 20 days overdue on 2026-12-21. The milestone is failed because Alpaca order ownership, broker/internal reconciliation, an enforced broker single-writer boundary, measured retirement savings, and independently verified complete net paper performance remain unresolved. No profitability claim is supported.
- Private broker evidence remains the unchanged external gate for Alpaca ownership/reconciliation and Clean retirement; it was not re-requested. No Clean stop, production writer activation, live authority, or AI execution authority occurred.

## Next executable step

Keep the accepted writer contract disabled in production. On the existing Issue #84 path, add the smallest sandbox-only composition proof that consumes this exact combined bundle at the writer-registration boundary and proves fail-closed refusal when the bundle, deployed SHA, rollback receipt, or current ledger/StateStore boundary drifts. Do not register the production writer or stop Clean. Broker ownership/reconciliation remains separately gated by unchanged private evidence.

---

# 2026-12-19 09:18 CST — Issue #84 independent entrypoint/canary parity merged; runtime activation remains blocked

## Outcome

- PR #340 merged by guarded squash after all mandatory exact-head PR workflows passed. Exact reviewed head: `9f9b7f67945c63f21a8a842a9b963e7084b52a33`; exact main/merge SHA: `9b90f0fed069c2f162191895fa35c63beff1d93a`.
- The new shadow-only disposable proof independently invokes the exact current `CanonicalLedgerEvidenceAdapter.prepare_projection` entrypoint and candidate `SingleOwnerProjectionTransaction.prepare` entrypoint over one frozen digest-bound input. It requires exact receipt parity, exact execution-ID coverage with no missing/duplicated fills, and binds the exact candidate next-envelope payload digest to the isolated rollback canary.
- A different valid SHA-256 canary is rejected fail-closed. The proof also binds restored-baseline parity, restart parity, and the typed rollback receipt's single-writer exclusivity. No runtime writer was registered and no production state, broker, order, credential, strategy, risk, history, service, volume, or schedule change was made.
- Explicit remaining proof gap: the existing coordinator regressions separately prove partial-append interruption recovery, restart idempotency, stale competing transaction rejection, and exact ledger/StateStore parity, but PR #340 does not yet combine those coordinator observations into this immutable entrypoint/canary artifact. Runtime single-writer registration remains blocked.

## Validation and deployment evidence

- Local: focused entrypoint/rehearsal 10 passed; all Issue #84 164 passed plus 21 subtests; impact-aware suite 100 unittest plus 86 pytest; repository/config/structural/ownership/typed-config/debt gates passed with 0 new criticals or warnings.
- PR-head workflows passed: `50503245797`, `50503245783`, `50503245760`, `50503245746`; both exact Gunicorn startup/bootstrap smokes passed.
- Merge-head workflows all passed: repository `50503442989`, architecture debt `50503442990`, change safety `50503442991`, and refactor/startup/settled runtime snapshot `50503442983`. Manual exact-head settled read-only acceptance below independently matched.
- Clean deployment `18da2d51-0e4b-4be3-992b-c5a954964503`: SUCCESS at exact merge SHA. Clean remains deliberately unretired and degraded/halted: canonical ledger 55 rows, digest `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0`, 193 coverage issues, 50 economic issues, no positions, internal equity `-26064.31`, and canonical-state parity failure. No pause or stop was performed.
- Splendid deployment `3a5b0e26-961e-483e-8c98-d005cb36f8df`: SUCCESS at exact merge SHA. Settled read-only snapshot at 2026-12-19 09:18 CST reached 13/13 endpoints; system sentinel/self-check/daily audit/accounting/ledger/risk/runner/market-data passed. Canonical ledger 345 rows, digest `65fcb1b5a870813fecaee6ac540c41cdcd07be26c69a7248b53c60294d198dcf`; cash `13334.405835314488`, equity `13334.41`, no positions; V2 disabled and no promotion.
- Both services again auto-deployed `main`, so independent deployment remains possible. This architecture proof does not establish Alpaca order ownership, a broker single writer, or safe Clean retirement.

## Stabilization/deadline accountability

- December 1 review remains missed: 0 days remaining; 18 days overdue on 2026-12-19. Stabilization milestone is still failed because broker order ownership, broker/internal reconciliation, a verified broker single-writer boundary, measured compute retirement savings, and independently verified complete net paper performance remain unresolved. No profitability claim is supported.
- Private broker evidence remains the unchanged external gate for Alpaca ownership/reconciliation and Clean retirement; it was not re-requested. No Clean stop, writer activation, live authority, or AI execution authority occurred.

## Next executable step

Extend the same disposable proof with one digest-bound coordinator artifact that exercises the already-tested partial-append interruption recovery, restart retry, and stale competing-transaction rejection while preserving exact ledger/StateStore bytes and execution-ID coverage. Keep runtime registration disabled; broker reconciliation and Clean retirement remain separately gated.

---

# Project Handoff — start here (December 18, 2026, Central)

Repository: sterlingfancher-cmyk/Trading-bot. Owner: primary engineering agent. Read live [Issue #84](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/84), preservation/reconciliation [Issue #324](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/324), deadline accountability [Issue #325](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/325), current main and open PRs before starting. This checkpoint preserves the emergency stabilization boundaries and December 1 owner directive. The December 1 review date is missed: 0 days remain and this checkpoint is 17 calendar days overdue. Do not move the deadline or claim profitability.

## Resume here — Issue #84 canonical backend identity binding merged; still no runtime writer

- Current main and settled deploy SHA: `10869a47524ede1be12007651564e530bad74238`.
- [PR #339](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/339) merged by guarded squash with exact reviewed head `09fa1ff5dfedfd4b835fb98f29f25588c8071336`.
- Exact scope: added immutable `ProductionLedgerBackendBinding` evidence for the existing `canonical_execution_ledger.append_execution` owner; binds owner source digest, backend version, canonical filename, and path-resolution contract without resolving credentials or reading/writing ledger rows.
- The default-disabled adapter accepts only the exact binding class; the cutover contract and inactive registration/rollback rehearsal carry its digest and reject structural substitutes, identity drift, contradictory blockers, and authority claims.
- The completed adapter/backend blockers are removed only for this exact bound candidate. Independent cutover review and runtime single-writer registration remain blockers.
- This is architecture-only. It does **not** invoke the legacy/current production append entry point, bind an enabled exact-intent write path, register a runtime writer, commit StateStore, place orders, alter strategy/risk, mutate ledgers/state/history, clear a halt, or stop Clean. Architecture is not finished.

### Validation and exact-head gates

- Focused backend/adapter/contract/rehearsal: 35 passed.
- All Issue #84 tests: 160 passed plus 21 subtests.
- Change-safety gate tests: 21 passed; exact local impact-aware/canonical regressions passed.
- Repository/config/structural/ownership/typed-config/debt checks passed with 0 new criticals or warnings; `git diff --check` and compile passed.
- PR-head Actions all passed: repository safety `50322176729`, architecture debt `50322176848`, refactor/ownership `50322176882`, change safety `50322176869`.
- PR-head exact Gunicorn startup and bootstrap smokes passed; final exact-head decision passed.
- Merge-head push Actions all passed at `10869a475...`: repository safety `50322518600`, architecture debt `50322518626`, refactor/ownership `50322518618`, change safety `50322518674`.
- Merge-head exact Gunicorn startup and bootstrap smokes passed; the runtime-research-snapshot job completed and published success.

### Exact Railway deploy parity and settled read-only acceptance

Both same-repo services independently auto-deployed the merge SHA. Duplicate main auto-deploy remains possible; no single broker-writer claim is established.

| Runtime | Deployment | Exact SHA | Settled evidence |
|---|---|---|---|
| Clean / Trading-bot | `f0b70c1c-4212-4dff-aacb-37bcf193acf0` | `10869a475...` | SUCCESS; rollback available; 13/13 read endpoints reachable; legacy epoch; risk halted; governed paper execution blocked; audit/self-check degraded |
| Splendid / web | `3d819ba7-38ba-4723-9b9f-ac8e56ba9085` | `10869a475...` | SUCCESS; rollback available; 13/13 read endpoints reachable; settled acceptance pass |

Settled Splendid read-only snapshot at approximately 09:11 CST:
- sentinel quiet/pass at exact merge SHA, incident count 0; self-check and daily audit pass;
- accounting OK with coverage/economic issues 0;
- canonical chain valid, 342 rows, digest `3d4aee865c3ba6bcc78e90661fa40a6a60d5a7dc8f7b7959727be27d73d27068`;
- epoch `stable-paper-v5-20260914-issue222-flat-successor01`;
- risk unhalted, runner pass/no active error, market data pass;
- internal simulation cash `10390.958479092249`, equity `13290.17`, positions PANW/RKLB/HIVE;
- latest canonical execution ID `08426c8869f64adaad644ea6bf22b0ad` matches the governed restart receipt and is an RKLB long partial exit recorded at epoch time `1797605175` (2026-12-18 08:46:15 CST);
- journal recovery candidate remains WARN with 47,848 journal rows and 274 deduplicated execution rows; canonical accounting/audit still pass. This is internal runtime evidence, not an Alpaca broker join.
- governed v5 internal paper simulation enabled; read endpoints declare `places_orders=false`; V2 disabled/not run and no promotion.
- the verified-v2 recovery endpoint remains a nonblocking superseded legacy diagnostic.

Settled Clean read-only snapshot:
- exact same commit; 13/13 endpoints reachable; sentinel WARN/incident count 4;
- self-check FAIL (`risk_halted`, `self_defense_active`, `canonical_state_parity`); daily audit FAIL;
- accounting WARN: 193 coverage and 50 economic issues;
- canonical chain valid, 55 rows, digest `7f587d15fae776c0bc9ed577783ed060e1dc93b427081335fac7c0c116be1bc0`, legacy canonical epoch;
- risk halted for daily loss limit 3.0%; runner pass/no active error; no positions;
- governed paper execution false/blocked; internal cash/equity about `-26064.31`;
- latest canonical execution ID `e746b3e674654f9199402c8904df1f43` is the old HOOD long exit timestamped 2026-08-14 08:51:07 CDT;
- no pause, stop, credential change, volume change, or auto-deploy change was performed or claimed.

Do not compare Clean internal simulation P/L, Splendid internal simulation P/L, and the user-observed Alpaca PAPER dashboard as one account. Current private broker order/account evidence remains unavailable here. Alpaca order ownership, brokerage endpoint/account fingerprint matching, broker positions/open orders, broker order IDs/timestamps, and proof that independent broker orders are impossible remain unresolved. No other broker integration was verified from current private evidence.

## Acceptance checklist before any Clean retirement proposal

- [ ] Dated authoritative Alpaca PAPER account/order/fill/position evidence is matched to runtime journal/execution IDs without revealing credentials or account numbers.
- [ ] Clean and Splendid brokerage endpoint modes and non-secret account fingerprints are independently verified.
- [ ] A single explicit broker execution writer/owner is proven; duplicate independent order generation is impossible or operator-paused with verified evidence.
- [ ] Canonical ledger, accounting, risk, positions, open orders, and historical exceptions reconcile or are documented without fabricated P/L.
- [x] Exact deployed SHA parity and rollback availability captured for this merge.
- [ ] Durable-volume recovery is proved for the final cutover.
- [ ] Monthly Railway cost baseline and measured post-change impact are documented.
- [ ] Only after all gates pass: propose stopping Clean compute while retaining its volume and disabling duplicate auto-deploy. Do not execute that proposal without the authorized change boundary.

## Next executable work

Continue Issue #84 behind the accepted disabled writer contract: independently invoke the actual current and replacement entry points on one frozen input digest in disposable state; bind the rollback canary payload hash to the exact candidate next envelope; add a negative substituted-valid-canary case; and prove interruption/restart plus competing-process rejection with exact ledger/StateStore parity and no missing or duplicated fills. Keep runtime registration and production activation disabled. Preserve #324/#325 evidence without repeating unchanged private-evidence requests. Broker reconciliation and Clean retirement remain blocked on private broker evidence and an approved single-writer cutover.

No strategy, ML, research promotion, risk threshold, credentials, live mode, schedule, persistent volume, immutable history, Clean compute, or runtime writer activation changed in this run. Existing once-daily pre-close reporting automation was not changed.

---

# Project Handoff — start here (December 17, 2026, Central)

Repository: sterlingfancher-cmyk/Trading-bot. Owner: primary engineering agent. Read live [Issue #84](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/84), preservation/reconciliation [Issue #324](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/324), deadline accountability [Issue #325](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/325), current main and open PRs before starting. This checkpoint preserves the emergency stabilization boundaries and the December 1 owner directive. The December 1 review date is missed: 0 days remain and this checkpoint is 16 calendar days overdue. Do not move the deadline or claim profitability.

## Resume here — Issue #84 disabled production adapter merged, still non-authoritative

- Current main and settled deploy SHA: `c698ff33ff55a066a8d14dc81b3a67be775d3248`.
- [PR #338](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/338) merged by guarded squash with exact expected head `8665a34c1abc96631715575d094800e8f02d189d`.
- Exact scope: added `ProductionLedgerIntentWriterAdapter`, default-disabled and restricted to exact `SandboxLedgerIntentWriter`; tightened the writer contract and registration rehearsal so a structural/subclass substitute or a delegate declaring production connection, runtime registration, production-write authority, or order authority cannot satisfy the adapter seam.
- This is architecture-only. It does **not** bind a production backend, register a runtime writer, place orders, activate a writer, clear a halt, modify strategy/risk, mutate ledgers/state/history, or stop Clean.
- Remaining Issue #84 blockers are explicit: independent review, real production backend binding behind the accepted contract, and an approved runtime single-writer registration/cutover with restart/idempotency and rollback proof. No production writer activation is authorized.

### Validation and exact-head gates

- Local focused adapter/contract/rehearsal: 27 passed.
- All Issue #84 tests: 152 passed plus 21 subtests.
- Exact local change-safety source: 95 unittest plus 80 pytest passed; exact-head match and policy decision passed.
- Repository/config/structural/ownership/typed-config/debt checks passed with 0 new criticals or warnings; `git diff --check` and compile passed.
- PR-head Actions all passed: repository safety `50084135401`, architecture debt `50084135453`, refactor/ownership `50084135493`, change safety `50084135516`.
- Merge-head push Actions all passed at `c698ff33...`: repository safety `50084694985`, architecture debt `50084694687`, refactor/ownership `50084694577`, change safety `50084694623`.
- Merge-head `refactor-audit` exact Gunicorn startup smoke passed; `runtime-research-snapshot` passed and published its snapshot status.
- Merge-head change-safety exact Gunicorn bootstrap smoke and final exact-head decision passed.

### Exact Railway deploy parity and settled read-only acceptance

Both same-repo services independently auto-deployed the merge SHA; duplicate main auto-deploy therefore remains possible and no single broker-writer claim is established.

| Runtime | Deployment | Exact SHA | Settled evidence |
|---|---|---|---|
| Clean / Trading-bot | `61302ce2-4815-4bce-a051-461824d859ad` | `c698ff33...` | SUCCESS; 1 replica; 5 GB persistent volume; legacy epoch; risk halted; governed paper execution blocked; audit/self-check degraded |
| Splendid / web | `78af193b-0ee5-4efd-a943-2eb319c7a6e1` | `c698ff33...` | SUCCESS; 1 replica; 5 GB persistent volume; 13/13 read endpoints reachable; settled acceptance pass |

Settled Splendid snapshot at approximately 09:15 CST:
- sentinel quiet/pass, incident count 0; self-check and daily audit pass;
- accounting OK with coverage/economic issues 0;
- canonical chain valid, 334 rows, digest `95ccfe901d669d1feec852f57bcbffe9b513130210e1f2fd460bed089146810f`;
- epoch `stable-paper-v5-20260914-issue222-flat-successor01`;
- risk unhalted, runner pass/no active error, no positions, internal simulation cash `13096.266981095212` and equity `13096.27`;
- governed v5 paper simulation enabled; this is not evidence of an Alpaca broker writer;
- V2 disabled/not run and no promotion. The recovery-gate endpoint remained explicitly classified nonblocking/superseded.

Settled Clean snapshot:
- exact same commit, all 13 read endpoints reachable, but overall WARN with 4 incidents;
- self-check FAIL: `risk_halted`, `self_defense_active`, `canonical_state_parity`; daily audit FAIL;
- accounting WARN: 193 coverage and 50 economic issues;
- canonical chain valid but only 55 rows, legacy epoch `legacy-pre-stable-core`;
- risk halted for daily loss limit 3.0%; runner reports no active error; no positions;
- governed paper execution false/blocked; reported internal cash/equity about `-26064.31`;
- no pause or stop was performed or claimed.

Do not compare Clean internal simulation P/L, Splendid internal simulation P/L, and the user-observed Alpaca PAPER dashboard as one account. Fresh private broker order/account evidence remains unavailable here, so Alpaca order ownership, account fingerprint matching, open-order/position parity, and proof that independent broker orders are impossible remain unresolved.

## Acceptance checklist before any Clean retirement proposal

- [ ] Dated authoritative Alpaca PAPER account/order/fill/position evidence is matched to runtime journal/execution IDs without revealing credentials or account numbers.
- [ ] Clean and Splendid brokerage endpoint modes and non-secret account fingerprints are independently verified.
- [ ] A single explicit broker execution writer/owner is proven; duplicate independent order generation is impossible or operator-paused with verified evidence.
- [ ] Canonical ledger, accounting, risk, positions, open orders, and historical exceptions reconcile or are documented without fabricated P/L.
- [x] Exact deploy SHA parity captured for this merge.
- [ ] Rollback and durable-volume recovery are proved for the final cutover.
- [ ] Monthly Railway cost baseline and measured post-change impact are documented.
- [ ] Only after all gates pass: propose stopping Clean compute while retaining its volume and disabling duplicate auto-deploy. Do not execute that proposal without the authorized change boundary.

## Next executable work

Continue the smallest Issue #84 change behind the accepted writer contract: bind a concrete non-ordering production ledger backend in isolation, add focused restart/idempotency and rollback regressions, and take it through exact-head review/CI. Keep runtime registration and production activation disabled. In parallel preserve #324/#325 evidence, but do not repeat unchanged private-evidence requests. Broker reconciliation and Clean retirement remain blocked on private broker evidence and an approved single-writer cutover.

No strategy, ML, research promotion, risk threshold, credentials, live mode, schedule, persistent volume, immutable history, Clean compute, or runtime writer activation changed in this run. Existing once-daily pre-close reporting automation was not changed.

---

# Project Handoff — start here (December 16, 2026, Central)

Repository: sterlingfancher-cmyk/Trading-bot. Owner: primary engineering agent. Read the live [roadmap #328](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/328), current main and open PRs before starting. This section supersedes dated instructions below. Do not reset the missed December 1 deadline or treat scheduled runs as completed engineering.

**Resume here:** [PR #337](https://github.com/sterlingfancher-cmyk/Trading-bot/pull/337) was squash-merged as exact main `2c3479ce247a8a8368d2b77dcfc89b6faae138e4`. It adds a typed, digest-bound, shadow-only registration/rollback rehearsal joining the accepted writer contract, captured identical-input projection fixture, typed StateStore rollback receipt and inactive ledger/state coordinator descriptor. It proves deterministic restart/idempotency, single-process writer exclusion, ledger-before-state ordering, exact next revision and restored-payload rollback without registering a runtime writer. Independent cutover review, a production adapter and runtime single-writer registration remain explicit blockers. No activation is authorized.

**Engineering path (#84):** The isolated sandbox writer, ledger/state coordinator, exact identical-input projection fixture and inactive registration/rollback rehearsal are now implemented and accepted. Next ship the smallest reviewed production-adapter implementation behind the same contract while leaving it unregistered and incapable of production writes by default; then obtain independent cutover review before any separate runtime single-writer decision. Reuse the accepted long/short, partial/final exit, interruption, competing-writer, exact-event, chain, projection and rollback proofs. No automatic production writer activation. Keep rules sole execution authority, AI shadow-only, paper-only and hard-risk limits intact. Never clear a halt for acceptance or casually call `/paper/run`.

**Separate operational track (#324/#325):** Splendid (splendid-creativity, `web-production-e1796.up.railway.app`) remains the authoritative INTERNAL simulator. Clean (dazzling-dedication, `trading-bot-clean.up.railway.app`) remains a separate legacy service with its retained 5 GB volume and unreconciled halted state. Alpaca PAPER remains a third accounting context. On December 16 Railway showed both services automatically deployed exact main `2c3479ce...` successfully; this confirms duplicate main auto-deploy is still active and does not establish broker ownership. Splendid's 09:22 CST exact-head snapshot passed 13/13 endpoints, self-check, audit, accounting, canonical chain, market data, runner and risk; it had one internal simulated ETN position, equity `$13,108.94`, 333 chain-valid rows and `places_orders=false`. Clean remained independently reachable with `places_orders=false`, self-check/audit failing, 193 coverage issues, 50 economic issues, equity `-$26,064.31`, and sentinel incident/warn. Neither current journal provides broker order IDs. Profitability and broker reconciliation are not demonstrated.

The [Dec 1 hard review](https://github.com/sterlingfancher-cmyk/Trading-bot/issues/325#issuecomment-7315311645) accepted 0/5 milestones fully. April API fills, operator confirmation of no manual trades, attribution of the April NVDA order to Clean, and Clean volume evidence were already supplied. Reuse the dated records below. Other April orders must not be attributed as exact matches without evidence. Current broker ownership/open orders/positions, full reconciliation, restorable Clean backup, provider dependencies and measured savings remain separate gates. Preserve evidence; no Clean stop, deletion, broker changes or credentials requested in chat. Verify rollback and obtain required operator cutover decision before stopping compute/auto-deploy; verify next normal release reaches Splendid only and measure actual savings. Unavailable provider evidence does NOT block isolated #84 engineering.

**December 16 acceptance:** Local validation passed 36 focused tests and the full 145-test Issue #84 suite (21 subtests), plus repository, Railway config, structural, ownership, architecture-debt, exact-head change-safety, compile and diff checks. PR-head runs `49829352740`, `49829352710`, `49829352731` and `49829352737` all passed, including exact Gunicorn bootstrap and startup smokes. Merge-head runs `49829889612`, `49829889623`, `49829889508` and `49829889615` all passed. Railway deployment `d292b475-7f10-4832-948f-5cac23201992` reached `SUCCESS` on Splendid with the exact merge SHA and retained 5 GB `/app/data` volume. Runtime artifact `17015622430` is bound to that merge SHA with independently matched ZIP SHA-256 `975e18537bbd9cb990431ab06f743986409bdc6b1859aa0f6f1f9f81c217b319`. Clean also auto-deployed the merge and retained its 5 GB `/data` volume; no stop, credential, state, history, risk, strategy, broker or writer-authority change was made.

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
`80506c6a75cee535f65b45be0c6212f19f989b95e2e8f1bd8bbd2153a26b2e8c`.

The exact capture proves the canonical ledger and receipt agree at row 110,
including execution id `37e06d4bb5654a1a8d19cf12a0379686`; chain,
state projection and accounting are clean, the account is flat, governed v5 is
active/pass and risk is not halted. The false negative is a bounded vocabulary
drift: the builder accepts only `entry` and the nonexistent generic `exit`,
while the reviewed coordinator emits `entry`, `partial_exit`, `full_exit`,
`market_surge_deployment` and `market_surge_queue`. The active repair is
`fix/issue84-post-start-tail-acceptance`: admit exactly those five installed
coordinator operations while retaining exact row-count, execution-id, intent,
chain, parity, accounting and governance checks. Unknown operations still fail
closed. No execution, halt clear, state/history rewrite, risk-limit change,
live enablement or AI authority is involved.

## 2026-10-10 Issue #84 — canonical ledger evidence adapter — IN PROGRESS

Fresh read-only Splendid evidence on exact deployed main
`8e24cf50b376c76cc97664eec682b10ce54e4b81` is clean: 13/13 endpoints are
reachable, self-check and daily audit pass, sentinel is quiet/pass with zero
incidents, governed v5 is active/pass, and risk is not halted. The account is
flat at cash/equity approximately `13777.52048 / 13777.52`. The canonical
ledger advanced through ordinary governed lifecycle activity to 110 rows / 22
current-v5 rows, digest
`bf7bf548ddf0562e015e32d60f52b5a7839792b3bac756b111d52029c22b2d4a`,
with a valid chain, exact state-projection parity, zero missing rows and clean
accounting. Performance V1 remains running; V2, ablation and regime are
not-run, so Issue #202 / `hold_10d` remain frozen.

The active branch is `fix/issue84-cutover-commit-activation`. The demonstrated
architecture gap is that the reviewed single-owner transaction still accepts a
caller-constructed `LedgerAppendProof`; it has no typed adapter that derives
that proof from the immutable production ledger format. The bounded repair
adds a read-only, explicit-path `trading.ledger` adapter. It verifies the full
hash chain and unique execution IDs, proves the prior prefix digest/terminal
hash/epoch boundary unchanged, binds that boundary to the current immutable
StateStore envelope, converts only same-epoch entry/exit/partial-exit rows into
typed execution snapshots, and emits the exact append proof consumed by the
existing shadow transaction. Missing, malformed, tampered, duplicate,
cross-epoch, empty or state-mismatched evidence fails closed. The adapter has
no append, state write, environment, runtime registration, order, live or AI
authority. Change Safety now selects its focused regression.

Local validation passes 54/54 focused ledger-adapter, single-owner transaction,
atomic journal and Change Safety tests plus the complete 99-test impact-aware
suite. Repository, Railway configuration, structural architecture, ownership,
typed-configuration and architecture-debt gates pass with zero new critical or
warning findings. The local exact Gunicorn smoke did not reach `ready` because
its startup provider probes were rate-limited for SPY and QQQ; this is
incomplete, not a pass, and the mandatory exact-head CI smokes remain required.
Exact-head CI, review, merge and settled Splendid acceptance remain pending. No
paper cycle was forced, `/paper/run` was not called, no halt was cleared and no
immutable runtime evidence or hard-risk limit changed.

## 2026-10-07 Issue #84 — governed full-exit wrapper abort — IN PROGRESS

A fresh 13/13 read-only Splendid capture on exact deployed main
`242c1221442ff7d8a457b3b6ad409895b511b379` found a new active runner error:
`TypeError: _wrap_exit.<locals>.wrapped() got an unexpected keyword argument
'_governed'`. The governed operation failed before canonical append, correctly
restored state and latched the fail-closed risk halt. The canonical ledger is
chain-valid at 99 rows with digest
`f06507675ad47f45d4a364358f095d690086f2d2a49c5ad23b49623401dca61f`;
accounting reports zero coverage and economic issues, and equity is
`13952.04`. No halt was manually cleared and `/paper/run` was not called.

PR #296 exact head `79e71ab387f29527a8b7da6a527b0cd8c5217b7a`
passed all four PR workflows and both exact Gunicorn smokes, then squash-merged
as `48d754220056ddf25d41e38e5813d5455985b672`. All four merge-head code
workflows and both Gunicorn smokes passed, and Splendid settled that exact
commit. Runtime workflow `37634184262`, job `112836535686`, captured all 13
read-only endpoints but failed closed in the governed evidence builder because
the fail-closed halt remained. Artifact `11487569435` has ZIP SHA-256
`2f829af02ecfc2418be5d9c6855f2737caa6be01522a6afee871aaaa2933168b`.

PR #297 exact head `d15cf015f1fb93c10076cea747645b995c43bc8a`
passed all four PR workflows and both exact Gunicorn smokes, then merged as
`5cc8aa26ed8f1679a53c316319003ca8e6c7e748`. All four merge-head code jobs
and both Gunicorn smokes passed; exact Splendid deployment and a 13/13 read-only
capture also passed. Runtime job `112846484055` nevertheless failed closed in
the governed evidence builder. Artifact `11490227329` has ZIP SHA-256
`a827ddee524ba4a1ca02cf90634f5e77101703a2db54f1c83f256f450749c66e`.

That artifact supersedes the earlier incident signature: at
`2026-10-07 09:27:59 CDT`, the next full-exit attempt reached the separately
installed pattern-recognition wrapper and aborted with
`TypeError: apply.<locals>.patched_exit_position() got an unexpected keyword
argument '_governed'`, intent
`ae64864e8f8abe8bfd34c28e2dbf6e062842d3303c3777a2191b629cd9423cbe`.
State restored true; the chain-valid/parity-valid ledger remained at 99 rows
and digest `f06507675ad47f45d4a364358f095d690086f2d2a49c5ad23b49623401dca61f`;
the correctness halt remained latched. PR #297 correctly refused to recover a
different incident. The durable checkpoint is Issue #84 comment `6040267944`.

PR #298 exact head `3d97cf391ae193c271eb1a1dbe317bf0f7af18a3`
passed all four workflows and both exact Gunicorn smokes, then merged as
`6b9b29421682517bbeda49881f7112afcfb5254f`. All merge-head code gates and
both smokes passed; exact Splendid deployment and the 13/13 read-only capture
also passed. Runtime job `113350447691` nevertheless failed closed in the
governed evidence builder. Artifact `11555831526` has ZIP SHA-256
`b10ce8a23a34c15027b6091cd258063673048d56b69714cdf34de78b0ed270ec`.

Before PR #298 deployed, the prior code emitted one later instance of the same
pattern-wrapper abort at `2026-10-08 08:56:48 CDT`, intent
`659dc62bfb73bf6331d1cf38b3252a31f339ca54a16e0f4656ddc8b6a409b132`.
The immutable boundary remained 99 rows with the same ledger digest, valid
chain/projection parity and `state_restored=true`; runner active error is now
false and sentinel is quiet/pass on exact `6b9b294...`. The halt stayed latched
because the exact matcher correctly rejected the superseding incident. Issue
#84 comment `6061648816` is the durable independent record.

PR #299 exact head `950697ae56d48ff9c885078e07757bfd5384b0d8`
passed all four workflows and both exact Gunicorn smokes, then merged as
`86125e6fb39a1f528dd5989e037def25d9fe9ea1`. All merge-head code gates and
both smokes passed; exact Splendid deployment and 13/13 capture passed. Runtime
job `113356528689` failed closed in the evidence builder. Artifact
`11556283342` has ZIP SHA-256
`1674c8b3219f7aa91e341662b300fa125f84de00f5d4612511914a34a1ed1f82`.

The exact abort signature remained intact, but two lawful governed
risk-reducing actions advanced the chain-valid/parity-valid ledger after the
99-row incident boundary: full exit COIN and partial exit ZS. Current ledger
rows are 101, current epoch/state rows are 13/13, digest is
`179169d3475a1577ead56acd0395ae07fb4ffa6f336ed262cb7dd4a43b73d825`,
accounting is clean, runner active error is false, and sentinel is quiet/pass on
exact `86125e6...`. The static 99-row recovery requirement was therefore stale;
repeatedly rebinding the latest digest would race legitimate risk-reducing
lifecycle progress. Issue #84 comment `6061952775` is the durable checkpoint.

The active branch is now `fix/issue84-forward-exit-recovery-proof`. It preserves
the exact incident row/digest boundary but accepts a bounded post-incident delta
only when every added parity-matched state row is an `exit` or `partial_exit`,
the ledger remains chain-valid with no missing rows, current-epoch/state counts
match the delta, accounting and positions reconcile, the latest governed
receipt is exact, and hard-risk limits remain unchanged. Any entry, malformed
row or unbounded delta fails closed. Positive forward-exit and post-incident
entry rejection regressions are included. Exact-head workflows, merge,
deployment and settled acceptance remain pending.

PR #300 exact head `22562d2a6321f817dc29320cc669727d66bdb329`
passed all four exact-head workflows and both exact Gunicorn smokes, then
squash-merged as `a0032863385a43f2e5eb03412bbb2d3180b55dee`.
All four merge-head code gates and both smokes passed; exact Splendid deployment
and the 13/13 read-only capture also passed. Runtime job `113365955780` failed
closed only in the governed evidence builder. Artifact `11557756865` has ZIP
SHA-256
`176f4321f6dbf00cd23b4ff05bf0054297c2d105f88a9272a02f7bea3e4a6602`.

The captured runtime is otherwise unchanged and internally clean at 101 rows,
13/13 current epoch/state rows and digest
`179169d3475a1577ead56acd0395ae07fb4ffa6f336ed262cb7dd4a43b73d825`.
The v4 successor did not run because the prior v3 failed recovery diagnostic is
itself the current halt detail, while the matcher still required the older v2
diagnostic shape. The exact v3 diagnostic is independently captured: version
`governed-v5-runtime-full-exit-abort-recovery-2026-10-08-v3`, with only
`canonical_digest_exact`, `canonical_rows_exact`, and
`last_execution_receipt_exact` false and every other check true. The active
repair branch is `fix/issue84-v3-failure-successor`; it changes only this
predecessor-signature gate, requires the complete exact check-key set and
failure tuple, and rejects near matches.

PR #301 exact head `df3e7ddbb2cbe70d565da69b9741daea20ec39e8`
passed repository validation and the full refactor/ownership/configuration
workflow, including the exact Gunicorn smoke. Its focused regressions and the
Change Safety Gunicorn smoke also passed, but Architecture Debt run
`37794178160` failed because the new predecessor-drift test used a direct
dictionary mutation that increased `dynamic_mutation_targets` by one. Change
Safety run `37794179992` therefore failed only its final aggregate decision.
Artifact `11558196311` records the exact architecture violation; artifact
`11557632639` records every other Change Safety component as successful. The
same PR branch now parameterizes the fixture to exercise predecessor-version
drift without adding a new mutation target. No production runtime or authority
changed. Require a fresh completely green exact-head rerun before merge.

The repaired PR #301 exact head
`41f06f7df04c07a0d37e329b78e3d5cec9cd20ac` passed all four exact-head
workflows and both Gunicorn smokes, then squash-merged as
`602adc4a616d89fd49aeecb01012612aa110ad19`. All merge-head code gates and
both smokes passed; exact Splendid deployment and 13/13 read-only capture
passed. Runtime job `113858483334` failed closed only in the governed evidence
builder. Artifact `11622900618` has ZIP SHA-256
`cfd407c5b094497d9e3df234353ad758fe4e0efa060814ba2d70a36522f3d70e`.

The exact capture proves the risk-day transition had already released the
transient halt without deleting the immutable discrepancy or exact v3 failed
recovery diagnostic. Governed status is active/pass, risk halt false, chain and
projection parity valid, accounting clean, and the canonical ledger is 104
rows with 16/16 current epoch/state rows and digest
`6e7142bd1dfb4accb1ecda49c4ab0489f02f88142ad9badcaa23acce59d49d94`.
All five rows after the 99-row incident are current-epoch canonical
risk-reducing actions: one partial exit and four full exits. The latest exact
receipt is a full exit at row 104. The v4 recovery did not write its receipt
because its matcher required the halt to remain active. The active repair is
`fix/issue84-already-released-recovery-receipt`: admit only the exact
already-released active state with no existing receipt, then rerun the same
chain/parity/accounting/current-receipt/tail proof and record the non-destructive
recovery receipt. No execution or halt clear is performed by this successor.

## 2026-10-06 Issue #84 — post-start forward-execution acceptance repaired and accepted

PR #294 exact head `9187428ca75654eea9355f7fb320273fdd5bcc73`
passed all four PR workflows after the three jobs cancelled before acquiring a
runner were retried; both exact-head Gunicorn smokes passed. It squash-merged
as `3c152d53821f257e92422e98170a6af92571664e`. All four merge-head code
workflows and both exact Gunicorn smokes passed, and Splendid settled that exact
commit. Runtime workflow `37476564248`, job `112314047819`, then captured a
complete 13/13 exact-head read-only snapshot but failed closed at `Build
governed pre-start or post-start evidence` with
`governed restart post-start evidence blocked: accounting_clean_and_flat,
canonical_ledger_unchanged`. Artifact `11419208661` has ZIP SHA-256
`bc23fdfef7ab304d01e07383c514e801dc4a45ae97a22a49e9c63661860160ea`.

The artifact proves the rejection is an acceptance-builder defect, not runtime
accounting or ledger drift. Governed paper execution is active; four reviewed
forward entries advanced the canonical ledger from the immutable 88-row
baseline to 92 rows, with current-epoch/state rows both 4, chain and projection
parity valid, no missing rows, accounting coverage complete, zero coverage or
economic issues, and matching open symbols `AMD`, `ANET`, `LITE`, `QQQ` across
accounting/state/paper status. Self-check and daily audit pass, sentinel is
quiet/pass on exact commit `3c152d5`, risk is not halted, and equity was
`13443.10`. No halt was manually cleared and no execution was appended or
fabricated by validation.

The completed branch was `fix/issue84-poststart-evidence-forward-trades`. It keeps
the immutable 88-row/digest recovery baseline exact while validating lawful
post-start forward progress by ledger delta, current-epoch/state parity,
accounting/open-symbol reconciliation and the latest governed execution
receipt. The exact captured artifact now builds a passing read-only acceptance
bundle locally; focused tests pass 10/10, including negative regressions for
row-delta, state-row, position and receipt drift.

PR #295 exact validation head `a7c230c6e22dc9aa0e6581fa3be5ca848f3b887f`
and tree `762bb5fe3d633e15ac9326e3ff97a3c95e0df97d` passed the
repository, architecture-debt, Change Safety, refactor and Stage F workflows;
both exact Gunicorn smokes passed. It squash-merged as
`242c1221442ff7d8a457b3b6ad409895b511b379`. The same five merge-head
workflows and both Gunicorn smokes passed. Splendid settled that exact commit,
and runtime workflow `37479420953`, job `112324130755`, passed the 13/13
read-only capture and the governed evidence build. Artifact `11420448302` has
ZIP SHA-256
`332e4dc88ce728de4ba9f46902f4ca0652da7ce21e9aeb6e5d3ba4a4c6e4dafc`.
The accepted snapshot is sentinel quiet/pass on the exact merge, self-check and
daily audit pass, risk unhalted, accounting clean, and ledger chain/projection
parity valid at 93 rows / 5 current-epoch rows with no missing rows. The bundle
records every new check true and remains paper-only/read-only with
`post_start_forward_observations` as the only ongoing blocker; it neither
performed activation nor granted production authority. Next: continue Issue
#84 single-owner cutover work and collect ordinary forward lifecycle evidence
without changing the frozen #202 candidate or treating open-trade profitability
as a restart prerequisite.

## 2026-10-05 Issue #84 — governed marker wrapper repair merged; timestamp correction in progress

PR #293 exact head `125fb0bb3bcff71494ceb98d131f0b09227b7a64`
and tree `2c8e7ff1dfdbad84c217ea3dd60eca1f26cedd25` passed all
four PR workflows and both exact Gunicorn smokes, then squash-merged as
`d2fe34f659f49eb44f938860ccafd12be3436a7b`. All four merge-head code
workflows and both exact Gunicorn smokes passed. Exact Splendid deployment and
the read-only capture succeeded, but runtime job `111937564842` failed closed
while building governed evidence. Artifact `11367456069` has ZIP SHA-256
`a3245c766e95ca76d4ac80eb4a652ffcf976a5b26435e9d2df7c8721fb5e80b1`.

The artifact corrected the incident chronology: the immutable wrapper abort is
`last_discrepancy_local=2026-10-05 08:47:12 CDT`; `09:07:42 CDT` is the later
failed-recovery evaluation and halt timestamp. The PR #293 matcher bound the
incident to the latter, so it rejected the otherwise exact intent/error and
preserved the halt. The active branch is now
`fix/issue84-runtime-wrapper-incident-timestamp`; it changes only that exact
evidence-bound timestamp/reference and retains the wrapper repair and all
three immutable recovery receipts. Focused governed/transaction/journal tests
pass 52/52; exact-head Change Safety passes 21 audit-gate tests, 95 unittest
and 52 pytest cases; repository/configuration/refactor/ownership/typed-config/
debt and whitespace gates pass with zero new critical findings or warnings.
The unchanged local startup path is still limited by the recorded Yahoo rate
limits, so provider exact-head smokes remain mandatory. Next: one bounded PR,
every exact-head gate, then settled exact-main Splendid acceptance. The
validated-runtime pointer above intentionally remains PR #291.

PR #292 merged as `b03a1e34d9b8eeeb63b74caed05273bf353f6ef3`
after all PR and merge-head code gates and both exact Gunicorn smokes passed,
but settled runtime acceptance failed closed. Exact Splendid deployment and the
13/13 read-only capture succeeded; runtime workflow `37321817793` failed only
at `Build governed pre-start or post-start evidence`. Artifact `11350757633`
has ZIP SHA-256
`1a1b17f36ab505be83474bf261f7e46ba689f059d79ab78caa599f3e910914a1`.

At 2026-10-05 08:47:12 CDT a real governed entry attempt aborted before the
canonical append with `TypeError: apply.<locals>.patched_enter_position() got
an unexpected keyword argument '_governed'`, intent
`90dcbb9447ff5cbda53906411d32d0bc71e6983a097a284fecc3e5bcdee9c9c5`,
and `state_restored=true`. Canonical rows remained 88 -> 88 with unchanged
digest `f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
the account remained flat at equity `13429.13`. The runtime correctly latched
`governed pre-append abort recovery evidence drift`; governed v5 is halted and
the accepted-runtime pointer above intentionally remains PR #291. No halt was
manually cleared, and no execution was appended or fabricated.

The merged PR #293 branch was `fix/issue84-runtime-wrapper-governed-marker`. It forwards
the governed marker through all five active entry wrappers omitted from the
prior full-stack regression, extends that regression to the actual runtime
stack, and adds an exact evidence-bound successor recovery for this immutable
abort. The new recovery requires the exact intent, time, error, flat state,
unchanged ledger and both prior immutable recovery receipts; it preserves those
receipts and writes a distinct third-generation receipt. Focused governed-
restart, canonical bridge and journal tests pass 49/49. No production writer,
live or AI authority is added; strategy, sizing and hard-risk limits are
unchanged. Exact-head Change Safety passes its 21-test audit gate plus 100
unittest and 51 pytest cases; repository/configuration/refactor/ownership/
typed-configuration/debt gates pass with zero new critical findings or
warnings, and whitespace validation passes. After installing the declared
runtime dependencies in the ephemeral test image, the local exact Gunicorn
attempt was incomplete rather than passing: bootstrap remained in
`legacy_wsgi_import` after 93 seconds while Yahoo Finance rate-limited SPY,
QQQ and IWM. The two mandatory provider-hosted exact-head smoke jobs therefore
remain required.
Next: publish one bounded PR, require every exact-head gate including both
provider-hosted Gunicorn smokes, then require settled exact-main Splendid
acceptance before moving the validated-runtime pointer or claiming recovery.

## 2026-10-05 Issue #84 — immutable pre-append abort retry merged; acceptance failed closed

The next terminal-retry inspection reproduced a bounded sandbox-journal defect
on accepted main `6fb175337fefbdfca31000b99dd0ea8e31102898`. The first
pre-append recovery correctly wrote `aborted_before_append` without touching
the ledger or StateStore, but an exact retry against the same immutable previous
boundary raised an invariant error instead of returning the existing terminal
receipt. That made a safely completed pre-append abort non-idempotent across a
caller retry or process restart.

The completed branch was `fix/issue84-preappend-abort-idempotence`. An exact retry
now validates the previous ledger and StateStore boundary and returns the
existing receipt without rewriting the terminal record. Ledger-append or
StateStore drift still fails closed without mutation. The regression failed on
current main at the exact `aborted_before_append` branch before the repair;
focused tests now pass 19/19 and the wider transaction/StateStore selection
passes 57/57. Exact-head Change Safety passes 99 unittest plus 28 pytest cases;
repository/configuration/refactor/ownership/typed-config/debt gates pass with
zero new critical findings or warnings, and whitespace validation passes. The
local exact Gunicorn attempt was incomplete rather than passing: bootstrap
remained in `legacy_wsgi_import` after 93 seconds while Yahoo Finance
rate-limited SPY and QQQ. This remains sandbox-only and unregistered with no
production, runtime, order, live, AI, strategy, sizing, hard-risk or
halt-clearing authority. The settled 08:40 CDT Splendid evidence below remains
current on unchanged accepted main; no duplicate runtime research job was
started. PR #292 exact head
`81abf3536b2728192a0fc4cf3e2c13056046e6e6` and exact tree
`2440f59e804178f1d7e08205423534e470b8c9f7` passed all required PR gates and
merged as the commit recorded above. Its sandbox-only journal repair is valid,
but the unrelated active-wrapper abort means deployment acceptance is not yet
settled.

## 2026-10-05 Issue #84 — immutable ledger settlement merged and accepted

The next restart/retry inspection reproduced another bounded identity defect in
the sandbox journal. Retrying `settle_ledger` after the exact append was already
recorded returned the right phase but rewrote `updated_at`, changing the active
record bytes and SHA-256 digest. The same settled append could therefore acquire
multiple journal identities before StateStore recovery.

The completed branch was `fix/issue84-ledger-settlement-idempotence`. An exact retry
of an already `ledger_settled` record now returns the existing immutable record
without a write; the existing ledger-boundary checks still reject any drift.
Focused tests pass 17/17 and the wider transaction/StateStore selection passes
46/46. Exact-head Change Safety passes 99 unittest plus 26 pytest cases;
repository/configuration/refactor/ownership/typed-config/debt gates pass with
zero new critical findings or warnings, and whitespace validation passes. The
local exact Gunicorn attempt was incomplete rather than passing: bootstrap
remained in `legacy_wsgi_import` after 93 seconds while Yahoo Finance
rate-limited SPY and timed out QQQ. This remains sandbox-only and unregistered
with no production, runtime, order, live, AI, strategy, sizing or hard-risk
authority.

PR #291 exact head `4434ede353f5fbdc6ed3d3056f2c478692ec6efe`
and exact tree `7cb27a8d2ef7383841fd8247c2814268858995c1` passed all
four mandatory workflows and both exact Gunicorn smokes, then squash-merged as
`6fb175337fefbdfca31000b99dd0ea8e31102898`. All four merge-head code gates
and both exact Gunicorn smokes passed. Splendid accepted the exact merge and
runtime workflow `37317870438` completed a settled 13/13 read-only capture.
Artifact `11348373585` has ZIP SHA-256
`9b2976638582396e070c1e76bdfc204cfd15ab54de82a4634fe750742e745b39`.

Settled runtime evidence at 2026-10-05 08:40 CDT is pass/quiet on the exact
merge: self-check, accounting, daily audit, canonical chain, market data,
runner and risk pass; the account is flat at equity `13429.13`; the ledger
remains 88 chain-valid rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.
Governed v5 remains active/pass, paper execution enabled and not halted. Runtime
shadow capture remains parity-only and explicitly ineligible as forward
evidence; Monday pre-open is not counted as a completed market session. The
verified-v2 failure remains nonblocking and inapplicable because the active v5
lineage supersedes it. No production writer was activated, and no `/paper/run`
call or direct order was made.

Fresh Splendid read-only evidence at 2026-10-05 08:17 CDT is pass/quiet on exact
main `ccb50d2da2eb73affddfd804130bf46135ae9cc6`: all 13 endpoints are reachable;
self-check, accounting, daily audit, canonical chain, market data, runner and
risk pass; the account is flat at equity `13429.13`; the ledger remains 88 rows
with digest `f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.
Governed v5 is active/pass and not halted. The 15-second first capture timed out
on eight heavier endpoints while five lightweight endpoints remained reachable;
a bounded 60-second retry completed 13/13. This was latency, not an accepted
outage. Monday pre-open time is not counted as a completed forward market
session and no forward trade evidence is claimed.

## 2026-10-04 Issue #84 — immutable terminal recovery merged and accepted

The next restart/replay inspection found a bounded sandbox-journal defect after
PR #289. A repeated recovery of an already `state_committed` transaction
correctly returned `already_committed`, but it also rewrote the terminal record
with the retry timestamp. That changed the record digest and terminal bytes,
so the same completed transaction could acquire multiple terminal identities
before rollover. A focused regression reproduced the mutation exactly.

The completed branch was `fix/issue84-journal-restart-recovery`. It returns an
idempotent receipt for an exact terminal ledger/StateStore boundary without
writing the journal, and fails closed when the terminal boundary is stale or
drifted. The previously merged immutable SHA-256 terminal rollover remains
unchanged. Focused tests pass 15/15; the wider transaction/StateStore selection
passes 44/44; exact-head Change Safety passes 99 unittest plus 24 pytest cases;
repository/configuration/refactor/ownership/typed-config/debt gates pass with
zero new critical findings or warnings. The local exact Gunicorn attempt was
incomplete rather than passing: bootstrap remained in `legacy_wsgi_import`
after 93 seconds while Yahoo Finance rate-limited SPY/QQQ/IWM and IWM also
timed out. Both mandatory PR exact-head smokes subsequently passed.

PR #290 exact head `fa6f6cd64fd7183bd5a6f103cbd4b5e6267c4cd8`
and exact tree `065a1820c2f9c5a46a1ce978c0334378f4eee97b` passed all
four mandatory workflows, then squash-merged as
`ccb50d2da2eb73affddfd804130bf46135ae9cc6`. All four merge-head code gates
and both exact Gunicorn smokes passed. Splendid accepted the exact merge and
runtime workflow `37212039505` completed a settled 13/13 read-only capture.
Artifact `11307226475` has ZIP SHA-256
`19f0c4c9fe942ab0b4a6ca796028c50882ed290a4249588c01709dbdf25ae347`.

Settled runtime remains pass/quiet on the exact merge: self-check, accounting,
daily audit, canonical chain, market data, runner and risk pass; the account is
flat at equity `13429.13`; the ledger remains 88 chain-valid rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.
Governed v5 remains active/pass, paper execution enabled and not halted. The
preserved successor lineage still surfaces the same three historical incident
checks, and verified-v2 remains a nonblocking inapplicable failure because v5
supersedes it. Sunday is not counted as a forward market session; no forward
trade evidence is claimed. This repair remains sandbox-only/unregistered and
grants no production-state, runtime, order, live, strategy, sizing, hard-risk
or AI authority. No `/paper/run` or direct order was used.

## 2026-10-03 Issue #84 — governed restart activated; forward observation pending

PR #288 exact head `dfc470251c535d0959fc571d9f754b7173dc257f`
passed all four mandatory exact-head workflows and both exact Gunicorn smokes,
then squash-merged as `73186024bd3c7b7d89bd0881e7f37b664459202f`.
All four merge-head code gates and both exact Gunicorn smokes passed. Splendid
accepted the exact merge, and runtime workflow `37132568919` completed
successfully with a settled 13/13 read-only capture. Artifact `11277627443`
has ZIP SHA-256
`2892a73b1988072861829fb08890b4a1f3d16461cbb63687634026d63de4889a`.

The exact 2026-10-02 wrapper-stack abort was recovered non-destructively under
receipt version `governed-v5-wrapper-stack-abort-recovery-2026-10-03-v2`.
The prior recovery receipt and historical discrepancy remain preserved. The
canonical ledger is unchanged at 88 chain-valid rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
projection parity, accounting and the daily audit pass. The account remains
flat at equity `13429.13`. Sentinel is quiet and binds exact commit
`73186024bd3c7b7d89bd0881e7f37b664459202f`.

Governed v5 status is `active` / `pass`, risk is not halted, the administrative
validation hold is released, and paper execution is enabled. This activation
was performed by the governed runtime transition, not by the read-only
evidence builder; no `/paper/run` call or direct order was made. Production
authority remains false and AI/ML remains shadow-only. Post-start forward
observations are still required; Saturday time is not a market session and no
forward trade evidence is claimed.

## 2026-10-03 Issue #84 — terminal transaction journal rollover merged and accepted

Weekend cutover-readiness inspection found a concrete repeated-execution
blocker in the shadow-only single-owner transaction journal. Its active record
was never retired after `state_committed` or `aborted_before_append`, so the
first completed transaction permanently owned the one journal path and every
later transaction failed as a competing owner. This did not affect the current
legacy-backed paper runtime because the canonical StateStore writer and journal
remain unregistered, but it would make a future reviewed cutover single-use.

PR #289 exact head `1575f19b600d8d4bc79424b0515870508a15244f`
and exact tree `812ae07f5cac93d658dee8578fa1f9aabce6faf9` passed all
four mandatory workflows and both exact Gunicorn smokes, then squash-merged as
`3303ea63578eba94f0e6aa4b95bb7622b9949264`. All four merge-head code gates
and both exact Gunicorn smokes also passed. Splendid accepted the exact merge,
and runtime workflow `37154475267` completed successfully with a settled 13/13
read-only capture. Runtime artifact `11284694940` has ZIP SHA-256
`afd168dde86edb1a0120f824ae95968d5a0eec10dac440e107c28c4ae3bc1f4b`.

The completed branch was `fix/issue84-terminal-journal-rollover`. It permits reuse
only after an exact terminal record is copied to an immutable SHA-256-named
archive under the same interprocess lock. Active `prepared` or
`ledger_settled` records still reject competitors, transaction IDs cannot be
rebound to different evidence, a conflicting archive fails closed, and
concurrent successor attempts admit only one owner. The implementation remains
sandbox-only and holds no runtime, production-state, order, live, strategy,
sizing, hard-risk or AI authority. Focused transaction/journal tests pass
22/22; the exact-head local Change Safety selection passes 99 unittest plus 22
pytest cases, repository/architecture/configuration/debt gates pass with zero
new critical findings, and whitespace validation passes. A local exact
Gunicorn attempt was incomplete rather than passing: bootstrap remained in
`legacy_wsgi_import` while Yahoo Finance returned provider rate limits. Both
independent CI exact-head smokes subsequently passed.

Settled runtime remained safe and unchanged: sentinel is pass/quiet and binds
the exact merge; self-check, compact audit, accounting, canonical chain,
market data, runner and risk pass; the account is flat at equity `13429.13`;
the canonical ledger remains 88 chain-valid rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.
Governed v5 is active/pass, paper execution remains enabled and risk is not
halted. The recovery status still preserves the recorded successor lineage and
three historical exact-incident checks remain surfaced as failed evidence,
not erased or rewritten. The verified-v2 gate remains a nonblocking,
inapplicable failure because active v5 supersedes that lineage. No production
writer was activated, no `/paper/run` call or direct order was made, and no
Saturday forward market session or trade evidence is claimed.

## 2026-10-03 Issue #84 — latest wrapper-abort recovery implementation

PR #287 exact head `34cddc43533a60d6c8de8114943ebc25d0b8f4aa`
passed all mandatory exact-head workflows and both Gunicorn smokes, then
squash-merged as `77482187576ce8e0afc68bc980db6bb25b2057fb`.
All merge-head code gates and both Gunicorn smokes passed, and Splendid accepted
the exact merge deployment. The 13/13 read-only runtime capture also bound the
sentinel to that exact commit.

Settled governed acceptance correctly failed closed. While PR #287 was still
pending, another market-day attempt on `2026-10-02 08:45:19 CDT` replaced the
last discrepancy with a newer exact pre-append abort: intent
`1891cc36f31ac7eecba784676a506eed33f7b36bb53ede366a763268fd7bba41`,
error `_wrap_enter.<locals>.wrapped() got an unexpected keyword argument
'_governed'`, `state_restored=true`, and canonical rows unchanged 88 -> 88.
The canonical digest remains
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`,
chain/parity are valid, and the account remains flat at cash
`13429.13048559457` / equity `13429.13`. Runtime artifact `11277157216`
(ZIP SHA-256
`4dcae776786816e222f298b05ac0618dab906d1d3c8c809428bebe7b32af0050`)
preserves the exact evidence. No execution was appended or fabricated.

The completed branch was `fix/issue84-latest-wrapper-abort-recovery`. It corrects
the recovery matcher to use the actual wrapper-stack error (PR #287 had matched
the older `_patch_enter` error) and admits only the two independently captured
wrapper-stack incident IDs/timestamps. The newest incident receives the
separate successor receipt while the prior recovery receipt remains unchanged;
near matches remain halted. Focused tests passed 22/22. PR #288 completed the
required exact-head gates, merge and settled acceptance described above.

## 2026-10-01 Issue #84 — Wrapper-stack abort repair in progress

PR #285 completed the single-owner transaction binding and settled on Splendid.
PR #286 added an atomic projection-recovery journal and passed every PR and
merge-head code gate, including both exact Gunicorn smokes. Its merge
`cef87edfac3eee69e8536efb6c3c8acb6fa2683a` deployed exactly and the runtime
artifact captured all 13 endpoints, but the builder correctly rejected settled
acceptance after a second real pre-append abort was found.

At `2026-10-01 08:55:16 CDT`, intent
`35ef0a98a60c43cd979b293e8dee0001967c96a1885f026908876aff12b85c27`
failed with `_wrap_enter.<locals>.wrapped() got an unexpected keyword argument
'_governed'`. State restoration succeeded and canonical rows remained 88 ->
88 with the prior digest unchanged; no execution was appended or fabricated.
The runtime subsequently latched `governed pre-append abort recovery evidence
drift` and remains flat and fail-closed.

The active branch is `fix/issue84-governed-wrapper-recovery`. It repairs all
three remaining active entry wrappers (`risk_reward_structure`,
`multi_timeframe_swing`, and `fundamental_valuation_risk_layer`) so the governed
marker survives the full composed stack. It also adds an exact, non-destructive
successor recovery for this demonstrated incident: the prior recovery receipt
is preserved byte-for-byte, the new incident receives a separate receipt, and
any near-match remains halted. Focused tests currently pass 20/20. Next:
commit/publish one bounded PR, run every exact-head gate and both Gunicorn
smokes, merge only if green, then require settled Splendid acceptance without
calling `/paper/run`.

## 2026-09-29/30 Issue #84 — Governed v5 Restart Recovery

PR #276 implemented the governed paper restart and PR #277 repaired its
post-start evidence contract. The v5 administrative validation hold was
released under the reviewed Issue #84 decision while the account was verified
flat. The unresolved prior-v4 discrepancy remains archived and non-promotable;
no historical exit or execution was fabricated.

On 2026-09-29 the first governed entry attempt failed before any canonical
append. Authoritative read-only status later proved the exact incident:
- operation `entry`, intent
  `0787369dd4481d57c6d73f944f3e14cb89f3088b80ea08e8fe464d95ccac2547`;
- `TypeError: _patch_enter.<locals>.enter() got an unexpected keyword argument
  '_governed'`;
- canonical rows remained `88 -> 88`, state restoration succeeded, and the
  account remained flat;
- the governed abort halt was correctly latched and was not manually cleared.

PR #279 exposed this persisted halt evidence read-only. PR #280 fixed the
demonstrated runtime composition defect by preserving the governed marker
through the paper participation and underdeployment entry wrappers. It merged
as `6364759af8ed256baf9b2bc99adb3ce28b25cdea`; all PR and merge-head code gates
and both Gunicorn smokes passed, and Splendid accepted that exact SHA. Settled
runtime evidence remained flat at cash `13429.13048559457` / equity `13429.13`;
the immutable canonical ledger remained hash-valid at 88 rows, zero v5 rows,
projection parity true, digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.

PR #281 implemented that one-incident recovery transition. Its exact head
`82ff065d8022eb93aa06bd2065462c804c1df860` passed all mandatory workflows and
both Gunicorn smokes, then squash-merged as
`023f1eddff9489fd667e0fcb09f5f510600d1e78`. Exact-merge code gates and the
authoritative Splendid deployment passed.

Settled read-only acceptance then exposed a new exact boundary defect. The
normal 2026-09-30 fresh-day risk reset cleared the governed abort halt and all
non-daily governed release provenance before the reviewed recovery transition
ran. Runtime therefore became `active` / `risk_halted=false` while
`preappend_abort_recovery` remained null. Loss of
`governed_restart_prior_halt_reason` also made the exact verified-flat
zero-trade accounting exception unavailable: accounting is `warn` with
`coverage_complete=false` / `trade_ledger_empty`, and the sentinel reports one
critical accounting incident. The merge-head runtime job captured 12/12
endpoints but correctly rejected governed evidence (run `36721598068`, artifact
`11101855292`). This is not settled acceptance.

Immutable evidence remains unchanged: flat cash `13429.13048559457`, equity
`13429.13`, no positions, 88 chain-valid/parity-valid canonical rows, zero v5
rows, no missing rows, and digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.
The exact historical wrapper discrepancy remains present. No `/paper/run` call
or order occurred.

The active repair branch is
`fix/issue84-fresh-day-governance-carryforward`. It preserves only governed
release/recovery provenance plus an active exact pre-append abort across daily
counter resets, and reconciles the already-reset one-off incident into a
persisted recovery receipt only after the same exact lineage, flatness,
hard-risk, canonical digest/row/chain/parity and no-error checks pass. Drift
re-latches a fail-closed halt. Focused restart/fresh-day tests pass 24/24;
impact-aware Change Safety passes 95 unittest plus 15 pytest regressions; local
architecture-debt comparison passes with zero growth. Publish one bounded PR,
require every exact-head gate and both Gunicorn smokes, then repeat settled
Splendid acceptance without calling `/paper/run`.

## Communication and Continuity

Keep all Trading-bot progress, blockers, merge notices, runtime findings, and issue-status updates in the currently active main ChatGPT Trading conversation. Do not branch individual issue updates into separate chats unless the user explicitly requests a transition.

Routine bounded stability work should be handled automatically: investigate, repair, test, merge when every required exact-head gate is green, then validate authoritative Splendid deployment evidence. Escalate only genuinely blocked or authority-changing decisions.

## Standing Continuous-Improvement Authorization

The user has authorized one canonical hourly `Trading Continuous Improvement`
task to continue across all current and future demonstrated bug fixes,
reliability/accounting/runtime work, approved shadow-AI upgrades, and
evidence-backed performance improvements. It must not stop or pause merely
because one issue, PR, or upgrade program finishes. The older overlapping
`Trading Issue Watch` task is paused to prevent concurrent automations from
racing on the same repository.

Within paper authority, routine bounded work is pre-authorized and must not wait
for user review or approval:
- investigate demonstrated defects and create/update issues, branches, tests,
  contracts, and PRs;
- inspect exact diffs and repair only demonstrated failures;
- merge automatically only when every required exact-head gate is green;
- validate settled authoritative Splendid evidence after deployment;
- update this handoff after every material finding, design decision, PR, merge,
  runtime result, blocker, or completed stage;
- continue to the next highest-priority safe item.

Performance changes are also pre-authorized only when they satisfy
`VALIDATION_POLICY.md`: baseline-versus-candidate evidence, untouched holdout or
walk-forward testing, realistic costs/slippage, regime and calendar
segmentation, trade-count/turnover/exposure/concentration review, one-variable
ablation, forward shadow or bounded paper canary, all required exact-head CI,
and post-deploy self-check/runtime acceptance. Favorable evidence may be merged
without waiting for routine user approval; unfavorable or inconclusive changes
must not be promoted.

Reserved boundaries still require separate explicit user authorization:
- enabling live trading or changing broker credentials;
- granting AI/ML order, sizing, stop/target, exit, or capital-allocation
  authority;
- relaxing hard daily-loss/drawdown or other hard-risk limits;
- destructive or irreversible canonical, accounting, state, history, day-peak,
  or recovery-evidence changes;
- any expansion beyond the established paper-only authority.

Rules remain sole execution authority and AI/ML remains shadow-only. Escalate
only genuine blockers, missing credentials/authority, destructive actions, or a
proposal that crosses one of the reserved boundaries. Keep all material
user-facing updates in the current main Trading conversation.

## Standing Safety / Authority Boundaries

- Paper-only unless separately authorized.
- Rules engine remains sole execution authority; ML/AI remains shadow-only.
- Never delete, edit, relabel, truncate, fabricate, or reorder immutable canonical execution-ledger rows.
- Never manually clear lifecycle/risk halts or validation holds merely to make an audit pass.
- Never rewrite day peaks, risk-day history, account history, or historical accounting state merely to make an audit pass.
- Do not casually call `/paper/run`; prefer automated read-only runtime snapshots/audits.
- Do not change strategy logic, signal/participation thresholds, sizing policy, hard-risk thresholds, live authority, or ML execution authority as part of stability repair without separate authorization.
- Historical accounting correction must use exact-evidence successor accounting with archived evidence and validation hold, never immutable-history edits.
- Relevant repairs require exact-head Change Safety Audit, Repository Safety and Performance Audit Validation, Architecture Debt Regression Gate, full Refactor/Ownership/Configuration/State/Decision/Runtime/Startup/Research Audit, exact Gunicorn startup smoke, and affected focused invariant suites before automatic merge.

## Established v4 Successor Boundary

Issue #126 was the post-#82 SLS canonical exit/state divergence caused by re-entrant legacy accounting during full-exit processing. PR #127 prospectively contained the resurrection defect. PR #128 and subsequent bounded verifier repairs established deterministic v3→v4 successor recovery without rewriting immutable history.

The exact recovery disposition remains:
- retain all canonical rows immutably;
- include the valid SLS full exit;
- include the valid DHR partial exit;
- include the valid canonical-only terminal DHR full exit;
- exclude only the proven invalid re-entrant SLS partial from successor economics;
- preserve validation hold, risk/day-peak history, strategy, sizing, hard-risk limits, live authority, and ML authority.

The authoritative active epoch is `stable-paper-v4-20260826-successor01`. Issue #126 is closed. Its validation hold was formally released on 2026-09-02 through the separate governed gate in Issue #154 and PRs #155–#156; see the release record below.

## Recently Closed Runtime/Observability Issues

### Issue #143 — legacy v2 diagnostic false WARN

PR #145 made the legacy verified-v2 recovery gate non-applicable when an active v4+ lineage is proven while retaining the raw forensic evidence. It also made optional root-route failures nonblocking only when required core runtime health is independently proven. Issue #143 is closed.

### Issue #146 — `/paper/status` and root latency

PRs #147–#149 progressively removed expensive read-only status persistence/reconciliation, added lightweight in-memory core status views, and fixed root JSON content negotiation. Final settled Splendid acceptance proved `/paper/status` and root respond normally while preserving all trading/state authority boundaries. Issue #146 is closed.

## 2026-09-02 Issue #150 — DELL Serialized Micro-Share Residue — CLOSED

### Morning finding

The morning audit found a read-only accounting classification defect, not a canonical or persisted-state defect. Authoritative Splendid was flat with cash approximately `13475.004711`, equity approximately `13475.00`, and no persisted positions, while deterministic accounting reconstruction incorrectly reported DELL as open.

The DELL v4 lifecycle was:
- short entry `2.323047 @ 436.96`;
- partial exit `0.766605 @ 426.25`;
- terminal exit `1.556441 @ 466.10`.

Six-decimal serialization leaves exactly `0.000001` share arithmetic residue. `paper_bidirectional_accounting_guard.py` already defined `STATE_TRADE_QTY_SERIALIZATION_TOLERANCE = 5e-6`, but the final reconstructed-open-position predicate still used `> 1e-9`.

Two unsafe repo-agent attempts, PRs #151 and #152, were rejected and closed unmerged because they destructively rewrote unrelated production code. No unsafe change reached `main`.

### PR #153 repair

PR #153 applied the bounded intended repair: use the existing `5e-6` serialization tolerance only for final reconstructed-open-position classification, preserving exit-overrun tolerance, cash/economic arithmetic, canonical semantics, persistence/state, strategy, signals, sizing, risk thresholds, halt/validation hold, live authority, ML authority, and order authority. Focused regressions cover the DELL `1e-6` terminal residue, a residue above `5e-6`, and existing over-exit behavior.

PR #153 exact head `7a3933831a4c56bba6eb78a976f1a1f0b006c2b0` passed every required exact-head gate:
- Change Safety Audit;
- Repository Safety and Performance Audit Validation;
- Architecture Debt Regression Gate;
- full Refactor/Ownership/Configuration/State/Decision/Runtime/Startup/Research Audit;
- exact Gunicorn startup smoke;
- focused accounting regressions.

It was squash-merged as runtime commit `cc5f6b6c2ed0b155a4a20b6ebd2210633b981e03`.

The first automatic post-merge runtime artifact was captured while Splendid was still in deferred registration and was deliberately rejected as acceptance evidence. Issue #150 was reopened until a settled read-only capture could prove the runtime result.

### 2026-09-02 12:03 CDT settled Splendid acceptance

A fresh rerun against the fully settled authoritative deployment proved:
- bootstrap ready, phase `delegating`, application ready;
- all `11/11` runtime-research endpoints reachable; no required endpoint or classification failures;
- self-check `pass`, no failing components;
- active epoch `stable-paper-v4-20260826-successor01` with `validation_hold=true`;
- persisted cash `13475.004711441643`, equity `13475.0`, positions `[]`;
- accounting model `bidirectional_margin_v1`, coverage complete, `coverage_issue_count=0`, `economic_issue_count=0`;
- reconstructed cash/equity `13475.004291` / `13475.004291`;
- critically, `reconstructed_open_positions=[]`: the DELL phantom lot is gone;
- canonical execution ledger append-only/hash-valid at 55 rows, 9 current-v4 rows, zero parse/hash errors; latest execution ID `300a83cb7ec14b69884f701ca847ec01`;
- market-data accounting `pass`, `7782/7782` requests classified, zero in-flight/unclassified requests, provider circuit closed;
- runner `pass`, no active error, last successful automatic run approximately `12:03:15 CDT`, last completed cycle approximately `12:03:19 CDT`;
- fresh risk day `pass`; risk not halted; intraday drawdown approximately `2.43%`; net daily loss approximately `0.568%`; self-defense inactive with reason `feedback loop clear`;
- the snapshot-level `WARN` is solely the explicitly non-applicable legacy verified-v2 gate (`superseded_by_active_v4_plus_lineage`), not an active v4 defect.

Issue #150 is closed as completed on this settled evidence. No canonical/state/history/risk/strategy/sizing/live/ML/order authority was changed.

## 2026-09-02 Issue #158 — Released-v4 Legacy Auto-Reconciliation — CLOSED

Fresh settled Splendid startup evidence after validation release proved that the
legacy `paper_accounting_integrity_guard` temporarily auto-reconciled explicit
v4 successor economics during registration. It observed persisted cash/equity
near `13475.004291 / 13475.0`, rebuilt from an incomplete legacy baseline near
`9941.007861`, reported a roughly `3533.9964` discrepancy, and set
`repaired=true` because `validation_hold=false`.

The final successor owner restored the authoritative v4 state. Subsequent
self-check and compact daily audit are clean: cash/equity remain approximately
`13475.004291 / 13475.0`, positions are flat, accounting has zero
coverage/economic issues, the canonical ledger is hash-valid at 55 rows / 9 v4
rows, runner and market-data accounting pass, and there is no lasting capital
corruption.

The demonstrated defect was the transient mutation path: v3+ protection in
`paper_accounting_integrity_guard.py` was incorrectly conditional on the
validation hold. PR #159 keeps all v3+ successor generations
observational/read-only after release while preserving verified-v2 legacy
repair behavior. All four required exact-head workflows passed and PR #159 was
squash-merged as `439c7b1d9675f233ca9d0eff2a54aa04b1780ad9`.

Settled Splendid acceptance after a fresh automatic cycle proved:
- startup detected the incomplete legacy reconstruction but reported
  `successor_accounting_read_only=true`,
  `automatic_repair_suppressed=true`, and `repaired=false`;
- the settled read-only accounting endpoint uses version
  `paper-accounting-integrity-2026-09-02-v3-successor-readonly`, reports
  `overall=pass`, and reconstructs cash/equity `13475.004291`;
- persisted cash/equity remain `13475.004291 / 13475.0`, with no positions;
- accounting coverage/economics are clean and reconstructed open positions are
  empty;
- canonical ledger remains hash-valid at 55 rows / 9 v4 rows;
- market-data accounting is complete at `1381/1381`, with zero in-flight or
  unclassified requests;
- the post-restart automatic cycle succeeded at approximately 14:07:18 CDT
  with no runner error;
- the v4 validation release remains intact;
- the only audit WARN remains the existing elevated-drawdown advisory near
  2.43%, with no halt or self-defense.

Issue #158 is closed. No canonical/history/accounting evidence, risk/day-peak
state, strategy, signals, thresholds, sizing, hard-risk limits, live authority,
ML authority, or order authority changed. Issue #157 is resumed.

## Current Post-Validation Boundary

There is currently no demonstrated canonical/accounting correctness defect,
active runtime endpoint-latency defect, runner error, market-data accounting
gap, or risk halt. The active v4 successor's governed validation hold remains
released on settled evidence.

Post-validation work may proceed under the standing continuous-improvement
authorization. Paper-only authority, immutable canonical/accounting evidence,
hard-risk controls, and rules-only execution authority remain unchanged.

## Immediate Next Action

Issue #157's five implementation stages are complete. Keep its reviewer/client
disabled until provider/model selection, exact token-category pricing,
credentials, and a bounded shadow-only activation/configuration change are
available. Rules remain sole execution authority; forward evidence cannot
self-promote.

Continue the scheduled read-only operational audits. If a demonstrated bug or
higher-priority reliability issue appears, repair it automatically within the
standing boundary, require every exact-head gate, merge only when green,
validate settled authoritative Splendid evidence, and record the result here.
Otherwise select the highest-value evidence-backed performance experiment and
apply `VALIDATION_POLICY.md`; promote only favorable, reproducible,
forward-validated paper evidence.

Correctness, accounting integrity, runtime stability, and deterministic
recovery remain ahead of performance optimization.

## 2026-09-02 v4 Governed Validation Release — COMPLETE

Issue #154 and PRs #155–#156 added and corrected a separate paper-only,
fail-closed release gate for the exact active epoch
`stable-paper-v4-20260826-successor01`. The historical v1 release module remains
unchanged and cannot release v4. PR #155 was squash-merged as
`8436e73248865a003ae92e0a85aa412029941f32`; PR #156 preserved the exact released
v4 successor shape through legacy startup compatibility and was squash-merged as
`861382ceca2d065cde7b441f19d98471c1779489`.

Both PRs passed the required exact-head Change Safety, Repository
Safety/Performance, Architecture Debt, and full Refactor/Ownership/Configuration/
State/Decision/Runtime/Startup/Research gates. Focused release and successor
compatibility regressions passed locally.

Settled authoritative Splendid acceptance at approximately 13:07 CDT proved:
- bootstrap ready and delegating;
- v4 release endpoint `status=released`, `released=true`,
  `validation_hold=false`;
- epoch `validation_release_status=released`, `validation_released=true`, and
  `forward_validation_required=false`;
- 23 valid exact lifecycle rows, including 19 post-v4 rows;
- canonical ledger append-only/hash-valid at 55 rows / 9 current-v4 rows;
- accounting coverage complete with zero coverage/economic issues and no
  reconstructed open positions;
- persisted/reconstructed cash and equity within the governed tolerance;
- risk not halted, self-defense inactive, runner healthy, and market-data
  accounting pass.

The compact audit remains WARN only for the existing elevated-drawdown advisory
(`intraday_drawdown_pct` approximately 2.43%); this is not a validation,
accounting, canonical, runner, or market-data blocker. No risk state, canonical
history, day peak/history, strategy, sizing, hard-risk limits, live authority,
ML authority, or order authority changed.

The formal Post-Validation AI gate is now open. Begin with a complete current
repository/code/handoff/ownership/configuration/state/runtime/research review.
Implement the previously approved AI research/adversarial improvements strictly
shadow-only: fail-closed structured AI client, adversarial reviewer, canonical
outcome memory, source/citation and inference-cost telemetry, and AI-vs-rules
counterfactual scorecards. Rules remain sole execution authority.

## 2026-09-02 Pre-Close Operational Audit — WARN / structurally healthy

A fresh settled read-only runtime snapshot at approximately 14:30 CDT, rerun after PR #160 deployment finished registering, proved the authoritative Splendid application ready and delegating with all `11/11` monitored endpoints reachable and no classification failures. The initial automatic artifact captured during registration was rejected as transient deployment evidence and was not treated as a runtime defect.

Settled pre-close evidence:
- self-check `pass`, 9 components checked, no failing components;
- cash/equity `13475.004291 / 13475.0`, no open positions, unrealized P/L `0.0`;
- active epoch `stable-paper-v4-20260826-successor01`, validation hold remains released (`false`);
- accounting `ok`, coverage complete, `coverage_issue_count=0`, `economic_issue_count=0`, reconstructed open positions `[]`;
- canonical ledger append-only/hash-valid at 55 rows, 9 current-v4 rows; latest execution remains BBAI exit `300a83cb7ec14b69884f701ca847ec01`;
- market-data accounting `pass`, `1542/1542` requests classified, zero in-flight/unclassified requests, provider circuit closed;
- runner `pass`, no active error, latest successful automatic run `14:26:21 CDT`, completed cycle `14:26:26 CDT`;
- fresh-day baseline `pass`, no halt, no pending reset;
- risk status `warn` only for elevated intraday drawdown approximately `2.43%`; net daily loss approximately `0.568%`; self-defense inactive;
- profit guard is active because the configured day-profit hard lock had been reached earlier; the current rules result blocks new entries with `entry_block_reason=profit_guard_active` and this is expected configured behavior, not a correctness failure;
- the legacy verified-v2 recovery endpoint still reports raw `fail`, but classification is explicitly non-applicable because the active lineage is v4+ (`superseded_by_active_v4_plus_lineage`); it is nonblocking and does not indicate an active v4 defect.

No new canonical, accounting, runtime, market-data, runner, state, risk-halt, or execution-safety regression was demonstrated. No bug repair or authority change was required. PR #160 Stage 1 is contract/design-only; all four main-branch required workflows passed after merge, including exact Gunicorn startup smoke. Continue Issue #157 Stage 2 shadow-only work under the standing boundary.

## 2026-09-02 Issue #157 Stage 2 — Provider-Neutral Client — COMPLETE

PR #161 added `shadow_ai_research_client.py`, deterministic fake-provider
tests, and the Stage 2 contract/design update. The client is disabled by
default and has no bundled provider SDK, network transport, route, worker,
persistence owner, runtime registration, execution-path hook, or order action.

The client enforces exact request/result cycle, candidate, and input identity;
timezone-aware deadlines; bounded timeout and at most two attempts; retries
only for explicitly transient transport failures; strict `agree`, `reject`, or
`unavailable` decisions; pessimistic complete fallbacks; HTTPS-only citation
normalization with external content marked untrusted; bounded free text and
telemetry; and exact USD cost only when complete configured token-category
pricing is available.

Focused contract/client validation passed 15 tests. Full repository validation
passed across 302 tracked Python files, Railway configuration validation passed,
and the exact diff contained only five intended files. All four required
exact-head PR workflows passed, including the full Refactor/Ownership/
Configuration/State/Decision/Runtime/Startup/Research audit and exact Gunicorn
smoke. PR #161 was squash-merged as
`177ba3a96b25463c01bbc7d76c39c9bd4c1cf4b7`.

Settled authoritative Splendid acceptance after the post-merge restart proved:
- deferred startup completed and the application is ready/delegating;
- self-check is `pass` with no failing components;
- persisted cash/equity remain `13475.004291 / 13475.0`, flat;
- active v4 validation remains released;
- accounting coverage and economics remain clean with no reconstructed open
  positions;
- canonical ledger remains append-only and hash-valid at 55 rows / 9 current-v4
  rows;
- runner remains enabled with no active error and correctly skips after market
  close;
- market-data accounting remains complete with no provider circuit;
- no `/paper/shadow-ai-research-status` route exists (`404`), confirming Stage
  2 did not create a runtime surface;
- the only operational WARN remains elevated drawdown near 2.43%, with no halt
  or self-defense.

No strategy, signal, ranking, selection, sizing, exposure, stop, target, exit,
risk, accounting, canonical/history, state/day-peak, live, ML, or order authority
changed. Issue #157 remains open for Stage 3: a bounded asynchronous adversarial
reviewer extending the existing observer owner, with a single explicitly
started off-thread worker, immutable request snapshots, nonblocking bounded
queue/drop telemetry, and stale-result rejection.

## 2026-09-02 Issue #157 Stage 3 — Asynchronous Reviewer — COMPLETE

PR #162 added shadow_ai_adversarial_reviewer.py and integrated it only through
the existing completed-cycle observer and post-composition runtime registration
owners. It adds no run_cycle wrapper, callable owner, provider transport,
persistence owner, execution route, order callable, or automatic promotion.

The reviewer freezes each bounded candidate request as canonical JSON before
queueing, permits at most 128 queued items and 10 requests per cycle, drops new
research immediately when full, and permits exactly one explicitly started
daemon worker only when reviewer/client/provider configuration is complete.
Provider work cannot run on the execution thread. Late, mismatched, malformed,
or unavailable output is retained only as invalid telemetry and cannot join a
canonical outcome.

Focused client/reviewer/observer/registration validation passed 38 tests.
Repository validation passed across 304 Python files and Railway configuration
validation passed. The first PR head was correctly blocked because a local
timestamp parser duplicated the Stage 2 client helper. The implementation was
narrowed to reuse the existing helper; the architecture-debt delta returned to
zero, all focused tests remained green, and every required exact-head workflow
passed, including Change Safety, Repository Safety/Performance, Architecture
Debt, the full ownership/configuration/state/decision/runtime/startup/research
audit, and exact Gunicorn smoke. PR #162 was squash-merged as
5c4ecdb631c318ecb05dfaf8b8cc29f6d0147e24.

Settled authoritative Splendid evidence after the new process completed
deferred registration proved:
- bootstrap ready/delegating and research isolation active;
- run-report guard v4 installed as the sole final observer owner;
- adversarial reviewer registered with enabled=false, worker_started=false,
  worker_count=0, empty queue/history, and zero provider/request activity;
- execution_waits_for_result=false and every authority mutation flag false;
- self-check pass with no failing components;
- cash/equity 13475.004291 / 13475.0, flat;
- accounting coverage/economics clean, no reconstructed positions;
- canonical ledger append-only/hash-valid at 55 rows / 9 current-v4 rows;
- v4 validation release intact;
- runner enabled with no active error and correct after-close skip behavior;
- market-data accounting complete with zero unclassified requests and provider
  circuit closed;
- the only audit WARN remains the existing 2.43% drawdown advisory, with no
  halt or self-defense.

No strategy, signal, ranking, selection, sizing, exposure, stop, target, exit,
risk, accounting, canonical/history, state/day-peak, live, ML, or order
authority changed. Issue #157 remains open for Stage 4 canonical outcome memory
and AI-vs-rules counterfactual scorecards.

## 2026-09-02 Issue #157 Stage 4 — Canonical Outcome Memory — COMPLETE

PR #163 added `shadow_ai_outcome_memory.py`, focused invariants, and a bounded
change-safety regression selector for the complete shadow-AI subsystem. The
module is a pure read-only research library: it adds no runtime hook, route,
worker, provider transport, persistence owner, state save, canonical-ledger
reader/writer, execution input, or automatic promotion mechanism.

The memory accepts only already-derived, integrity-qualified outcomes keyed by
an immutable canonical execution ID. Canonical source IDs must include the
primary ID; path evidence must be valid and training-eligible; MFE, MAE,
realized return, entry notional, holding period, and declared comparison
dimensions must be complete and finite. Identical duplicates deduplicate, while
contradictory rows sharing an execution ID are entirely excluded. Comparable
retrieval requires the same side and uses deterministic strategy/setup/regime/
sector/bucket/volatility/session/signal similarity.

Counterfactual scorecards require an explicit one-to-one binding across exact
`cycle_id`, `candidate_id`, `input_fingerprint`, and canonical execution ID;
symbol/time inference is forbidden. They compare the realized rules P&L with
the shadow agree/reject outcome and subtract exact inference cost. Missing cost
leaves net metrics null. Small, concentrated, incomplete, duplicate, missing,
or contradictory samples remain inconclusive; sufficient diverse evidence is
still labeled observational-only and can never self-promote.

The impact-aware gate now automatically runs the research contract, client,
reviewer, and outcome-memory tests whenever any `shadow_ai_*` implementation or
test changes. Local exact-head validation passed 97 core and shadow regressions,
repository/Railway validation, and all structural ownership/configuration/debt
checks with zero new critical findings or warnings. All four required PR gates
then passed on remote head `7e5f538b6c29c433787b6106b4c34600fa7db2df`.
PR #163 was squash-merged as
`a191af92b9e52ab4e8324911e1b9dac563452518`.

Settled authoritative Splendid evidence on that exact deployed commit proved:
- bootstrap ready and delegating;
- deployment commit exactly `a191af92b9e52ab4e8324911e1b9dac563452518`;
- self-check `pass`;
- cash/equity `13475.004291 / 13475.0`, no positions;
- accounting coverage complete with zero coverage/economic issues and no
  reconstructed open positions;
- canonical ledger append-only/hash-valid at 55 rows / 9 current-v4 rows;
- v4 validation release remains intact with `validation_hold=false`;
- runner enabled with no active error and correct after-close skips;
- risk not halted and self-defense inactive;
- compact audit WARN remains only the existing 2.43% drawdown advisory.

No strategy, signal, ranking, selection, sizing, exposure, stop, target, exit,
risk, accounting, canonical/history, state/day-peak, live, ML, or order authority
changed. Issue #157 remains open for Stage 5: bounded read-only observability,
source/cost/fallback evidence, state-size/restart checks, and forward shadow
validation. A provider transport and any reviewer enablement remain separate,
explicit configuration work; rules remain sole execution authority.

## 2026-09-03 Issue #157 Stage 5 — Bounded Observability — COMPLETE

PR #164 added a separate, bounded research-evidence store and the read-only
`/paper/shadow-ai-research-status` surface. The store is not portfolio state or
canonical execution evidence. It retains at most 500 records, 32 KB per record,
and 8 MB overall; uses canonical JSON, SHA-256 checksum validation, atomic
replacement, exact cycle/candidate/input identities, and idempotent duplicate
handling; and fails closed without overwriting corrupt or contradictory data.
Full prompts, raw reasoning/source bodies, secrets, authorization, credentials,
and token values are rejected recursively.

Completed reviewer records can be persisted from the existing asynchronous
worker, never from the execution thread. Persistence failure is telemetry-only
and cannot stop the worker or affect the rules result. The status surface reports
decision/provider/model counts, sources and citations, fallbacks, token
categories, exact inference cost coverage, store size/integrity/restart state,
and forward-evidence readiness. Readiness requires an enabled/live reviewer,
restart-valid evidence, at least 100 exact join-eligible results, no more than
20% unavailable results, and complete exact-cost coverage. Meeting those
diagnostics never authorizes promotion or any execution behavior.

The client and reviewer remain disabled by default and no provider transport was
added. The impact-aware Change Safety gate now automatically runs the complete
contract/client/reviewer/outcome-memory/evidence-store/observability regression
set for every future `shadow_ai_*` change. Local validation passed 74 focused
tests, repository/Railway validation across 312 Python files, and structural,
ownership, typed-configuration, and debt checks with zero new critical findings
or warnings. All four required exact-head workflows passed on
`e8dd69e845e363d26a1b854b0b343fe4b8473605`. PR #164 was squash-merged as
`492ccd0136b4499a1f85b77ef0ba52944fe826ae`.

Settled authoritative Splendid evidence on the exact deployed merge proved:
- bootstrap `ready` and delegating;
- deployment commit exactly `492ccd0136b4499a1f85b77ef0ba52944fe826ae`;
- self-check `pass` with 9 passed components, 1 deferred research component,
  zero warnings/failures, and no next action;
- Stage 5 route `pass`, restart-loadable store with valid integrity, zero bytes/
  records/writes, and no rejected evidence;
- reviewer disabled with zero workers, cycles, candidates, requests, provider
  calls, results, persistence attempts, fallbacks, tokens, or inference cost;
- cash/equity `13475.004291 / 13475.0`, no positions;
- bidirectional accounting coverage complete with zero coverage/economic issues
  and reconstructed cash/equity `13475.004291 / 13475.004291`;
- canonical ledger append-only/hash-valid at 55 rows / 9 current-v4 rows;
- v4 validation remains released with `validation_hold=false`;
- auto runner enabled, thread active, no current error, and normal premarket
  closed-session skips;
- risk not halted, self-defense inactive, and daily audit `pass` (11/11).

No strategy, signal, ranking, selection, sizing, exposure, stop, target, exit,
risk, accounting, canonical/history, state/day-peak, live, ML, or order authority
changed. Issue #157's five implementation stages are complete. Beginning paid
forward evidence still requires a separately selected provider/model, exact
pricing, credentials, and an explicit bounded enablement/configuration change;
it remains shadow-only and can never self-promote. Continuous improvement should
otherwise proceed to demonstrated correctness defects first, then the highest-
value evidence-backed performance work under `VALIDATION_POLICY.md`.


## 2026-09-03 Issue #165 — Concurrent State Serialization / Stale Runner Error — CLOSED

A handoff-only restart after Stage 5 exposed a real, previously observed runner
failure: the first automatic cycle raised `dictionary changed size during
iteration`. Later premarket closed-session cycles completed, but the old error
remained classified as active, causing self-check WARN and compact daily-audit
FAIL despite successful recovery.

The bounded root cause had two parts. `atomic_json_write` streamed a live nested
state dictionary directly through `json.dump`, so concurrent watchdog mutation
could invalidate iteration. Separately, the cycle-completion owner did not clear
an active runner error after a later cycle returned successfully or completed an
expected closed-market skip.

PR #166 now pre-serializes a stable JSON snapshot before opening/replacing the
state file, retries only the two recognized concurrent-dictionary mutation
errors up to five bounded attempts, and otherwise fails closed. A successfully
completed cycle preserves the prior failure as recovered forensic evidence and
then clears only the active runner-error fields; a failed cycle never clears an
error. Four focused regressions cover retry/success, bounded failure, successful
recovery, and failure retention. Repository/Railway/structural/ownership/
configuration/debt validation passed, and all four required exact-head workflows
passed on `ac0ae3012b8af6f78fec020a15825604b02dea85`. PR #166 was squash-merged
as `1efd939c8906aefa1e19b7d8df1a6047357094e2`.

Settled authoritative Splendid acceptance after a fresh startup and automatic
premarket closed-session cycle proved:
- exact deployed commit `1efd939c8906aefa1e19b7d8df1a6047357094e2`;
- bootstrap ready/delegating;
- runner enabled with a completed automatic cycle, `last_error=null`, and the
  historical dictionary-mutation failure retained as `last_recovered_error`;
- state I/O version
  `state-io-hardening-2026-09-03-v2-stable-serialization`, valid state,
  stable pre-serialization, five bounded mutation retries, atomic save, and no
  overlapping run cycle;
- self-check `pass` and compact daily audit `pass` at 11/11;
- cash/equity `13475.004291 / 13475.0`, no positions;
- bidirectional accounting coverage complete with zero coverage/economic issues;
- canonical ledger append-only/hash-valid at 55 rows / 9 current-v4 rows;
- v4 validation release intact with `validation_hold=false`;
- risk not halted, self-defense inactive, and market-data accounting complete;
- Stage 5 research status `pass`, with the reviewer still disabled, zero
  workers/provider calls/results/cost, and a valid restart-loadable empty store.

No canonical/accounting/history/day-peak evidence, strategy, signals, ranking,
sizing, exposure, hard-risk limit, live authority, ML authority, or order
authority changed. Issue #165 is closed.

## 2026-09-03 Issue #167 — Forward Performance Evidence Integrity — CLOSED

Fresh authoritative forward-shadow research exposed catastrophic transient marks
that had been retained as durable MFE/MAE evidence. Although current prices and
horizon returns were near entry, VZLA reported MFE above 10,800%, SRPT above
6,700%, and the balanced aggregate reported average MFE/MAE of +329.2547% /
-64.4054%. Trading, accounting, canonical, runner, market-data, and risk state
remained healthy; the demonstrated defect was confined to research-evidence
integrity and blocked any performance promotion.

PR #168 reuses the established symmetric 0.40x..2.50x source-integrity envelope
against the immutable shadow entry price before updating excursions or resolving
horizons. Catastrophic marks can no longer overwrite the last trusted mark or
outcomes; only bounded rejection reason/ratio telemetry is retained. Existing
contaminated rows are classified read-only and excluded from aggregates, actual-
entry counts, and missed-candidate comparisons without rewriting historical
evidence. Forward summaries now expose eligible/excluded counts, exclusion
reasons, and `historical_rows_rewritten=false`; evidence remains explicitly
`inconclusive` and `promotion_eligible=false` whenever contamination is present.
Four focused regressions cover long and short rejection, valid resolution, and
read-only legacy exclusion, and the Change Safety gate now selects them for every
future performance-evidence integrity change.

Local focused and canonical validation passed 80 tests plus repository/Railway/
structural/ownership/configuration/debt validation with zero new critical findings
or warnings. The exact four-file diff passed all four required exact-head
workflows on `cc4c9e6f863d2261ed99301748536c5e0b9bc829`. PR #168 was squash-
merged as `3660942dd9e04024f0080bfdc58df9ee077fec3a`.

Settled authoritative Splendid evidence on the exact deployed merge proved:
- bootstrap ready/delegating and deployment commit exactly `3660942dd9e04024f0080bfdc58df9ee077fec3a`;
- forward evidence v2 retained all 1,200 rows, classified 998 eligible and 202
  excluded as `stored_excursion_outside_source_envelope`, and rewrote none;
- the eligible balanced aggregate is bounded at average MFE +2.8618% and MAE
  -3.0585%, while promotion remains false and evidence remains inconclusive;
- self-check `pass` with 9 passed components, only performance evidence deferred,
  zero warnings/failures, and no next action;
- compact daily audit `pass` at 11/11 and market-data accounting complete;
- bidirectional accounting coverage complete with zero coverage/economic issues
  and reconstructed cash/equity `13475.004291 / 13475.004291`;
- canonical ledger append-only/hash-valid at 55 rows / 9 current-v4 rows;
- v4 validation release intact with `validation_hold=false`;
- runner enabled with fresh automatic premarket skips and no active error;
- risk not halted, self-defense inactive, and intraday/daily loss metrics zero.

No strategy, signal, ranking, selection, sizing, exposure, stop, target, exit,
risk, accounting, canonical/history, state/day-peak, live, ML, or order authority
changed. Issue #167 is closed. Future performance work must use only integrity-
eligible evidence and continue to satisfy `VALIDATION_POLICY.md` before promotion.

## 2026-09-03 Issue #96 — Read-Only Runtime Sentinel Stage — COMPLETE

The repository already contained a deterministic offline `system_sentinel`
classifier, but it was not connected to authoritative runtime diagnostics. PR
#169 added the on-demand read-only `/paper/system-sentinel-status` route. It
composes existing valuation, bidirectional-accounting, canonical-ledger, risk,
startup, runner, and market-data diagnostics into deterministic advisory
incidents with evidence, suspected cause, confidence, bounded repair guidance,
and a test plan that always retains the mandatory core invariant suite.
Configuration and architecture remain CI-observed rather than runtime-derived,
and that coverage split is explicit in the response.

The sentinel starts no worker and is outside the run-cycle and execution paths.
It performs no repair, persistence, state/canonical/accounting/history mutation,
halt clearing, GitHub issue/PR write, or automatic merge. A bounded collector
failure is reported as advisory WARN without affecting the application. The
runtime adapter also preserves the established provider-accounting rule that one
concurrent in-flight request is not a false incident when aggregate market-data
status passes. Future sentinel changes automatically select both sentinel
regression suites through Change Safety.

The first PR head `c85d81a6afe37a6867401973aa69e383f06bca28` was correctly
blocked because Architecture Debt detected a two-module import cycle. Nothing
merged. The revised implementation removed that cycle through an adapter-owned
installation-status record. Local validation passed 99 focused/core tests,
repository/Railway validation, and structural/ownership/configuration/debt checks
with zero new critical findings or warnings. All four required exact-head gates
passed on `bff6b8b34b48997240b182a82fe1d313a5034169`; PR #169 was
squash-merged as `6986f00fd2c38ab9be898eded5b5cb6e47904d84`.

Settled authoritative Splendid evidence on the exact merge proved:
- bootstrap ready/delegating and exact deployment commit `6986f00fd2c38ab9be898eded5b5cb6e47904d84`;
- sentinel `quiet/pass`, zero incidents, zero collector errors, valid positive
  valuation, clean accounting, valid ledger, ready startup, healthy runner/risk,
  and complete market-data accounting;
- self-check `pass` with 9 passed components, only performance evidence deferred,
  zero warnings/failures, and no next action;
- compact daily audit `pass` at 11/11;
- bidirectional accounting complete with zero coverage/economic issues and
  reconstructed cash/equity `13475.004291 / 13475.004291`;
- canonical ledger append-only/hash-valid at 55 rows / 9 current-v4 rows;
- v4 validation release intact with `validation_hold=false`;
- no active runner error, risk halt, or self-defense.

No strategy, signal, ranking, sizing, exposure, risk limit, accounting, canonical/
history, state/day-peak, live, ML, or order authority changed. Issue #96 is closed;
automated repair/self-healing remains disabled, and any future GitHub issue or
draft-PR output must remain advisory and auditable.

## 2026-09-03 Issue #170 — Performance Audit V2 Signal-ATR Integrity — COMPLETE

The continuous performance-evidence review found that Performance Audit V2
correctly queued entry signals at the session close and filled them at the next
session open, but derived the initial stop from the execution session's completed
ATR. That ATR includes the execution day's High/Low/Close, which is unavailable
at its opening print and therefore introduced forward-looking information into
the simulated stop path.

PR #171 binds ATR when the signal is queued and derives the next-open initial stop
only from that signal-time value. Missing or invalid signal ATR falls back to the
configured policy stop, and each simulated entry records both `signal_atr_pct`
and `initial_stop_pct` for evidence auditability. Three focused regressions prove
that execution-day range cannot widen the stop, signal-time ATR controls it, and
missing signal ATR fails closed. Change Safety now automatically runs both
performance-evidence integrity suites for changes to either audit lab.

Local exact-head Change Safety passed 69 selected core/integrity tests with zero
failures or new critical findings. All four required GitHub exact-head gates
passed on `f23631d2693696b9984dacecbaacfc27a4360557`; PR #171 was
squash-merged as `e7bdced96ac17b781b6c76df9c34ab159c5498ea`, and Issue #170
closed automatically.

Settled authoritative Splendid evidence on the exact merge proved:
- bootstrap ready/delegating and exact deployed commit `e7bdced96ac17b781b6c76df9c34ab159c5498ea`;
- sentinel `quiet/pass` with zero incidents and collection errors;
- self-check `pass` with 9 passed components, one deferred performance-evidence
  component, and no warning, failure, or next action;
- compact daily audit `pass` at 11/11;
- bidirectional accounting complete with zero coverage/economic issues and
  reconstructed cash/equity `13475.004291 / 13475.004291`;
- canonical ledger append-only/hash-valid at 55 rows / 9 current-v4 rows;
- v4 validation remains released with `validation_hold=false`;
- runner, market-data accounting, valuation, and risk remain healthy with no
  active error, halt, or self-defense.

No historical evidence was rewritten and no prior result is automatically
promoted. Future Performance Audit V2 runs will use the corrected signal-time ATR
semantics, and any performance change remains subject to the complete validation
and forward-shadow policy. No strategy, signal, ranking, sizing, exposure, risk
limit, canonical/accounting/history, state/day-peak, live, ML, or order authority
changed.

## 2026-09-03 09:33 CDT Morning Operational Audit — PASS

A fresh rerun of the existing read-only runtime-research snapshot against the fully settled authoritative Splendid deployment completed successfully after the morning market opened. The repository runtime code remains PR #171 / `e7bdced96ac17b781b6c76df9c34ab159c5498ea`; current `main` additionally contains documentation-only commit `c74386ab0e4776f0fe04136dbafc0177fd32a04d`.

Fresh evidence proves:
- application ready, bootstrap `ready`, phase `delegating`, and all `11/11` monitored endpoints reachable with no required classification failures;
- self-check and compact daily audit both `pass`;
- active epoch remains `stable-paper-v4-20260826-successor01` with governed validation released (`validation_hold=false`);
- persisted cash/equity approximately `11453.727291 / 13477.61`, with two open short positions: MU and STX; unrealized P/L approximately `+2.60` and realized-today `0.0`;
- bidirectional accounting coverage is complete with `coverage_issue_count=0`, `economic_issue_count=0`, reconstructed cash/equity approximately `11453.726919 / 13477.607359`, and reconstructed open positions exactly `MU` and `STX`;
- canonical execution ledger remains append-only/hash-valid at `57` total rows / `11` current-v4 rows, with zero parse/hash errors; the two new rows are the exact MU and STX short entries;
- independent Alpaca IEX snapshots around 09:33 CDT show MU around `931.96` with a roughly `930.94/932.19` quote and STX around `777.80` with a roughly `775/781` quote, confirming the paper marks/entries are market-plausible rather than catastrophic quote outliers;
- market-data accounting `pass` with `5650/5650` requests classified, zero in-flight/unclassified requests, and provider circuit closed;
- runner `pass`, enabled, no active error, latest successful automatic run `09:29:22 CDT`, latest completed cycle approximately `09:29:28 CDT`;
- fresh-day baseline `pass`: day start equity `13475.004291`, day peak equity approximately `13477.607362`, no halt, zero reported daily loss/drawdown at capture time, and self-defense inactive;
- system/runtime state presents no new canonical, accounting, market-data, runner, valuation, or risk-safety regression.

Issue #170 remains fixed/closed and its signal-time ATR research-evidence correction is deployed. No bug repair, state mutation, authority change, or user action was required by this audit. Continue normal scheduled audits and evidence-backed performance/shadow-AI work under the standing boundaries.

## 2026-09-04 Pre-Close Operational Audit — PAPER-ONLY Continuity Append

Append-only record for the pre-close operational audit captured around 2026-09-04 14:35–14:36 CDT. Continuity facts appended here (paper-only tooling changes visible in repository main):

- repository main current head: commit eb78ee88d3365bd8988addf0e967b6af48f83d46 (merged PR #178). PR #177 fixed the original protected-path contradiction; PR #178 replaced large-file reproduction with a bounded byte-preserving append mode. Both changes are paper-only continuity tooling.
- PR #178 exact-head Change Safety, Repository Safety and Performance Audit Validation, Architecture Debt Regression Gate, and full Refactor/Ownership/Configuration/State/Decision/Runtime/Startup/Research Audit (including exact Gunicorn startup smoke) all passed.
- Settled authoritative Splendid evidence (capture ~2026-09-04 14:35–14:36 CDT):
  - application ready, phase `delegating`, all 11/11 monitored endpoints reachable;
  - account cash/equity approximately 13412.285098 / 13412.29, no open positions; realized-today ≈ -29.94, unrealized 0;
  - canonical execution ledger append-only at 71 rows, hash chain valid, active epoch `stable-paper-v4-20260826-successor01`;
  - active bidirectional accounting coverage complete: coverage_issue_count=0, economic_issue_count=0, reconstructed cash/equity ≈ 13412.285089 and flat positions;
  - runner enabled with no active error; latest successful cycle ≈ 14:31:41 CDT;
  - provider accounting complete: 41,117 requests, 41,116 successes, 1 empty/failure, 0 timeouts, 0 unclassified, circuit closed;
  - risk not halted; intraday drawdown ≈ 0.243% and net daily loss ≈ 0.223%; the compact daily audit overall `FAIL` is solely the intentional final-30-minute self-defense entry block (this is not a loss/canonical/accounting/runtime failure);
  - fresh-day baseline `pass`; legacy v2 recovery diagnostic non-applicable under active v4 lineage;
  - recent morning positions GEV / NVDA / ORCL / OKTA / CRDO exited via `market_regime_protection` and are represented in canonical/state evidence; no canonical/state divergence observed.
- No strategy, signal, sizing, hard-risk, account-state, canonical-history, live-authority, or ML-authority change occurred.

After this append-only handoff PR is verified and merged, Issue #176 will be complete.

## 2026-09-08 Morning Audit

- repository main current head: commit 70aaaec992f0ca160ac603f8e70aabcc6614eef2
- fresh Splendid capture ~09:41 CDT — PASS:
  - cash 13412.285098055443, equity 13412.29, flat positions
  - canonical ledger chain valid: 71 rows / 25 current-v4 rows
  - coverage/economic issues: 0
  - market-data classified: 67855/67855
  - runner healthy; last successful automatic run 09:40:26 CDT
  - risk not halted (unhalted)
- Issue #181 (holiday-session defect) remains open because app.py market_clock still lacks exchange-holiday gating
- Fourth bounded repair was attempted twice; both repo-agent calls timed out at 180 seconds before any edits or PR, so no repository mutation occurred
- Next action: follow a safe repair path avoiding oversized repo-agent context, then apply a surgical holiday guard change with focused regressions, run all mandatory exact-head gates, and perform Splendid post-deploy validation

## 2026-09-08 Issue #193 — Isolated Performance Audit V2 Baseline — COMPLETE

Issue #181's holiday-session defect was subsequently repaired and closed by PR
#189 before this performance stage began. Fresh repository and authoritative
runtime inspection then confirmed that Performance Audit V2 had never run and
that the existing async launcher was intentionally not registered because it
would execute heavy research inside the production Splendid process.

PR #194 added a standalone research-process adapter with atomic JSON state,
durable core and per-ablation checkpoints, explicit resume, bounded inputs, and
no Flask, paper-runner, broker, production-state, or order surface. It also added
a concurrency-guarded GitHub Actions workflow and focused isolation, resume, and
fail-closed regressions to mandatory Change Safety selection. All four exact-head
gates passed on `4b7dc7e4ec4b2542c12e2fb8ac516425d657e5fc`; the PR was
squash-merged as `0bcf724e51b4ded3e0f58896ac2cef1e2a189df3`.

PR #195 added a narrowly scoped, repository-tracked request that launches one
isolated research job only when that request changes on `main`. Request fields
are validated before use, fixed concurrency prevents overlapping duplicate jobs,
and manual dispatch/resume remains available. All four exact-head gates passed
on `6a3b87cf6da73884284611418233cb9194d8d6e8`; the PR was squash-merged
as `a91250d8d749fa150d8d6a05e0c2a9786159f201`.

Isolated workflow run `34288938589` completed successfully and produced artifact
`performance-audit-v2-evidence` with digest
`sha256:a3c6ee812672c142bf3f00eb1083f7b725eb4404f824e18a6f332b1a8142bb3a`.
The result is bound to source commit `a91250d8d749fa150d8d6a05e0c2a9786159f201`
and covers 1,254 sessions from 2021-09-09 through 2026-09-08, all 45 requested
symbols, 15 rolling test folds per profile, 8 bps modeled transaction cost, and
18 one-variable ablations. Signal-time ATR integrity from Issue #170 remains in
force.

Material baseline results:
- current-policy proxy: +67.52% total return, 10.92% CAGR, 21.13% maximum
  drawdown, 0.671 Sharpe, 467 trades, and 25.44% average exposure;
- SPY buy-and-hold: +82.53%, 12.85% CAGR, 24.50% maximum drawdown, and 0.789
  Sharpe;
- permissive profile: +249.55% with 31.10% maximum drawdown, but -49.82% in
  the defensive regime with 52.72% regime drawdown;
- adaptive profile: +74.37% with 20.33% maximum drawdown and 0.643 Sharpe,
  including a -16.66% worst rolling test fold and -34.38% defensive-regime
  return;
- the highest full-sample ablation objective was `max_positions_2`, at +63.46%
  return, 13.46% maximum drawdown, 0.756 Sharpe, and 441 trades. This is an
  adaptive research-proxy result, not authority to alter the runtime policy.

No candidate was promoted. The baseline exposes only one cost assumption and
does not yet report turnover, gross traded notional, contribution concentration,
capacity/liquidity stress, or delayed-execution sensitivity. Issue #196 tracks
those required evidence-integrity additions and a new versioned baseline before
one candidate may be selected for separate forward shadow evaluation.

Fresh settled Splendid evidence after both merges remained clean: application
ready/delegating with 11/11 endpoints reachable; self-check and compact daily
audit pass; cash/equity approximately `13412.285098 / 13412.29`, flat positions;
bidirectional accounting coverage complete with zero coverage/economic issues;
canonical ledger append-only/hash-valid at 71 rows / 25 current-v4 rows; v4
validation released; runner, market-data accounting, valuation, and risk healthy
with no active error, halt, or self-defense. V2 remains disabled/not-run inside
Splendid, as required; its completed evidence exists only in the isolated
research artifact.

No strategy, signal, ranking, selection, sizing, exposure, stop, exit, hard-risk
limit, canonical/accounting/history, state/day-peak, live, ML, AI, or order
authority changed. Issue #193 is closed; Issue #196 is the active bounded
performance-research item.

## 2026-09-08 Issue #198 — V2 Per-Symbol ATR Binding — COMPLETE

Post-baseline code review found that `_simulate_next_open()` queued each selected
candidate with `signal_atr_pct` from the final universe-scan row rather than the
selected candidate's own row. The first Issue #193 artifact remains immutable,
but its results are quarantined from candidate selection because per-symbol stop
distances were therefore not trustworthy.

PR #199 changed only that binding, added a two-symbol regression proving distinct
signal ATR values survive ranking and next-open stop construction, and advanced
the bounded isolated-research request. All four required exact-head gates passed
on `bb5d0181d5af152e246fe34399f827cf19c5294a`; the PR was squash-merged as
`0d38d4590cfee0e16bd15acd031991e053322bc6`. Post-merge main gates also passed.

Isolated workflow run `34290415322` completed successfully and produced corrected
artifact `performance-audit-v2-evidence` (`10081194751`) with digest
`sha256:4333b2783d3348d4cb093080aa466ccd56f40f836a75704b044d6c1606e179ef`.
It is bound to the merge commit and covers the same 1,254 sessions, 2021-09-09
through 2026-09-08, and all 45 requested symbols with no provider errors.

The correction materially changed the research conclusions:
- current-policy proxy: +65.03% total return, 10.59% CAGR, 25.40% maximum
  drawdown, 0.618 Sharpe, and 479 trades; rolling out-of-sample return +146.00%,
  OOS Sharpe 1.288, and 73.33% positive folds;
- adaptive-balanced: +95.90% total return, 14.47% CAGR, 25.49% maximum drawdown,
  0.726 Sharpe, and 650 trades; rolling OOS return +213.91%, OOS Sharpe 1.399,
  and 73.33% positive folds;
- balanced-static: +194.58% total return, 24.25% CAGR, 25.35% maximum drawdown,
  0.955 Sharpe, and 773 trades;
- permissive: +319.71% total return, 33.41% CAGR, 31.56% maximum drawdown,
  1.086 Sharpe, and 1,160 trades.

The best full-sample one-variable ablation changed from `max_positions_2` to
`hold_10d`: +136.28% total return, 20.89% maximum drawdown, 0.887 Sharpe,
626 trades, and 31.22% average exposure. This is not a promotion decision.
Issue #196 still requires multi-cost/slippage, turnover and traded-notional,
concentration, capacity/liquidity, and delayed-execution evidence before a single
candidate can advance to forward shadow testing.

Fresh settled Splendid evidence after deployment remains clean: ready/delegating,
11/11 endpoints reachable, self-check pass, daily audit pass, flat account at
approximately `13412.285098 / 13412.29` cash/equity, zero accounting coverage or
economic issues, 71-row hash-valid canonical ledger, released v4 validation,
healthy runner and market data, and no halt or self-defense. Production V2 remains
disabled/not-run as required; only the isolated artifact holds this research.

No production strategy, signal, selection, sizing, exposure, stop, exit, risk
limit, canonical/accounting/history, state/day-peak, live, AI/ML, broker, or order
authority changed. Issue #198 is closed; Issue #196 remains the active performance
evidence-integrity stage.

## 2026-09-08 Issue #196 — V2 Validation Evidence and Candidate Selection — COMPLETE

PR #201 added the previously missing offline validation evidence: per-side cost
sensitivity at 4/8/15/25 bps, one/two/three-session delayed-open execution,
turnover and gross traded notional, signal-time 20-session average-dollar-volume
capacity stress, symbol and sector-group contribution concentration, and a
fail-closed evidence-completeness verdict. It also rejects stale-engine resumable
checkpoints and makes the focused Issue #196 suite mandatory in Change Safety.
The work has no broker, order, paper-runner, production-worker, state, or trading
authority. All four exact-head gates passed on
`258f8dab5e65627ebeef13861afaa301c17442a1`; PR #201 was squash-merged as
`8df2deb420df58e505408f45942b89ca4b01b7f1`.

Isolated workflow run `34309177709` completed successfully and produced artifact
`performance-audit-v2-evidence` (`10087800214`), locally verified as
`sha256:0f354314f1fde9456ce98be79c3c0e79dbc8f45c97d1b2f6073599e32ec5a795`.
It is bound to the merge commit and covers all 45 requested symbols and 1,254
sessions from 2021-09-09 through 2026-09-08. The evidence verdict is complete,
its missing list is empty, and automatic promotion remains false.

The adaptive baseline remains +95.89% total return, 14.47% CAGR, 25.49% maximum
drawdown, 0.726 Sharpe, and 650 trades. Its modeled 8-bps-per-side fees are
`$1,707.16` and annualized turnover is `35.318x`. The highest-value one-variable
candidate remains `hold_10d`: +136.28% return, 18.86% CAGR, 20.89% maximum
drawdown, 0.887 Sharpe, 626 trades, `$1,761.19` modeled fees, and `34.191x`
annualized turnover.

The candidate remains profitable under the bounded stresses: at 25 bps per side
it reports +78.21% return, 12.31% CAGR, 22.45% maximum drawdown, and 0.630
Sharpe; two- and three-session delayed execution report +231.55% and +158.29%
respectively. At `$10,000`, no entry exceeds the 1% ADV participation limit.
The worst historical entry estimates capacity near `$38,384.59` before crossing
that limit; three of 626 entries exceed it at `$100,000` and 30 at `$1,000,000`.

Concentration is material and prevents casual promotion: MU contributes 19.55%
of absolute symbol P&L; semiconductors contribute 37.58% of absolute sector-group
P&L; semiconductors plus crypto equities contribute 61.82%. `hold_10d` is selected
only as the next research candidate. Issue #202 owns candidate-specific rolling
walk-forward/untouched-holdout, calendar, regime, concentration/capacity, and
forward-shadow exit-counterfactual validation. No runtime hold period changed.

Fresh settled Splendid evidence after deployment passes: ready/delegating,
self-check and daily audit pass, flat cash/equity approximately
`13412.285098 / 13412.29`, zero accounting coverage/economic issues, 71-row
hash-valid canonical ledger, released v4 validation, healthy runner/market data/
risk, and no halt or self-defense. Production V2 remains disabled/not-run.

No production strategy, signal, ranking, selection, sizing, exposure, stop, exit,
hard-risk limit, canonical/accounting/history, state/day-peak, live, AI/ML,
broker, or order authority changed. Issue #196 is complete; Issue #202 is the
active bounded performance-validation stage.

## 2026-09-08 Issue #202 Stage 1 — Candidate-Specific Historical Validation — COMPLETE

PR #204 added dedicated historical validation for the selected `hold_10d`
candidate: fixed-policy rolling walk-forward, calendar-year and regime reports,
plus its existing cost/delay, turnover, capacity, and concentration diagnostics.
The evidence explicitly records that the candidate was selected after inspecting
the full history, so there is no untouched post-selection holdout. Forward shadow
confirmation remains mandatory and automatic promotion remains impossible. Two
focused regressions were added to the mandatory performance-evidence suite.

All four exact-head gates passed on
`afa885a11a31ae4625a9025804a9f8e06a9d95a0`; PR #204 was squash-merged as
`99299c0b00f6baba2a5d0d2b5a06a0d6073e3a47`. Isolated workflow run
`34310508489` completed successfully and produced artifact
`performance-audit-v2-evidence` (`10088262578`), locally verified as
`sha256:b48f8a8983065154186510c2a1f7243cafc5888c2358b96ed4cf75b50229cbc6`.
It covers all 45 requested symbols and 1,254 sessions from 2021-09-09 through
2026-09-08 with a complete candidate-historical-validation verdict and empty
missing list.

The candidate's full-sample result remains +136.28% total return, 18.86% CAGR,
20.89% maximum drawdown, 0.887 Sharpe, and 626 trades. Its fixed-policy rolling
walk-forward report formally passes: 15 folds, 10 positive folds (66.67%),
+236.32% combined OOS return, 1.486 OOS Sharpe, 23.20% combined OOS drawdown,
and 16.20% worst-fold drawdown. Calendar results are negative in partial 2021
and 2022, then positive in 2023-2026.

Regime weakness remains material: constructive -4.87%, defensive -35.13%, and
neutral -24.29%, versus risk-off +2.67%, risk-on +233.05%, and strong-risk-on
+47.90%. This reinforces the need for representative forward evidence and bars
any direct promotion from the historical result.

Fresh settled Splendid evidence after deployment passes: ready/delegating,
self-check and daily audit pass, flat cash/equity approximately
`13412.285098 / 13412.29`, zero accounting coverage/economic issues, 71-row
hash-valid canonical ledger, released v4 validation, healthy runner/market data/
risk, and no halt or self-defense. Production V2 remains disabled/not-run.

No production strategy, signal, ranking, selection, sizing, exposure, stop, exit,
hold period, hard-risk limit, canonical/accounting/history, state/day-peak, live,
AI/ML, broker, or order authority changed. Issue #202 remains open for Stage 2:
a read-only forward-shadow exit comparator with predeclared promotion criteria.

## 2026-09-09 Issue #202 Stage 2 — Frozen Forward-Shadow Comparator — ACTIVE

PR #206 added the isolated forward-shadow comparator for the already-selected
`hold_10d` candidate. The candidate, observation boundary, costs, matching rules,
and all acceptance criteria were frozen before any forward observation could
influence them. All four required exact-head gates passed on
`207f40278ac14960c7252e9af7205c3e2a223a28`; PR #206 was squash-merged as
`7c79bbf15e6d7a2b7de15919b101caf8a0a24ccc`.

The frozen contract requires at least 100 exact matched completed lifecycles, 30
genuine exit divergences, 60 forward sessions across three calendar months, 20
neutral entries, 20 defensive/risk-off entries, at least 60% exact pairing
coverage, no symbol above 25%, positive mean net delta at 8 bps per side,
nonnegative mean net delta at 25 bps, and nonnegative neutral and
defensive/risk-off deltas. Malformed, ambiguous, contradictory, overlapping, or
concentrated evidence fails closed. Automatic promotion is impossible.

The comparator fully recomputes evidence from preserved V2 simulation rows. It
has no production import, worker, provider call, state/file write, broker/order
path, exit blocker, risk/strategy authority, AI/ML authority, or automatic
promotion path. The production holding period remains unchanged.

Settled authoritative Splendid acceptance on the merge commit passes: sentinel
`quiet/pass` with zero incidents or collection errors; self-check and daily audit
pass; the account is flat at approximately `13412.285098 / 13412.29`
cash/equity; accounting has zero coverage/economic issues; the canonical ledger
is append-only and hash-valid at 71 rows / 25 current-v4 rows; v4 validation is
released; startup, runner, market data, valuation, and risk are healthy with no
halt or active runner error.

The engine-version change correctly invalidated stale persisted V2 results on
Splendid, whose read-only status is now `not_run`. Do not use the production web
route to rebuild them. The next bounded step is a fresh five-year, 45-symbol
isolated workflow run, then collection of forward observations under the frozen
contract. Until the sample, duration, regime, coverage, concentration, and
economic gates all pass, Issue #202 remains open and the candidate remains
research-only.

## 2026-09-09 Issue #208 — Isolated Frozen-Candidate Binding — CLOSED

The first Stage 2 isolated artifact (workflow `34331189684`, artifact
`10095961318`, digest
`sha256:968a75a9fb3cc1f50d157f03d32736304f12f3fa284118b5f7afcdb2afa0a137`)
correctly started at zero post-freeze observations, but inspection found that the
resumable runner still passed the dynamically top-ranked ablation map into the
candidate validator. The current ranking happened to select `hold_10d`, so its
numbers were unchanged, but a future ranking change could have mislabeled a
different policy as the frozen candidate. The artifact is preserved but
quarantined from forward eligibility.

PR #209 separated dynamic ranking from frozen selection. The resumable/offline
path now always retrieves `hold_shadow.CANDIDATE_ID`, passes that exact policy
map and an explicit adaptive-baseline simulation to candidate validation, emits
explicit frozen-selection fields plus backward-compatible aliases, and fails
closed if the frozen map is absent. Focused regressions prove that a different
dynamic winner cannot alter the selected candidate.

All four required exact-head gates passed on
`74ce0d63230d032fd3e8433f684aae5ad2684b5b`; PR #209 was squash-merged as
`5e7f8bdb7901985dbb4c62d38cc139eb353bda41`. Settled Splendid acceptance on
the repair commit passes: sentinel `quiet/pass`, zero incidents or collection
errors, self-check pass, daily audit 11/11, zero accounting issues, 71-row
hash-valid ledger / 25 current-v4 rows, released v4 validation, healthy runner,
market data, valuation, and risk, and no halt. V2 correctly reports `not_run`
under engine version `performance-audit-lab-v2-2026-09-09-v7-frozen-candidate-binding`.

Replacement isolated workflow `34333382201` completed successfully on main
`8636a918e7871b84f5265f13a63ef6f315e820bf`. Artifact `10096867856`, digest
`sha256:a2be1b42f79f261d2de0d6920a2a2aebaced700e90a95db5ad5337321ed56c93`,
is bound to the corrected v7 engine, loads 45/45 symbols with no provider errors,
and explicitly reports `current_full_sample_best_variant=hold_10d`,
`selected_candidate=hold_10d`, `candidate_id=hold_10d`, frozen date
`2026-09-09`, and identical selected/compatibility validation payloads. The
execution boundary confirms isolated process, no production web worker or paper
runner, no broker access, and no order authority.

The corrected forward report is clean and `collecting`: zero exact matched
completed lifecycles, zero exit divergences, zero available post-freeze sessions,
no integrity errors, all criteria not yet met, and automatic promotion false.
This is the expected initial state before the first post-freeze market session;
do not fabricate or backfill observations from pre-freeze history.

No production holding period, exit, signal, sizing, risk, state, canonical
history, broker, live, AI/ML, or order authority changed. Issue #208 is closed;
Issue #202 remains open while genuine forward observations accumulate.

## 2026-09-09 Issues #212/#214 — Runner-Liveness Observability Repair — COMPLETE

Intraday read-only checks demonstrated that compact self-check and daily audit
could trust persisted `thread_started=true` after automatic-attempt telemetry
became stale. PR #213 made both surfaces fail closed after the configured
freshness window and added them to the mandatory Change Safety regression
selection. All four exact-head gates passed; it was squash-merged as
`7eeaa3208b5297216a5f98c917bc4324aa1aa489`.

Settled validation then showed a distinct telemetry path: the canonical cycle
completion contract continued recording healthy automatic completions while the
older attempt/run fields lagged. PRs #215 and #216 made the newest causally
automatic attempt, run, success, skip, or cycle-completion timestamp the bounded
liveness evidence, while retaining the stale/no-evidence failure. Focused
regressions cover both read-only audit surfaces. Every required exact-head gate
passed on both repairs; the final merge is
`eeedc4655e780a438704b88e4ea8fea5944427e7`.

Settled Splendid acceptance on the final commit passes: sentinel `quiet/pass`
with zero incidents or collection errors; self-check `pass` with
`liveness_evidence=cycle_completion`; daily audit 11/11; a fresh completed
automatic cycle; zero accounting coverage/economic issues; 71-row hash-valid
canonical ledger / 25 current-v4 rows; released v4 validation; healthy startup,
market data, valuation, and risk; and no halt or self-defense.

The frozen `hold_10d` forward-shadow program remains research-only and unchanged.
AI review remains disabled with zero observations. No strategy, signal, ranking,
selection, sizing, exposure, stop, exit, hold period, hard-risk limit,
canonical/accounting/history, state/day-peak, broker, live, AI/ML, or order
authority changed.

## 2026-09-09 Issue #202 Stage 2 — First Forward Session Captured

After the first complete post-freeze market session, PR #218 advanced only the
isolated resumable request from verified workflow \`34333382201\`. Its exact-head
Change Safety gate passed and it was squash-merged as
\`545cb7d137adbecb357756461ace40d28fef2958\`. No duplicate research job was
active and production V2 remained disabled/not-run.

Isolated workflow \`34406640570\` completed successfully. Artifact
\`performance-audit-v2-evidence\` (\`10125603352\`), digest
\`sha256:72444be86f5199be94004819793f3fa8d972e36d047ff567b68953722e2debb7\`,
is bound to that main commit and preserves the isolated boundary: no production
web worker, paper runner, broker access, or order authority.

The frozen \`hold_10d\` report now records one available forward session
(\`2026-09-09\`), zero exact matched completed lifecycles, zero exit divergences,
and no integrity errors. This is expected before any frozen-policy lifecycle can
complete. Status remains \`collecting\`; every sample, duration, regime, pairing,
concentration, cost, and stress promotion gate remains unsatisfied, and automatic
promotion remains disabled.

Settled Splendid acceptance on the request merge passes: sentinel \`quiet/pass\`,
self-check pass, daily audit 11/11, healthy automatic after-hours skip evidence,
zero accounting issues, 71-row hash-valid canonical ledger / 25 current-v4 rows,
released v4 validation, healthy market data and risk, and no halt or self-defense.
No production trading behavior or authority changed.

## 2026-09-10 Issue #220 — Bounded OpenAI Shadow Transport — IN PROGRESS

The user reported creating a dedicated restricted OpenAI API key, adding it to
Railway as `SHADOW_AI_OPENAI_API_KEY`, and completing the resulting deployment.
The secret value was not retrieved, logged, committed, or otherwise exposed.
Key presence alone remains inert because `SHADOW_AI_ENABLED` defaults false.

Branch `feat/issue-220-openai-shadow-transport` adds a standard-library OpenAI
Responses transport fixed to `gpt-5.6-terra`, strict structured output, no
tools, `store=false`, bounded input/output, 20-second maximum timeout, two
attempts, one request per cycle, 25 requests per UTC day, $0.50 per UTC day,
and $10 per UTC month. The dollar checks reserve the maximum accepted request
cost before network access and use the restart-durable evidence store for
day/month usage. Missing or corrupt budget evidence, invalid provider/model
configuration, missing credentials, transport failures, malformed output, and
identity/schema failures all stay unavailable or disabled without blocking the
paper runner. Provider status exposes readiness and usage but never the secret.

Focused transport, reviewer, observability, runtime-ordering, and complete
shadow-AI regressions pass locally. No live request has been made and the
reviewer is not yet enabled. Before any merge or activation, inspect the exact
diff and require every exact-head repository gate. After merge, first accept the
disabled deployment on Splendid; activation is a separate bounded Railway
configuration step and remains shadow-only. Issue #202 performance evidence is
independent and unchanged.

## 2026-09-10 Issue #220 — Bounded OpenAI Shadow Transport — COMPLETE

PR #221 passed all four mandatory exact-head workflows and was squash-merged as
`6184302dc3f227014c8032268e1445346c0d5289`. Settled Splendid evidence confirms
the bounded OpenAI reviewer is enabled and healthy in shadow-only, rules-only
mode with model `gpt-5.6-terra`, no tools, no execution wait, no order authority,
and exact accepted-request cost coverage. At the 13:05 CDT audit it had 13
accepted observations, zero unavailable/fallback observations, and $0.061658 in
exact covered cost against the 25-request/$0.50 daily and $10 monthly caps. The
dedicated secret value was never retrieved or exposed.

Issue #202 remains independent: production V2 is disabled/not-run and the frozen
`hold_10d` candidate remains research-only with one forward session and zero
matched completed lifecycles or divergences.

## 2026-09-10 Issue #222 — Canonical/State Execution Divergence — ACTIVE

Intraday evidence demonstrated that the valid GEV short entry
`9cad03cbec994e29a9b65293d573f54b` (1.091006 shares at 920.93, recorded 11:25
CDT) was durably appended to the hash-valid canonical ledger and immediately
projected to state, but a later stale state replacement removed it without a
canonical exit. The immutable ledger and trade journal preserve the row. State
and its derived accounting remained one current-v4 execution behind, while the
existing ledger-chain, accounting, self-check, daily-audit, and sentinel checks
incorrectly passed. No historical file was altered or repaired.

The bounded prospective repair makes composition-guard telemetry use the
transaction manager, serializes all transactional read/modify/write work behind
the canonical cycle mutation lock, and blocks any same-epoch save or transaction
that would remove an already persisted execution ID. Canonical ledger status now
checks bidirectional current-epoch execution-ID parity, and a mismatch fails the
routine self-check and daily audit and raises a critical sentinel incident. Tests
cover stale-save rejection, append and successor-epoch compatibility,
transaction/cycle serialization, non-destructive telemetry persistence, and
audit/sentinel propagation. Historical reconciliation remains explicitly out of
scope and may occur only through a separate exact-evidence successor process
with validation hold; do not rewrite the canonical ledger or silently backfill
state.

PR #223 passed all five exact-head workflows (Change Safety including Gunicorn,
Repository Safety and Performance, Architecture Debt, System Sentinel Shadow,
and the full Refactor/Ownership/Configuration/State/Decision/Runtime/Startup/
Research audit) on `153b1bc8d4f4222419d708eceae7f58913a08ba4` and was squash-merged as
`aa7b100355be218243feab3056a9e8a22b3af143`.

Settled Splendid acceptance correctly failed closed and exposed that the scope
is larger than the first GEV row: the 78-row hash-valid ledger has 32
current-v4 execution IDs while state has 28. Missing state IDs are the original
GEV entry plus `9554247470c54fe9a00598da6a346f46`,
`96cdc732bf6b475098a9b6887ac76fa7`, and
`c90260025d4b4eed8b3a0029e0267b5f`. Self-check is `fail` with only
`canonical_state_parity`; daily audit is `fail` with critical successor-only
next action; and sentinel reports one critical execution-projection incident.
The automatic runner is otherwise fresh, the ledger chain remains valid, and
no evidence was changed. Because diagnostics alone did not stop new paper
entries, the bounded follow-up latches and persists a risk halt during canonical
ledger startup whenever current-epoch parity is broken, without overwriting an
existing halt reason or changing any execution/history evidence. Issue #222
remains open until that halt containment is deployed and accepted.

## 2026-09-10 Issue #222 — Prospective Halt Containment — MERGED / RUNTIME ACCEPTANCE PENDING

PR #224 added the bounded fail-closed containment for the demonstrated
canonical/state execution divergence. On current main it was squash-merged at
exact head as `4889789643af6b82ec3316c171929fe01be1844e`. The repair latches and
persists a paper risk halt during canonical-ledger startup when current-epoch
canonical/state execution-ID parity is false, preserves any existing halt
reason, and does not rewrite canonical rows, state/history, accounting,
day-peak, recovery evidence, strategy, thresholds, hard-risk limits, live,
AI/ML, broker, or order authority.

All post-merge repository and deployment contexts are green: Change Safety,
Repository Safety and Performance, Architecture Debt, the full
Refactor/Ownership/Configuration/State/Decision/Runtime/Startup/Research audit,
and both Railway deployment checks. These checks establish that the intended
containment is built and deployed, but they are not a substitute for the
settled authoritative runtime endpoints.

The current execution environment could not reach the authoritative Splendid
endpoint (browser returned `ERR_BLOCKED_BY_CLIENT`), so no live sentinel,
self-check, daily-audit, accounting, ledger, runner, market-data, or risk result
was inferred and no halt was cleared. Issue #222 remains open pending a fresh
authoritative post-deploy capture and any separately governed successor
reconciliation of the four already-missing current-v4 state IDs. The immutable
ledger/history evidence remains untouched.

Issue #202 and the frozen `hold_10d` forward-shadow program remain unchanged
and research-only; no performance candidate was adjusted or promoted while this
correctness containment awaits settled runtime acceptance.

## 2026-09-12 Issue #222 — Cross-Day Integrity-Halt Reset — FIX IN VALIDATION

Fresh authoritative Splendid evidence on current main `10b136ab5cf29fd0880e9c73ea337f83004de3f4`
shows the hash-valid canonical ledger at 87 rows / 41 current-v4 execution IDs
while state contains 37 current-v4 IDs. The same four execution IDs documented
above remain absent from state, so canonical/state projection parity is still
false and the ledger correctly reports that it is not authoritative for new
executions. Despite that unresolved critical condition, the current risk state
is unhalted with no self-defense active.

The demonstrated cause is lifecycle ordering, not new ledger corruption. PR
#224 latches the parity halt during canonical-ledger startup, but the ordinary
new-trading-day reset subsequently replaces the risk-control dictionary with a
fresh default and discards the parity marker, halt flag, reason, timestamp, and
missing-ID evidence. The existing prospective save/transaction guards remain
installed; the missing historical state projections are unchanged.

Branch `fix/issue-222-runtime-parity-halt` makes the fresh-day baseline guard
carry only the canonical/state projection-divergence halt and its evidence into
the new day's otherwise normal risk-metric reset. Ordinary daily-loss halts
continue to reset normally. It does not clear a halt, change thresholds,
strategy, sizing, accounting, canonical rows, state/history, recovery evidence,
live or AI/ML authority, or place orders. Focused regressions cover both legacy
`get_risk_controls` and valuation-driven `update_daily_risk_controls` reset
paths; the focused and affected invariant set passes 144 tests. Exact-head CI
and settled Splendid deployment acceptance remain required before this stage is
complete. Issue #202 remains frozen while Issue #222 is active.

## 2026-09-12 Issue #222 — Cross-Day Integrity-Halt Reset — COMPLETE

PR #226 passed all five exact-head workflows (Change Safety including exact
Gunicorn smoke, Repository Safety and Performance, Architecture Debt, Fresh Day
Compact Check, and the full Refactor/Ownership/Configuration/State/Decision/
Runtime/Startup/Research audit) on `cdcb6b05118efd539741fa936e969e5007df8636`
and was squash-merged as `18680cd26448bf60387d56aeb4d738661d090995`.
Both Railway deployment contexts and all post-merge repository contexts passed.

Settled authoritative Splendid acceptance is bound to the merge commit. Startup
is ready; the 87-row ledger remains hash-chain valid; current-v4 parity remains
correctly false at 41 canonical versus 37 state execution IDs; and the same four
missing IDs remain visible. The intended containment is now active and persisted:
paper risk is halted for `canonical execution/state projection divergence`, the
ledger is not authoritative for new executions, and sentinel reports the single
critical execution-projection incident. Accounting reconstruction remains clean
with zero coverage or economic issues, valuation is eligible, the runner has no
active error, and market-data request accounting is complete with no circuit
open. No canonical row, state/history, accounting, recovery record, threshold,
strategy, sizing, live/AI authority, or order was changed.

Issue #222 remains open for the separately governed successor reconciliation of
the four pre-existing missing state projections; the halt must not be manually
cleared. Issue #202 and all performance promotion remain frozen until parity is
resolved and post-reconciliation forward/runtime acceptance passes.

## 2026-09-12 Issue #222 — Successor Reconciliation Evidence — IN VALIDATION

The cross-day halt is now accepted, so the next bounded stage is collecting the
exact immutable signatures needed to design the four-row successor
reconciliation without guessing or exposing a state-write control. Branch
`fix/issue-222-reconciliation-evidence` adds the already-detected missing
current-epoch rows to the existing read-only canonical-ledger status, capped at
the same ten-row diagnostic boundary and limited to execution identity, chain
hashes, epoch/version, timestamp, action, symbol, side, price, and quantity.

This stage is observability only: it does not repair state, rewrite canonical
history, clear the active parity halt, call the broker, place orders, or change
strategy, sizing, thresholds, live, or AI/ML authority. After exact-head gates
and deployment acceptance, use the four exact event hashes and lifecycle fields
to define a separately tested, archival, restart-safe successor reconciliation.
Issue #202 remains frozen.


## 2026-09-14 Issue #222 evidence and Issue #229 accounting classification — IN VALIDATION

PR #228 passed all four exact-head repository workflows at
`741216d6b3840222f5d2c711728ecc7c30560fc7`, including the exact Gunicorn smoke,
and squash-merged as `97e1903c4f1e60335a751c43c37dd2f09ad16966`.
Settled authoritative Splendid acceptance is bound to that merge: startup is
ready/delegating on the exact commit; the canonical ledger remains chain-valid
with 87 rows; the active epoch remains 41 canonical rows versus 37 state rows;
and the same four missing entry projections are now exposed with their exact
immutable event hashes and lifecycle fields. The existing parity halt remains
active and persisted. No canonical, state, accounting, history, day-peak, or
recovery evidence was changed.

The same settled capture demonstrated a separate read-only classification
defect: deterministic accounting and aggregate state agree on the open ORCL
short (`13.654189` reconstructed versus `13.65` aggregate unrealized P/L), but
accounting integrity warns because the minimal canonical position row omits the
optional per-position P/L cache. Issue #229 and branch
`fix/issue-229-optional-unrealized-reporting` treat an absent cache as absent,
continue checking it when present, add an aggregate P/L comparison, and add
focused regressions. This change cannot repair state, clear the Issue #222 halt,
or change strategy, risk, sizing, execution, live, or AI/ML authority. Issue
#202 remains frozen; no duplicate research run was launched.

## 2026-09-14 Issue #229 complete and Issue #231 sentinel classification — IN VALIDATION

PR #230 passed all four exact-head workflows on
`621a00dc7d4e1008ba2a3a5647983bc8c5d8ebbc`, including Change Safety and exact
Gunicorn smoke, and squash-merged as
`f6a801af373ce5258b332d9456bbe27f1818bb1c`. Settled Splendid acceptance on that
exact deployment proves accounting integrity `ok/pass`, complete coverage, zero
discrepancies, and no automatic repair. The active ORCL short subsequently
closed through the rules-owned lifecycle; ledger/state counts advanced together
from 41/37 to 42/38 and the same four historical missing projections remain.
Issue #222's parity halt remains active and persisted; no halt or history was
cleared or rewritten.

The settled capture also demonstrated Issue #231: daily market-data accounting
can pass with the one request that its snapshot contract permits to be in
flight, but sentinel normalizes the gap to zero without normalizing the related
completeness flag, producing a contradictory high-severity incident. Branch
`fix/issue-231-sentinel-inflight-classification` makes those two sentinel-only
fields consistent while retaining the observed gap and continuing to fail on a
gap above one or a provider failure. This is read-only classification only and
does not change provider, execution, state, accounting, risk, strategy, sizing,
live, or AI/ML behavior. Issue #202 remains frozen and no research job was
launched.

## 2026-09-14 Issues #229 and #231 — COMPLETE

PR #230 passed all four exact-head workflows, including exact Gunicorn smoke,
on `621a00dc7d4e1008ba2a3a5647983bc8c5d8ebbc` and squash-merged as
`f6a801af373ce5258b332d9456bbe27f1818bb1c`. Settled Splendid acceptance proved
accounting integrity `ok/pass`, complete coverage, zero discrepancies, and no
automatic repair. PR #232 then passed the same four mandatory exact-head gates
on `31d89434ae037e272d3326519ef5c48c4f4d53ef` and squash-merged as
`0003ad17956225e05b2175e7b36f24e5d3d6d95c`.

Settled acceptance on the exact final deployment is ready/delegating. Sentinel
now reports only the genuine Issue #222 execution-projection incident; with one
provider request concurrently in flight it retains observed gap `1`, normalizes
the permitted sentinel gap to `0`, and reports snapshot completeness without a
false market-data incident. Accounting is `ok/pass` with 38 parsed state rows,
complete coverage, zero economic/coverage issues, zero discrepancies, and a
flat book. The canonical ledger is hash-chain valid at 88 rows / 42 current-epoch
rows versus 38 state rows; the exact same four historical projections remain
missing and the parity halt remains active and persisted. The runner has no
active error and provider status passes.

The rules-owned ORCL short completed a trailing-stop exit during the validation
window for `4.383375 @ 142.275`, recording execution
`a28005eb52b34e31a431b446ea68f0c7` and state/canonical counts advanced together.
No new entry was admitted through the halt. Shadow AI remains observer-only and
healthy with 91 durable integrity-valid records, 51 join-eligible results,
43.956% unavailable, exact cumulative cost `$0.238310`, and no promotion
authority. Production Performance Audit V2 remains disabled/not-run; the frozen
Issue #202 artifact remains one forward session with zero matched completed
lifecycles and zero divergences, so all promotion gates remain inconclusive.
No duplicate research job was launched and no canonical/state/history/day-peak/
recovery evidence or trading authority was changed. The next correctness action
remains a separately governed, archival, exact-signature successor
reconciliation for Issue #222; do not clear the halt manually.


## 2026-09-14 Issue #222 — Reconciliation authority boundary

Read-only forensic review confirms the four absent state projections are a
contiguous canonical-ledger entry chain: GEV event
`1504ba26dd40438328b463af2bda4eb7d5394234d8d9bf50acf37883209450ae`,
SPCX events `82d2b757418690153b38e66b9e447132666401daf0a85c932ffc0f4b3795fcf2`
and `4bfc5ba82b6dd95bbc99952dbfce446cd29336ff82759458279627768c6ae598`,
and ACHR event
`313543e183e5a7368e57fd7d7d50a7eb45f19b4db30e2d14375109199caf0949`.
Their exact entry notionals are approximately $1,004.740501,
$1,004.740497, $1,004.740497, and $1,004.740508, respectively
($4,018.962003 total). They have no matching state-projected lifecycle, while
subsequent canonical/state executions continued and the current state book is
flat.

This makes the next step an economically material successor-state decision,
not a routine observability fix: blindly replaying the four entries would
resurrect three short symbols/four lots and reserve roughly $4,019 of capital;
ignoring their later lifecycle would also leave the successor accounting open.
The existing Issue #172 recovery is intentionally unusable for this shape and,
when its exact preflight matches, auto-applies from the startup bridge. Therefore
no Issue #222 recovery module may be registered or allowed to auto-apply until a
separately authorized disposition defines the exact successor economics and
exit treatment. The active parity halt remains the correct fail-closed state.
No canonical row, state/history, accounting, day peak, recovery artifact, risk
control, order, or authority was changed. Issue #202 remains frozen and no
research job was launched.


PR #234 exact head `2249662bcd90da86d75aa6c17c58c66e1d0cab07` passed its docs-only exact-head Change Safety workflow and was squash-merged as `409a28d2ae130867bc211ca684184e619ce97bc3`. This merge changes documentation only; authoritative runtime behavior and the active Issue #222 halt are unchanged.


## 2026-09-14 Issue #222 — Authorized verified-flat successor — IN VALIDATION

The user explicitly authorized a non-destructive successor after independent
read-only evidence was exhausted. The four exact missing short entries form a
contiguous immutable chain, but no exact later GEV/SPCX/ACHR exit or partial-exit
evidence is present; the accepted current state and independent accounting
reconstruction are flat. No exit will be inferred or fabricated.

Branch `fix/issue-222-verified-flat-successor` adds an exact-shape, paper-only
v4-to-v5 migration. It requires the 88-row hash-valid ledger, 42 v4 rows versus
38 state rows, the exact four missing IDs and immutable entry signatures, their
contiguous hash linkage, the exact ORCL tail, no later candidate exit for the
three affected symbols, clean flat accounting, the exact flat cash/equity
snapshot, released v4 lineage, and the active projection-divergence halt. Any
drift blocks without a state write.

On an exact match only, it archives the full prior persistence and immutable
ledger digest, begins
`stable-paper-v5-20260914-issue222-flat-successor01` from the verified flat
cash/equity baseline, clears only the new epoch's active trade window, marks the
v4 discrepancy unresolved and permanently non-promotable, records zero
fabricated exits, and applies a validation hold. Risk controls, day peak,
history, canonical ledger, strategy, sizing, hard-risk limits, live authority,
AI/ML authority, and order authority remain unchanged; the existing parity halt
is preserved. Restart, concurrent-apply, signature drift, later-exit candidate,
non-flat/accounting, marker, lineage compatibility, and v4-release supersession
regressions are included.

No successor has been deployed or applied yet. Exact diff inspection, every
mandatory exact-head gate including exact Gunicorn startup, and settled
authoritative Splendid acceptance are required before completion. Issue #202
remains frozen and no research job was launched.


## 2026-09-14 Issue #222 — merged; settled runtime evidence pending

PR #236 exact head `7150650ae42f1cb4e9e0f6cac2a39767f0459b07` passed all four mandatory exact-head workflows: repository safety/performance, architecture-debt regression, Change Safety, and the full refactor/ownership/configuration/state/decision/runtime/startup/research audit. The full audit included the focused successor/restart/concurrency regressions and exact Gunicorn startup smoke. Exact-diff inspection remained bounded to the Issue #222 successor, startup and lineage compatibility, v4-release supersession, focused tests, classification, and this handoff. The initial architecture duplicate-owner finding was corrected by reusing the established successor primitives and the corrected exact head passed.

The PR squash-merged to main as `beef6e24a548efafe7d1edfe7ae866b9b9e546f1`. The authoritative `splendid-creativity / web` deployment context reached success, as did post-merge repository validation and daily operational audit. The unrelated legacy Railway context is not authoritative and was not used.

This run could not obtain a read-only response from the authoritative runtime URL because the available network reader rejected the Railway domain before making a request. Therefore neither successor application nor the v5 settled invariants are inferred from deployment status: settled runtime acceptance remains open. Do not manually clear the parity halt. The required next probe must confirm the exact v5 epoch and completed marker, validation hold active, prior discrepancy unresolved/non-promotable, zero fabricated exits, flat positions/trades, unchanged cash/equity/risk/day peak/history and canonical-ledger digest, clean accounting, and restart stability. If exact preconditions did not match, preserve the blocked v4 state and diagnose without mutation.

Issue #202 remains frozen and no research job was launched. Issue #84 does not begin until Issue #222 receives settled authoritative acceptance.


## 2026-09-15 Issue #222 — verified-flat successor settled acceptance — COMPLETE

Read-only independent evidence was exhausted before cutover. The only later
affected-symbol exit is the exact complete, separately bound ACHR lifecycle
(`acaa0e0eda6b4eb4a26597f2f1acdec3` entry to
`10d56e9128cc4afe896df89b01df137c` exit); it does not close any of the four
missing entry lifecycles. Exact exits for the missing GEV, two SPCX, and ACHR
entries remain unavailable, so their v4 discrepancy is retained as unresolved
and permanently non-promotable. No exit was inferred or fabricated.

PR #242 completed the exact later-pair binding and corrected the focused
successor fixture so restart/concurrency/signature regressions genuinely run.
It passed all four exact-head gates, including exact Gunicorn smoke, and merged
as `b5103855b1cadbefc9966dcd840d0e09cf56289f`. Settled Splendid then applied the
authorized successor exactly once. The forensic archive is
`/app/data/forensic_archives/20260915_132337_607645_issue-222-unresolved-v4-entry-projection-flat-successor-2026-09-14`;
the canonical ledger remained byte-for-byte unchanged.

PRs #243 and #244 made the exact verified-flat, zero-current-trade baseline
complete accounting evidence in both the legacy guard and the active
bidirectional runtime owner. PR #245 added bounded startup failing-module
diagnostics after the first post-merge container failed closed. That diagnostic
identified the durable legacy v2-to-v3 completion marker as the remaining
startup blocker. PR #246 extended the existing read-only compatibility owner to
treat only the exact archived v5 lineage as superseding that legacy migration.
Every PR passed all mandatory exact-head workflows; Change Safety and the full
audit included exact Gunicorn startup smoke. Final main is
`a605e7b1751263bf1f1b8fbd2cce6aa5a28e52be`, and its post-merge repository,
architecture, Change Safety, full audit, and authoritative Splendid deployment
contexts passed.

Settled authoritative Splendid evidence on 2026-09-15 is ready/delegating on
that exact commit. The successor reports `validation_hold/pass`, epoch
`stable-paper-v5-20260914-issue222-flat-successor01`, cash
`13429.13048559457`, equity `13429.13`, no positions, no current-epoch state
trades, zero fabricated exits, archived historical evidence, and the v4
economics non-promotable. The canonical ledger is hash-chain valid at 88
immutable rows with v5 canonical/state counts 0/0, full parity, and zero missing
IDs. Accounting is `ok/pass`, complete, zero discrepancies, no repair, and
reports the exact verified-flat baseline with unrealized P/L 0. Sentinel is
quiet/pass with zero incidents; the automatic runner completed normally;
market-data/path integrity passes. The daily audit's only failure is the
intentionally preserved administrative parity halt, not an accounting,
canonical, runner, or market-data defect. The halt was not manually cleared.

Rollback/recovery evidence is the immutable archived v4 state plus its manifest,
the durable one-time v5 marker, and the unchanged canonical ledger digest. No
rollback was performed because settled v5 acceptance passed. Any future lineage,
snapshot, flatness, archive, zero-fabrication, or halt drift remains fail-closed.

Issue #202 remains frozen: Performance Audit V2, ablation, and regime work are
disabled/not run, and no promotion authority changed. Shadow AI remains
observer-only; its evidence is durable but unavailable concentration remains too
high for promotion. Issue #84 is now the primary engineering program: implement
the authoritative single-owner StateStore/ledger-projection/valuation/risk
cutover before any performance or AI promotion work.


## 2026-09-15 Issue #84 — Stage D envelope deep-immutability foundation — COMPLETE

The first bounded Issue #84 cutover-readiness review confirmed that Stable Paper
Core v3 Stages B-F remain shadow-only and are not registered with the production
runtime. It also demonstrated a concrete StateStore integrity defect: a prepared
`CanonicalStateEnvelope` froze only its top-level payload mapping. Nested
portfolio, position, risk, and epoch mappings/lists remained mutable after the
payload digest was validated. A caller could therefore change canonical
economics in memory while retaining the old digest; `snapshot()` consumed those
changed values, and a later sandbox commit could replace the file before
post-commit readback detected the stale digest.

PR #248 recursively detaches and freezes the complete envelope payload and
converts it back to a detached plain graph only at snapshot/serialization
boundaries. Focused regressions prove that nested portfolio and position
mutation fails, a mutated exported plain copy cannot affect the envelope, and
digest/restart/backup/revision behavior remains unchanged. The exact PR head
`a898fe2d3b9afb7f579df03121a8a8ad9a66fa9f` passed all five applicable
workflows: Stage D validation, repository validation, architecture-debt
regression, the full refactor/ownership/runtime/startup audit, and mandatory
Change Safety. Change Safety's exact Gunicorn bootstrap smoke passed. The PR
squash-merged as `dbdbec211d1b91e20dbf2356d5a5833fa2ffab86`; its post-merge
checks and authoritative `splendid-creativity / web` deployment passed.

Settled read-only Splendid acceptance is bound to that exact merge commit:
sentinel is `pass` with zero incidents; self-check reports canonical parity and
accounting pass; the append-only ledger remains chain-valid at 88 immutable rows
with v5 canonical/state counts 0/0 and no missing IDs; accounting remains
complete with zero discrepancies, zero repairs, and zero fabricated exits; cash
is `13429.13048559457`, equity is `13429.13`, positions are empty, and realized
today/unrealized P&L are both zero. The automatic runner remains active and
continues to block entries on the intentionally preserved parity halt. The daily
audit's only failure is that administrative halt. No production state, ledger,
history, day baseline/peak, risk threshold, strategy, order authority, or AI/ML
authority changed, and `/paper/run` was not called.

Rollback is a code-only revert of PR #248; no data rollback or recovery action
is required because the repaired interface remains shadow-only and made no
production writes. Issue #84 remains open. Before an authoritative cutover,
prove cross-instance/process StateStore serialization and single-writer
ownership, bind the existing ledger projector, protected valuation, and risk
evaluation to one immutable snapshot revision, and complete the explicit Stage
F cutover/rollback review. Do not enable production StateStore writes merely to
produce parity evidence. Issue #202 remains frozen and no performance or AI
promotion work resumed.


## 2026-09-15 Issue #84 — cross-process StateStore serialization — COMPLETE

The next bounded Stage D review demonstrated that the shadow StateStore's
instance-local `RLock` did not satisfy the single-writer transaction boundary.
Two independent processes could both read revision N, accept the same N+1
envelope, and overwrite one another. Atomic replacement protected file shape,
but it did not make the monotonic compare/backup/write/readback sequence atomic
across worker processes.

PR #250 adds a deterministic same-directory advisory lock. Sandbox reads take a
shared lock; commits take an exclusive lock across revision comparison, prior
revision backup, atomic replacement, fsync, and post-commit readback. The Stage
D contract and descriptor now require cross-instance/process serialization. A
deterministic two-process regression pauses one writer after it reads revision
1, proves a second writer cannot pass the held process lock, then proves that
the second writer rejects duplicate revision 2 after the first commits. Existing
deep immutability, digest, backup, restart, revision, and Stage B-F invariants
remain green.

The exact PR head `6de5c9d9a47811859796b9dc6410af67dcf015b7` passed all five
applicable workflows: Stage D validation, repository validation,
architecture-debt regression, the full refactor/ownership/runtime/startup audit,
and mandatory Change Safety. The exact Gunicorn bootstrap smoke passed. The PR
squash-merged as `848c8d46ca202ee243bee2c3c929113f172adb83`; all post-merge
checks and the authoritative `splendid-creativity / web` deployment passed.

Settled read-only Splendid acceptance is bound to that exact merge: sentinel is
quiet/pass with zero incidents; self-check has no failing components; the
automatic runner completed its last eligible market cycle normally and now
skips after the regular session. Canonical/accounting evidence remains unchanged
and clean: the ledger is chain-valid at 88 immutable rows, v5 canonical/state
counts are 0/0 with full parity and no missing IDs, accounting is complete with
zero discrepancies/repairs/fabricated exits, cash is `13429.13048559457`, equity
is `13429.13`, positions and recent trades are empty, and realized-today and
unrealized P/L are both zero. The intentionally preserved parity halt remains;
the daily audit fails only that risk section. `/paper/run` was not called.

The repair remains shadow-only, explicit-sandbox opt-in, production-write
disabled, and runtime-unregistered. It changed no production state, canonical
ledger, history, recovery evidence, day baseline/peak, risk limit, policy,
orders, or AI/ML authority. Rollback is a code-only revert of PR #250; no data
recovery is needed. Issue #84 remains open. Next, prove one immutable snapshot
revision can bind the canonical ledger projection, protected valuation, and risk
evaluation with exact parity and an armed rollback plan before considering any
authoritative writer activation. Issue #202 remains frozen; V2, ablation, and
regime work remain disabled/not run, and no duplicate research job was started.


## 2026-09-15 Issue #84 — single-revision cutover parity proof — COMPLETE

The next Stage F review found that future-canary readiness could be represented
by independent parity booleans without proving that StateStore, canonical-ledger
projection, protected valuation, and risk evaluation described the same
immutable revision. That allowed logically stale or mixed-snapshot evidence to
appear complete even though each subsystem passed separately.

PR #252 adds a shadow-only immutable `SnapshotBindingProof` to the existing
canary readiness owner. The verifier requires a positive StateStore revision,
valid canonical chain, exact projected ledger-row count, full accounting
portfolio equality, exact protected-valuation cash/equity/unrealized/position
equality, exact risk-state equality, and the valuation-version lineage consumed
by risk. The proof requires rollback to remain armed and cannot hold runtime,
state-write, risk-mutation, or order authority. Stage F readiness now has an
explicit single-revision binding requirement. Regressions prove a complete
entry/projector/valuation/risk/envelope chain and fail closed on ledger-row
drift.

The exact PR head `35ee61e9b1b8138ff0ed8cde29043ebe2c949443` passed Stage F
validation, repository validation, architecture-debt regression, the full
refactor/ownership/runtime/startup audit, and mandatory Change Safety. The exact
Gunicorn bootstrap smoke passed. The PR squash-merged as
`ef17261d0b79aea9c4a8b4df5a23446402051c2d`; post-merge checks and the
authoritative `splendid-creativity / web` deployment passed.

Settled read-only Splendid acceptance is bound to that exact merge: bootstrap
is ready/delegating, sentinel is quiet/pass with zero incidents, self-check has
no failing components, and the runner is healthy and correctly skipping after
the session. Canonical/accounting evidence remains unchanged: 88 immutable
chain-valid rows, v5 canonical/state counts 0/0, full parity, no missing IDs,
complete accounting with zero discrepancies/repairs/fabricated exits, cash
`13429.13048559457`, equity `13429.13`, no positions or recent trades, and zero
realized-today/unrealized P/L. The intentionally preserved parity halt remains;
the daily audit fails only that risk section. `/paper/run` was not called.

This remains a pure shadow proof and did not activate runtime or production
writes. No state, ledger, history, recovery, day baseline/peak, threshold,
strategy, risk, order, or AI/ML authority changed. Rollback is a code-only
revert of PR #252. Issue #84 remains open. Next, build the bounded read-only
adapter that derives this typed proof from current authoritative v5 evidence;
require exact epoch/row/digest provenance and keep any mismatch non-promotable
before considering writer activation. Issue #202 stays frozen; V2, ablation,
and regime remain disabled/not run, with no duplicate research job.


## 2026-09-16 Issue #84 — total versus active-epoch ledger provenance — MERGED; settled endpoint acceptance pending

The bounded adapter-readiness review demonstrated a scope error in the Stage F
single-revision proof. `CanonicalStateSnapshot.execution_ledger_rows` represented
the immutable all-epoch ledger total, while
`AccountingProjection.execution_rows` represented the active epoch projection.
The proof compared those unlike counts directly. The current v5 baseline is the
decisive regression shape: 88 preserved canonical rows in total and zero rows
in the active verified-flat successor epoch. A correct baseline could therefore
never satisfy the prior proof.

PR #254 adds explicit `execution_epoch_rows` provenance while retaining
`execution_ledger_rows` as the all-epoch total. State snapshots now require
nonnegative counts with active-epoch rows no greater than total rows; older
Stage D envelopes remain compatible by defaulting the absent epoch count to the
stored total. Stage F separately proves total/epoch ordering and compares only
active-epoch rows to the accounting projection. Stage D/F contracts and
round-trip tests were updated, and a v5-shaped 88-total/0-epoch/zero-trade
regression proves the valid successor baseline.

Local exact focused validation passed both JSON contracts and all 74 Stage
B/C/D/E/F tests. The PR exact head
`dc779cf32916fcdabc5ea54a57ac6ab47c944d4e` passed all eight applicable
exact-head workflows, including Stage C/D/E/F validation, repository safety,
architecture-debt regression, the full refactor/ownership/runtime/startup
audit, Change Safety, and exact Gunicorn bootstrap smoke. Exact-diff inspection
was bounded to seven architecture/contract/test files. PR #254 squash-merged as
`a300e25982aff64a1c3a6682e2c965e597ad74ad`; post-merge repository validation,
Change Safety, refactor audit, and the authoritative `splendid-creativity / web`
deployment context all passed.

Settled endpoint acceptance is not claimed. The available direct read-only
runtime reader rejected the authoritative Railway domain before issuing a
request. The post-deploy GitHub research snapshot completed but classified the
runtime `warn`, reported self-check unavailable, and reached only 2 of 11
research endpoints; that incomplete snapshot is inconclusive under
`VALIDATION_POLICY.md` and cannot establish current canonical/accounting/risk
invariants. The last accepted v5 evidence remains preserved but is not relabeled
as fresh acceptance for this merge. A later run must obtain a complete settled
Splendid read-only snapshot bound to `a300e259...` before advancing the adapter
or any cutover decision.

The change remains shadow-only and runtime-unregistered. It changed no
production state, ledger, history, recovery evidence, day baseline/peak, risk
limit, strategy, order authority, or AI/ML authority. Rollback is a code-only
revert of PR #254; no data recovery is required. Issue #202 remains frozen and
no research job was launched. Issue #84 remains primary; next action is to
recover complete settled read-only evidence, then implement the bounded v5
adapter with exact epoch, row-count, and digest provenance and fail-closed
non-promotable handling.


## 2026-09-16 Issue #84 — authoritative v5 evidence adapter and accounting status contract — COMPLETE

The incomplete post-PR #254 snapshot was safely retried only after the
authoritative Splendid deployment had settled. The fresh 09:02 CDT capture
reached all 11/11 endpoints and closed #254 acceptance: canonical chain valid at
88 immutable rows with v5 canonical/state counts 0/0, full parity, no missing
IDs, complete accounting with zero coverage/economic issues, flat positions,
cash `13429.13048559457`, equity `13429.13`, fresh-day baseline/peak
`13429.13048559457`, and healthy runner. The preserved parity halt and
validation hold remained active. This also demonstrated a legitimate
`0.00048559457` cash/equity difference from persisted cent serialization.

PR #256 added an exact SHA-256 digest of the canonical execution-row snapshot,
propagated it through the compact daily audit, bounded Stage B valuation to a
maximum half-cent persisted-money serialization tolerance, and added a narrow
shadow-only v5 runtime evidence adapter. The adapter fails closed unless the
authoritative Splendid source proves the exact v5 epoch, archived zero-trade
validation-held baseline, 88 total/0 active-epoch rows, valid chain, full state
parity, clean accounting, flat positions, cross-endpoint cash/equity/fresh-day/
risk consistency, positive revision, preserved parity halt, and an independently
supplied exact ledger digest. It has no runtime registration, production state
writes, order authority, risk authority, or promotion authority.

The PR exact head `98a0320f38e3b0db4cab8c836e2f5770ca73d4ea`
passed all six applicable exact-head workflows, including Stage C/F validation,
repository safety, architecture-debt regression, the full refactor/runtime/
startup audit, mandatory Change Safety, and exact Gunicorn startup smoke. The
focused Stage B-F suites passed 77 tests. PR #256 squash-merged as
`60e1e4f81d98d0200ca81066b9c49a221469232d`; authoritative
`splendid-creativity / web` deployment succeeded.

Settled acceptance then exposed a separate bounded observability defect:
`paper_accounting_readonly_status` replaced the complete accounting guard
payload and omitted the successor read-only and remaining-discrepancy fields
required by the daily operational audit. PR #257 preserved the observational,
zero-write shim while restoring those contract fields and added an exact v5
regression. Its exact head
`73f2ef0e5c290090d70c919d5e7695f656ff01ad` passed all four applicable
exact-head workflows and exact Gunicorn smoke; focused validation passed 14
tests. It squash-merged as
`27e0982453c6a486cfb32c35f79c311a6bbf3951`; authoritative Splendid
deployment succeeded. The settled daily operational audit rerun then passed
every step. Its artifact proves accounting `ok/pass`, coverage complete, no
repair, successor read-only true, automatic repair suppression false, and zero
remaining discrepancies.

The same settled artifact proves the canonical digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`,
88 rows, v5 epoch rows 0, state rows 0, valid chain, full parity, and zero
missing IDs. The 09:33 CDT research snapshot reached 11/11 endpoints: accounting
remains clean, market data and runner pass, cash/equity and the fresh-day
baseline/peak are unchanged, and the daily audit fails only the intentionally
preserved parity halt. Shadow capture is parity-pass but forward-ineligible at
1,207 cycles and 30,680 candidates. Performance Audit V1 remains enabled with
automatic backtest disabled and 1,200 forward rows; V2, ablation, and regime
remain disabled/not run. The legacy verified-v2 gate is correctly
non-applicable to active v5 and grants no authority.

The daily-audit workflow path filter omitted the read-only shim and its focused
successor test, so the accepted reporting fix would not automatically trigger
that deployment audit. The follow-up documentation/CI PR adds both paths; no
runtime behavior changes. Rollback for PRs #256/#257 is code-only; no data
rollback is required because neither change wrote production state. No ledger,
state, history, day baseline/peak, recovery evidence, thresholds, strategy,
orders, live authority, or AI/ML authority changed, and `/paper/run` was not
called. Issue #84 remains primary. Next, use the accepted typed v5 binding to
design the explicit single-owner cutover/rollback boundary without activating
production writes. Issue #202 remains frozen and no promotion work resumes.


## 2026-09-16 Issue #84 — sentinel and ledger-digest runtime acceptance coverage — COMPLETE

The automated runtime-research snapshot captured self-check, accounting,
canonical ledger counts, risk, runner, market data, Performance Audit V1/V2,
ablation, regime, and the legacy recovery diagnostic, but it did not request the
registered read-only system sentinel. It also retained the compact daily audit's
new canonical ledger digest only in raw evidence rather than the summarized
acceptance record. This was a demonstrated Issue #84 evidence-integrity gap: a
configured `11/11` result could not prove sentinel health or bind the exact
ledger bytes used by the v5 adapter.

PR #259 added `/paper/system-sentinel-status` as a required GET-only endpoint,
summarized sentinel overall/status/incidents/collection errors/deployed commit
and advisory/read-only authority, made any sentinel incident fail closed to
snapshot `warn`, and propagated the canonical ledger SHA-256 into both JSON and
Markdown summaries. It starts no worker or research, calls no cycle route,
writes no state, clears no halt, and grants no strategy, sizing, risk, order,
live, or AI/ML authority. Focused local validation passed 23 runtime-snapshot
and sentinel tests, compilation, and diff checks.

The exact PR head `87d601434b76d342fbe512d02c955da47b0a3a3b`
passed repository safety/performance, architecture-debt regression, the full
refactor/ownership/runtime/startup/research audit, mandatory Change Safety, and
exact Gunicorn startup smoke. Exact-diff inspection was limited to the collector
and its regression file. PR #259 squash-merged as
`1dab8a8b18f3f433da36082d407d9bf5aaae36ba`; all post-merge gates and
the authoritative `splendid-creativity / web` deployment succeeded.

The first post-deploy snapshot ran while deferred registration was still active
and reached only 2/12 endpoints, so it was rejected as incomplete. A safe retry
of that completed job after the deployment settled produced the accepted
13:14 CDT artifact: 12/12 endpoints reachable; bootstrap ready/delegating; the
sentinel is `pass/quiet` with zero incidents, zero collection errors,
advisory-only/read-only authority, and deployed commit exactly
`1dab8a8b18f3f433da36082d407d9bf5aaae36ba`. The canonical ledger remains
chain-valid at 88 rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
accounting is clean with zero coverage/economic issues; cash
`13429.13048559457`, equity `13429.13`, positions empty, day start/peak
unchanged, market data and runner pass, and the intentionally preserved parity
halt/validation hold remain active. Shadow capture remains parity-pass but
forward-ineligible at 1,238 cycles and 31,688 candidates. V1 remains enabled
with automatic backtesting disabled and 1,200 forward rows; V2, ablation, and
regime remain disabled/not run. No promotion authority changed.

Rollback is a code-only revert of PR #259; no data recovery is required. Issue
#84 remains primary. Next, design the explicit single-owner cutover and rollback
state machine using the accepted v5 typed binding, while keeping production
writes and runtime registration disabled until a separately reviewed cutover
decision. Issue #202 remains frozen.


## 2026-09-19 Issue #84 — cutover/rollback readiness state machine — COMPLETE

The accepted v5 typed binding proved one immutable StateStore/accounting/
valuation/risk snapshot, but Stage F still lacked an explicit transition
boundary between technical parity, rollback readiness, human-reviewed cutover,
and future writer activation. The planner descriptor also lacked its classmethod
binding and therefore was not callable on the planner class. This was bounded
offline architecture work; no market observation was manufactured and no
weekend time was counted as a forward session.

PR #261 adds immutable rollback-readiness evidence bound to the exact StateStore
revision, payload digest, and canonical-ledger digest. Readiness additionally
requires an archived baseline, successful restore drill, restart parity,
single-writer exclusivity, and a rollback switch armed by default. Its
fail-closed transition can advance only to `review_required`; it cannot activate
or roll back a writer. The current verified-flat v5 binding remains explicitly
`blocked` while its validation hold and retained parity halt are active. A
separate observational classifier identifies canonical-chain, state-projection,
accounting, valuation, risk, restart, and writer-ownership rollback triggers
without performing any mutation. The planner descriptor is now a callable
classmethod and exposes the unchanged no-authority boundary.

Focused local validation passed 82 Stage B-F and successor-boundary tests,
compilation, and exact-diff checks. Repository/Railway validation, structural
audit, ownership validation, typed-configuration parity, and architecture-debt
regression all passed locally with zero new critical or warning findings. The
exact PR head `a3cb7894f2cccece4203e061a7d6c056b1594465` passed all five
applicable exact-head workflows: Stage F, repository safety, architecture debt,
the full refactor/ownership/runtime/startup/research audit, and mandatory Change
Safety with exact Gunicorn smoke. Exact-diff inspection was limited to the Stage
F planner, contract, and focused regression file. PR #261 squash-merged as
`d74dede0a82af7b2568531acaa93325bfaf37e33`; all post-merge gates and
the authoritative `splendid-creativity / web` deployment passed.

The first automatic read-only research snapshot captured deferred registration
and reached only 2/12 endpoints, so it was rejected as incomplete. A safe rerun
after deployment settled produced the accepted 10:15 CDT artifact: 12/12
endpoints reachable; bootstrap ready/delegating; sentinel `pass/quiet`, zero
incidents and collection errors, advisory/read-only, and deployed commit exactly
`d74dede0a82af7b2568531acaa93325bfaf37e33`. The canonical ledger remains
chain-valid at 88 immutable rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
v5 accounting is clean with zero coverage/economic issues; cash is
`13429.13048559457`, equity `13429.13`, and positions are empty. Fresh-day
baseline/peak remain `13429.13048559457`; market data and runner pass. The
retained parity halt and validation hold remain active, so self-check is warn
and daily audit fails only risk exactly as intended.

Shadow capture remains parity-pass but forward-ineligible at 1,397 cycles and
36,210 candidates. Performance Audit V1 remains enabled with automatic
backtesting disabled and 1,200 forward rows; V2, ablation, and regime remain
disabled/not run. The legacy v2 recovery gate remains correctly superseded and
grants no authority. `/paper/run` was not called and no duplicate research job
was launched; the incomplete automatic snapshot was retried only after it
finished.

Rollback for PR #261 is code-only; no data recovery is required. No production
state, canonical ledger, history, day baseline/peak, recovery evidence, strategy,
sizing, hard-risk limit, order path, live authority, or AI/ML authority changed.
Issue #84 remains primary. Next, prove the rollback archive/restore drill and
single-writer handoff deterministically in an explicit sandbox while keeping the
current v5 hold/halt and all production writer registration unchanged. Issue
#202 remains frozen.


## 2026-09-19 Issue #84 — deterministic sandbox rollback and writer handoff — COMPLETE

PR #263 adds the missing executable rollback proof to the shadow-only Stage D
StateStore. An explicit caller-provided sandbox state can now be archived once
without overwrite, advanced to a canary revision, and restored from the archive
only as a new monotonic revision. Restore preserves the displaced canary bytes
in the existing prewrite backup, verifies the archived and restored payload
digests, requires an exact expected-current revision, survives restart with
identical canonical economics, and shares the same exclusive advisory process
lock as ordinary commits. A concurrent competing writer blocks behind restore
and then fails closed on the consumed revision. Default production I/O denial,
`production_write_enabled=false`, and `runtime_registered=false` are unchanged.

Focused validation passed all 14 Stage D regressions, including archive
immutability, stale-revision rejection without mutation, backup lineage,
restart parity, production-default denial, and the two-process writer-handoff
test. Compilation, repository validation, structural audit, exact-diff checks,
and architecture-debt comparison passed with zero new critical or warning
findings. The exact PR head
`e6f3eb6467b232f8fdacd5a225b552b97d559410` passed all five applicable
exact-head workflows: Stage D, repository safety, architecture debt, the full
refactor/ownership/runtime/startup/research audit, and mandatory Change Safety
with exact Gunicorn smoke. Exact-diff inspection was limited to the StateStore,
its Stage D contract, and focused regression file. PR #263 squash-merged as
`937b993eb108ae837e0fdde387140282cc14b354`; every post-merge gate passed.

The first automatic post-merge research snapshot reached only 2/12 endpoints
during deferred registration and was rejected as incomplete. A safe rerun after
the authoritative Splendid service settled reached 12/12 and proved the exact
deployed commit `937b993eb108ae837e0fdde387140282cc14b354` through the
read-only sentinel. Sentinel remains `pass/quiet` with zero incidents and
collection errors. The canonical ledger remains chain-valid at 88 immutable
rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
accounting is `ok`, cash is `13429.13048559457`, equity is `13429.13`, and
positions are empty. Day start/peak remain `13429.13048559457`; market data and
runner pass. The retained parity halt and v5 validation hold remain active, so
self-check stays warn exactly as intended. Shadow capture remains parity-pass
but forward-ineligible at 1,397 cycles and 36,210 candidates. V1 remains
enabled with automatic backtesting disabled and 1,200 forward rows; V2,
ablation, and regime remain disabled/not run.

This was an isolated temporary-directory drill only. It did not touch
production state, canonical ledger, history, day baseline/peak, or recovery
evidence; it registered no production writer, cleared no halt, changed no
strategy/sizing/risk/order/live/AI authority, launched no research job, and did
not call `/paper/run`. Rollback for PR #263 is code-only. Issue #202 remains
frozen. Issue #84 remains primary. Next, bind the successful typed Stage D drill
receipt into the Stage F rollback-readiness evidence and define the separately
reviewed, fail-closed cutover preflight without activating or registering a
production writer.


## 2026-09-20 Issue #84 — typed rollback receipt bound to Stage F — COMPLETE

PR #265 closes the evidence gap between the complete Stage D sandbox rollback
drill and Stage F cutover readiness. `CanonicalStateStore` now emits a frozen,
validated `RollbackDrillReceipt` only after one exclusive-lock sequence archives
the baseline, commits a distinct next-revision canary, restores the archived
payload as a new monotonic revision, preserves the displaced canary in the
prewrite backup, proves archive immutability, and passes restart parity. Receipt
validation fails closed on revision, digest, archive/backup lineage, incomplete
proof, runtime registration, production writes, or non-shadow authority.
Stage F can derive rollback readiness only from this typed receipt; untyped
claims are rejected. The retained v5 validation hold and parity halt remain the
only cutover blockers.

Focused validation passed 89 Stage B-F and successor-compatibility regressions,
including a two-process proof that a competing writer remains blocked across
the complete archive/canary/restore drill and then rejects the consumed
revision. Compilation, repository validation, structural/refactor audit,
exact-diff checks, and architecture-debt comparison passed with zero new
findings. The exact PR head
`9a159833a0bb1960a9c51bbd9881e82c9535ca71` passed all six applicable
exact-head workflows: Stage D, Stage F, repository safety, architecture debt,
the full refactor/ownership/runtime/startup/research audit, and mandatory
Change Safety with exact Gunicorn smoke. Exact-diff inspection was limited to
the Stage D/F implementation, contracts, focused regressions, and Stage F path
ownership. PR #265 squash-merged as
`a31896b223d5e026ab8751897910c8807ee4f621`; all post-merge gates and the
authoritative Splendid deployment passed.

The automatic post-merge snapshot was rejected as incomplete at 2/12 endpoints
while the application was still registering runtime workers. A safe read-only
rerun after deployment settled reached 12/12 and proved the exact deployed
commit `a31896b223d5e026ab8751897910c8807ee4f621`. Sentinel is
`pass/quiet` with zero incidents and collection errors. The canonical ledger
remains chain-valid at 88 immutable rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
accounting is `ok`, cash is `13429.13048559457`, equity is `13429.13`,
and positions are empty. Day start/peak remain `13429.13048559457`; market
data and runner pass. The retained parity halt and validation hold remain
active, so self-check remains warn by design. Shadow capture remains parity-pass
and forward-ineligible at 1,402 cycles and 36,210 candidates. V1 remains
enabled with automatic backtesting disabled and 1,200 forward rows; V2,
ablation, and regime remain disabled/not run.

The receipt was produced only in temporary test sandboxes. No production
StateStore writer was registered or activated; no canonical/accounting/state/
history/day-peak/recovery evidence changed; no halt was cleared; no strategy,
sizing, risk, order, live, or AI authority changed; no research job was
launched; and `/paper/run` was not called. Rollback for PR #265 is code-only.
Issue #202 remains frozen and Issue #84 remains primary. Next, define an
immutable, read-only cutover preflight decision package bound to the exact
StateStore projection, typed rollback receipt, deployed commit, and retained
hold/halt, while continuing to prohibit production writer registration or
activation absent a separately reviewed cutover decision.


## 2026-09-21 Issue #84 — immutable cutover preflight package — COMPLETE

PR #267 adds a frozen, deterministic, read-only cutover-preflight decision
package to Stage F. The package binds one verified runtime projection, the exact
typed Stage D rollback receipt and its complete archive/canary/restore/backup
lineage, the ledger and payload digests, accounting epoch, evidence source and
capture time, requested canary fraction, exact deployed and sentinel commit
SHAs, settled Splendid status, and the retained validation hold/risk halt into
one SHA-256-addressed artifact. It recomputes readiness and rollback evidence
instead of trusting caller claims, rejects malformed commit provenance and
package-digest tampering, and adds explicit fail-closed blockers for an
unsettled deployment or deployed/sentinel commit drift.

Focused validation passed 42 Stage F regressions and 91 combined Stage B-F plus
successor-compatibility regressions. Compilation, repository validation,
structural/refactor audit, architecture ownership, typed configuration,
architecture-debt comparison, and exact-diff checks all passed with zero new
findings. The exact PR head
`961608263654fe08cf942a1443db1506ef83be25` passed all five applicable
exact-head workflows: Stage F, repository safety, architecture debt, the full
refactor/ownership/runtime/startup/research audit, and mandatory Change Safety
with exact Gunicorn smoke. Exact-diff inspection was limited to the Stage F
planner, contract, and focused regressions. PR #267 squash-merged as
`2eeb3d60101f7299853925700972a5525f0ae7d9`; every post-merge gate and
the authoritative Splendid deployment passed.

The first automatic post-merge runtime snapshot reached only 2/12 endpoints
during worker registration and was rejected as incomplete. A safe read-only
rerun after deployment settled reached 12/12 and proved the exact deployed
commit `2eeb3d60101f7299853925700972a5525f0ae7d9`. Sentinel remains
`pass/quiet` with zero incidents and collection errors. The canonical ledger
remains chain-valid at 88 immutable rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
accounting is `ok`, cash is `13429.13048559457`, equity is `13429.13`,
and positions are empty. Day start/peak remain `13429.13048559457`; market
data and runner pass. The parity halt and validation hold remain active, so
self-check remains warn by design. Shadow capture remains parity-pass and
forward-ineligible at 1,412 cycles and 36,210 candidates. V1 remains enabled
with automatic backtesting disabled and 1,200 forward rows; V2, ablation, and
regime remain disabled/not run.

The preflight package grants no authority: cutover review, activation, rollback,
runtime registration, production writes, risk mutation, and order authority all
remain false. No canonical/accounting/state/history/day-peak/recovery evidence
changed; no halt was cleared; no strategy, sizing, threshold, live, or AI
authority changed; no performance/backtest job was launched; and `/paper/run` was not
called. Rollback for PR #267 is code-only. Issue #202 remains frozen and Issue
#84 remains primary. Next, make the package reproducible from one immutable
read-only CI evidence bundle and a separately reviewable cutover decision
contract, while continuing to prohibit production writer registration or
activation unless the retained hold/halt are governedly resolved and the
separate cutover decision is explicitly reviewed.


## 2026-09-21 Issue #84 — digest-bound preflight evidence bundle — COMPLETE

PR #269 adds a canonical, SHA-256-addressed, read-only Stage F evidence bundle.
The bundle carries the exact runtime audit/status/fresh-day inputs, ledger
digest and revision, source and capture time, typed canary-gate evidence,
requested fraction, complete typed Stage D rollback receipt, exact deployed and
sentinel commits, and settled-deployment flag in one canonical JSON payload.
Loading the exported bundle revalidates its exact schema and digest and
recomputes the runtime binding, rollback readiness, canary plan, and complete
preflight package. Non-canonical JSON, unexpected keys, non-boolean gate or
authority claims, digest tampering, incomplete evidence, and cross-bundle
package substitution fail closed.

A separate decision-review contract binds the bundle and recomputed preflight
digests and exact blocker state. It is fixed at `pending_review`, cannot
self-approve, and cannot claim activation, runtime registration, production
writes, risk mutation, order, live, or ML authority. The current retained v5
validation hold and parity halt therefore continue to block cutover; this work
does not constitute the separately reviewed decision and does not activate a
writer.

Focused validation passed 45 Stage F regressions and 94 combined Stage B-F plus
successor-compatibility regressions. Compilation, repository validation,
structural/refactor audit, architecture ownership, architecture-debt comparison,
and exact-diff checks passed. The exact PR head
`54163b4ddab5edc460b81274cf87eb4039e6d053` passed all five applicable
exact-head workflows: Stage F, repository safety, architecture debt, the full
refactor/ownership/runtime/startup/research audit, and mandatory Change Safety
with exact Gunicorn smoke. PR #269 squash-merged as
`b73e8891889f1210ab357984b2e563d96fbc4f6d`; all post-merge gates and the
authoritative Splendid deployment passed.

The automatic post-merge snapshot was rejected as incomplete at 2/12 endpoints
while runtime workers were still registering. The safe read-only rerun after
settlement reached 12/12 and proved deployed/sentinel commit
`b73e8891889f1210ab357984b2e563d96fbc4f6d`. Sentinel is `pass/quiet` with zero
incidents and collection errors. The canonical ledger remains chain-valid at 88
immutable rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
accounting is `ok`, cash is `13429.13048559457`, equity is `13429.13`, positions
are empty, and day start/peak remain `13429.13048559457`. Market data and runner
pass. Self-check is warn only for the retained halt; the daily audit/risk remain
fail by design for that retained halt and validation hold. Shadow capture is
parity-pass and forward-ineligible at 1,428 cycles and 36,609 candidates. V1
retains 1,200 forward rows with automatic backtesting disabled; V2, ablation,
and regime remain disabled/not run.

No production StateStore writer was registered or activated; no canonical,
accounting, state, history, day-peak, or recovery evidence changed; no halt or
validation hold was cleared; no strategy, sizing, threshold, risk, order, live,
or AI authority changed; no research job was launched; and `/paper/run` was not
called. Rollback for PR #269 is code-only. Issue #202 remains frozen and Issue
#84 remains primary. Next, produce a current settled read-only bundle artifact
through CI and define the separately reviewed decision record, while retaining
all blockers and prohibiting writer activation until that review is explicit.


## 2026-09-21 Issue #84 — settled CI preflight artifact — COMPLETE

PR #271 implemented the next bounded Stage F evidence step. A new offline
builder consumes one authoritative read-only runtime snapshot, requires complete
12/12 endpoint classification, exact deployed/sentinel commit parity, a quiet
zero-incident sentinel, and settled Splendid status, then writes a canonical
digest-bound evidence bundle plus a separately digest-bound decision-review
record. Its only StateStore writes are inside a temporary sandbox used for the
typed rollback drill. The emitted decision is fixed at `pending_review`; it
cannot activate a writer or claim production, risk, order, live, or ML
authority. Forward-session, Stage B-E CI, repository, architecture-debt, and
refactor/startup evidence claims remain deliberately false in this runtime-only
artifact, so the current hold/halt continue to block cutover.

The first automatic post-merge capture demonstrated two fail-closed integration
defects without changing production state. Its four-attempt window ended at
2/12 endpoints while deferred startup was still loading at 137.8 seconds. A
safe read-only rerun then reached complete exact-head runtime evidence but the
bundle builder rejected `status_cash_provenance`: the authoritative paper status
preserved exact-precision cash while the v5 adapter required cent-rounded cash.
No artifact or approval was manufactured from either rejected run.

PR #272 corrected both bounded defects. Capture now permits eight finite
attempts separated by 45 seconds and has a regression that rejects an unbounded
loop. The v5 adapter accepts exact or cent-serialized cash/equity only within
the existing $0.005 serialization tolerance and rejects a $0.01 drift. PR #271
exact head `4b32b3b9315c1745fb47ce830ddcadf617ef5c5a` and PR #272 exact head
`58c75dddfe4aeed67d6b1cbfa56d0c54e8f878f0` each passed all five applicable
exact-head workflows: Stage F, repository safety, architecture debt, the full
refactor/ownership/runtime/startup audit, and mandatory Change Safety including
exact Gunicorn smoke. They squash-merged as
`f28cdf19635f04f54b58a131de0f553a971a8230` and
`e54775074a657f1c6ad3c0c6c2aad89799ca9a7e`, respectively.

The settled post-merge run for `e54775074a657f1c6ad3c0c6c2aad89799ca9a7e`
passed all five workflows, Splendid, and the new `research-snapshot` status. The
bounded collector observed three 2/12 loading captures before reaching 12/12 at
14:27 CDT. Sentinel proved the exact commit with no collection error. Accounting
remained `ok`; the canonical ledger remained chain-valid at 88 immutable rows
with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
market data and runner remained `pass`; and the retained validation hold and
risk halt remained true. The CI artifact was uploaded as ID `10659896468`
(archive SHA-256
`f967e1e97fe27806bc4f071cc29c0ad035c77fdd1636ef204fe615eefb6436b2`).
The bundle digest is
`a1f24a6ccc09dab9f918426f3c07878a763166121a16c15395bcea88ab30674e`;
the decision digest is
`4f1d8d05ff1015a11e6b69867c8459aea89311df72327de9f6646b4b5dc31d97`.
The decision correctly remains `blocked` by future-canary evidence, validation
hold release, and governed halt release.

No canonical/accounting/state/history/day-peak/recovery evidence was rewritten
or cleared; `/paper/run` was not called; no research job was launched; no
strategy, sizing, threshold, hard-risk, order, live, or AI authority changed.
Rollback is code-only and the generated evidence is immutable CI output. Issue
#202 remains frozen. Issue #84 remains primary; next, independently review the
digest-bound pending decision and continue single-owner cutover/rollback design
without registering a production writer until the reviewed decision and all
retained gates explicitly pass.


## 2026-09-21 Issue #84 — independent preflight artifact review — COMPLETE

The immutable CI artifact from settled refactor workflow run `35644406677` was
downloaded independently by artifact ID `10659896468`. Its ZIP SHA-256 exactly
matched the recorded archive digest
`f967e1e97fe27806bc4f071cc29c0ad035c77fdd1636ef204fe615eefb6436b2`.
The archive contained only the read-only runtime JSON/Markdown capture, canonical
cutover evidence bundle, and pending decision-review contract.

The downloaded runtime capture was passed through the repository's current
`build_cutover_preflight_artifact.py` in a new temporary sandbox. The regenerated
bundle and decision files were byte-for-byte identical to the archived files.
The independently reproduced bundle digest was
`a1f24a6ccc09dab9f918426f3c07878a763166121a16c15395bcea88ab30674e`,
the decision digest was
`4f1d8d05ff1015a11e6b69867c8459aea89311df72327de9f6646b4b5dc31d97`,
and the preflight remained `blocked` by exactly `future_canary_evidence`,
`validation_hold_released`, and `risk_halt_released_by_governed_evidence`.
The contract remained `pending_review` with every activation, production-write,
risk-mutation, order, live, ML, and runtime-registration authority false.

This review performed no production operation: the builder's only writes were
inside its temporary rollback-drill sandbox. No canonical/accounting/state/
history/day-peak/recovery evidence changed, no halt or validation hold was
cleared, `/paper/run` was not called, and no research or performance job was
launched. Issue #202 remains frozen. Issue #84 remains primary; the next safe
step is continued cutover/rollback design and accumulation of the missing
governed forward evidence, not writer activation or approval of this blocked
decision.


## 2026-09-22 Issue #84 — independent review settled acceptance — COMPLETE

PR #274 recorded the independent archive verification and byte-for-byte artifact
regeneration. Its exact head `a8a223a33803d70daa98f5b52cccb26009924ce8`
passed Change Safety, then squash-merged as
`922739fc3c856616541e617d27430f5a9c242848`. Post-merge Change Safety and
authoritative Splendid deployment settled green.

The first read-only post-deploy capture correctly remained incomplete at 2/12
endpoints while deferred startup was still registering. A later safe read-only
capture reached 12/12 at 08:09 CDT and proved the exact merged commit. Sentinel
was `pass/quiet` with zero incidents or collection errors. Accounting remained
`ok`; the canonical ledger remained chain-valid and projection-parity true at
88 immutable rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.
Cash was `13429.13048559457`, equity was `13429.13`, positions and recent
trades were empty, and realized/unrealized P&L for the day were both zero.
Fresh-day baselines passed at the same exact cash/equity value. Market data and
runner passed with no active error. Shadow capture remained parity-pass and
forward-ineligible at 1,476 cycles and 37,692 candidates. V1 remained enabled
with automatic backtesting disabled and 1,200 forward rows; V2, ablation, and
regime remained disabled/not run.

The retained canonical-divergence halt and validation hold remain active, so
self-check is warn and the daily risk/audit outcome remains fail by design.
No halt or hold was cleared; no canonical/accounting/state/history/day-peak/
recovery evidence changed; `/paper/run` was not called; no research or
performance job was launched; and no production writer, order, live, or AI
authority was activated. Issue #202 remains frozen. Issue #84 remains primary;
continue the governed forward-evidence and cutover/rollback design work without
approving or activating the still-blocked decision.


## 2026-09-25 Issue #84 — governed v5 paper restart implementation — IN PROGRESS

The user-directed bounded paper restart is now implemented on focused branch
`fix/issue-84-governed-paper-restart` from current main
`d5c33f0021875e9f9a0d9cfa34ee8c3d9dd8c483`. The implementation is not yet
merged or deployed, so the September 25 runtime restart target is not claimed
as met and authoritative Splendid remains on the retained v5 hold/halt pending
exact-head CI, merge, deployment, and settled acceptance.

The governed transition accepts only the exact verified-flat v5 lineage, 88-row
canonical digest, projection parity, clean bidirectional accounting, flat
valuation, unchanged hard-risk baselines, and the retained Issue #222
administrative halt. It then releases only that exact validation hold/halt and
installs one process/file-locked coordinator around long/short entry,
partial-exit, and full-exit lifecycle boundaries. Durable intent receipts reject
duplicate partial exits across restart; post-execution canonical/accounting
checks halt on discrepancy. The canonical ledger now fails closed before legacy
state projection when its append fails, preventing an unledgered trade row. The
v5 accounting baseline now reconstructs from epoch starting cash rather than the
legacy $10,000 default. No canonical row or historical evidence is rewritten.

Focused regressions passed: 54 tests and 17 subtests covering exact pre-start
evidence, lineage and hard-limit preservation, long/short entry, partial/full
exit, restart persistence, duplicate rejection, canonical append failure,
projection discrepancy halt, and successor compatibility. Structural refactor
audit, architecture ownership contract, and architecture-debt regression gate
all pass against current main with no new debt; the exact diff also passes
whitespace validation. Repository validation passed and the committed exact head
implementation commit `fa881874e6a172224520118e805bdfb7a57d6107` passed the impact-aware mandatory
suite (139 tests) with exact-head Change Safety classification.

The local exact Gunicorn smoke reached the deferred bootstrap endpoint but did
not become ready inside its 90-second window. At 93.218 seconds the loader was
still alive in `legacy_wsgi_import`; four read-only benchmark downloads had
been rate-limited. This is recorded as a transient local smoke limitation, not
a pass and not a demonstrated application exception. The mandatory remote
exact-head smoke, remote CI, merge, deployment, and post-deploy acceptance
remain pending and must not be inferred from the other green local results.

No production operation occurred: the v5 hold/halt was not manually changed,
`/paper/run` was not called, immutable accounting/state/history/day-peak/recovery
evidence was untouched, and no strategy, sizing, hard-risk, live, order, or AI
authority changed. Issue #202 and the frozen `hold_10d` candidate remain
unchanged.


## 2026-09-28 Issue #84 — PR #276 reconciliation and alternate-writer repair — IN PROGRESS

The one active repair path is PR #276. Its original head
`ca341e4f404b3f2bb4ee3f2c4dace5dd1fcdbd1d` was reconciled with the preserved
local implementation commits rather than overwritten. Reconciled implementation
checkpoint `2ac89f0c914671d00392811c9c7692e35f94f273` keeps the broader exact-v5
preconditions, canonical fail-close behavior, epoch-starting-cash accounting,
restart receipts and lifecycle tests while removing the duplicate earlier
restart module.

Fresh read-only Splendid evidence before any deployment remained flat at cash
`13429.13048559457` and equity `13429.13`, with 88 chain-valid canonical rows,
digest `f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`,
projection parity, complete clean accounting and the retained Issue #222 halt/
validation hold. The runner was healthy after market close. No forward trade or
session evidence was manufactured.

The review demonstrated an additional execution defect: the surge-queue preview
reported `can_execute=true` while the risk halt was active, and both surge batch
writers could mutate positions/cash before their canonical bridge completed.
The queue now fails closed on `risk.halted`. Core entry/partial/full boundaries
and both surge batch paths statically enter the same process/file-locked
coordinator; the queue coordinator encloses its canonical bridge, verifies the
exact multi-row canonical delta and accounting/state parity, and never restores
a stale snapshot after any canonical append. Focused coverage includes retained-
halt rejection, exact two-row batch commit, the real queue-to-canonical bridge,
zero-row rollback, restart duplicate rejection and long/short partial/full
lifecycle behavior.

Focused validation passes 64 tests plus 17 subtests. Exact-checkout impact-aware
Change Safety at the implementation checkpoint passed 165 tests; repository and
Railway validation, refactor/ownership/configuration checks and architecture-
debt regression pass with zero debt growth. The Change Safety selector now
explicitly requires the governed-restart suite for these runtime paths. Remote
exact-head workflows, exact Gunicorn smoke, merge, authoritative Splendid
deployment and settled activation acceptance remain pending; the previous
incomplete provider-rate-limited smoke is still not a pass.

No production state changed, no halt or validation hold was manually cleared,
`/paper/run` was not called, and no strategy, sizing, hard-risk, live, order or
AI authority changed. Next executable step: publish this reconciled head to PR
#276, require every exact-head check-run to pass, then merge and validate the
governed status plus canonical/accounting/sentinel/self-check surfaces without
forcing a paper cycle.


## 2026-09-29 Issue #84 — reconciled PR published; exact smoke blocked — IN PROGRESS

PR #276 remains the single repair path. The complete reconciled tree at local
head `fe628473ff4b09215c9d70fa884684103584f451` passed the focused Issue #84
pytest suite (10 tests), impact-aware Change Safety (165 unittest tests plus the
10 pytest regressions), repository validation, Railway configuration
validation, refactor/ownership/configuration audits, architecture-debt/no-growth
gate, Change Safety gate self-tests (19 tests), and exact diff whitespace check.
Because this runner had no GitHub HTTPS credentials, the authenticated Git-data
API published the identical tree as fast-forward PR head
`fc17c2b7305e49928c0f424d0b8769f32be1b6ae`; no local implementation was lost.

The exact Gunicorn workflow smoke was repeated in an isolated clean checkout
after installing the declared requirements. Gunicorn listened successfully,
but `/bootstrap-status` remained `loading` in `legacy_wsgi_import` with the
loader thread alive for the full 90-second readiness window. The runner also
reported `Control server error: [Errno 1] Operation not permitted`. This is a
concrete blocking gate, not a pass. Immediately after the branch update, GitHub
reported no workflow runs for the exact head, so PR #276 remains unmerged and
undeployed.

Issue #84 comment 5890973443 records the exact branch/head, validated repairs,
smoke failure and resumable next step. No production state, canonical evidence,
halt, validation hold, strategy, hard-risk limit, live authority, order
authority or AI authority changed, and `/paper/run` was not called. Resume by
obtaining or dispatching the mandatory exact-head workflows for `fc17c2b...`,
repairing any failure on this same PR, and merging only after the exact
Gunicorn smoke and every other required gate pass; then perform settled
read-only Splendid acceptance.

GitHub then created the exact-head runs. Repository validation, architecture
debt, the full refactor/ownership/configuration/state/runtime audit, and both
remote Gunicorn smoke steps passed. Change Safety alone failed after its 165
unittest regressions because the newly required focused suite invoked
`python -m pytest` but the workflow installed only production requirements and
therefore had no pytest module. The same repair path now installs pytest as an
explicit CI-only dependency and a gate self-test pins that requirement. Local
verification passed 20 gate self-tests, all 165 unittest regressions, and all
10 focused pytest regressions. Publish this repair, then require a completely
green exact-head rerun before merge; the prior failed run is not acceptance.


## 2026-09-29 Issue #84 — governed restart active; post-start evidence repair — IN PROGRESS

PR #276 exact head `2d6f7945c5424c43771dbad3afee4692a3c7fbbd`
passed Repository Safety, Architecture Debt, the full
Refactor/Ownership/Configuration/State/Decision/Runtime/Startup/Research audit,
and Change Safety, including both exact Gunicorn smokes and the newly selected
pytest regressions. It squash-merged as
`c450a9da553480cd6ea5bf2c2f93ef8bd2761e1c`; authoritative Splendid deployment
and the post-merge repository, daily-audit, refactor, Change Safety and exact
Gunicorn checks settled green.

The automatic read-only runtime capture bound the exact merge commit and reached
12/12 endpoints. It proved the governed restart `active/pass`, paper execution
enabled, validation hold false, risk halt false, post-start observations still
required, sentinel `quiet/pass` with zero incidents, self-check and daily audit
pass, flat cash/equity `13429.13048559457` / `13429.13`, 88 unchanged canonical
rows with digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`,
valid chain and projection parity, and complete clean accounting. No v5
execution row or trade exists yet; this is pre-execution lifecycle/restart/
accounting acceptance, not forward-trade evidence. No cycle was forced.

The same workflow then exposed a stale evidence-contract defect: its
pending-only cutover builder still required `validation_hold=true` and failed
after the governed release correctly set it false. A focused successor repair
now preserves the old held-state preflight path while emitting a read-only,
digest-bound post-start acceptance artifact for the exact reviewed decision,
epoch, unchanged ledger, flat accounting, released administrative controls and
active governed owner. It grants no production authority and retains
`post_start_forward_observations` as the sole remaining blocker. Local tests pass
53 cutover/canary cases, 20 Change Safety gate cases, exact replay of the
authoritative runtime artifact, and whitespace validation. Publish this repair
as the next bounded Issue #84 PR and require every exact-head gate before merge.


## 2026-09-29 Issue #84 — governed restart and post-start evidence accepted — ACTIVE TRIAL

PR #277 repaired the stale post-start evidence contract on the same bounded
Issue #84 path. Its exact head
`53bdfdbb2a659201a4ff65e17ad96b44bb2d41f3` passed Stable Paper Core v3 Stage
F, Repository Safety, Architecture Debt, Change Safety, and the full
Refactor/Ownership/Configuration/State/Decision/Runtime/Startup/Research audit.
Both mandatory exact Gunicorn smoke steps passed. PR #277 squash-merged as
`9f350546382ebd5ab2326e79c14f995fef7b5d26`.

The exact-merge main workflows also passed. Splendid deployment acceptance
settled for `9f350546382ebd5ab2326e79c14f995fef7b5d26`, and the automatic read-only
runtime job reached 12/12 endpoints before successfully building and uploading
the governed post-start acceptance artifact (workflow run `36575952791`,
artifact `11038161591`, ZIP digest
`sha256:1bcd86d8db17f81bb2a2f5aa10127a41b70347c3cae48941c300128226dc1e22`).

The artifact is bound to the exact deployed commit and proves:
- governed restart `active/pass` for decision
  `issue84-governed-paper-restart-2026-09-25` and the verified-flat v5 epoch;
- paper execution enabled, validation hold released, retained administrative
  risk halt released, and hard-risk limits preserved;
- self-check and daily audit pass, sentinel `quiet/pass` with zero incidents,
  and 12/12 read-only runtime endpoints reachable;
- flat cash/equity `13429.13048559457` / `13429.13` with no positions;
- 88 immutable canonical rows, valid chain and projection parity, and unchanged
  ledger digest
  `f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`;
- complete clean accounting and no canonical/state/history/day-peak rewrite.

The accepted artifact state is `active_pending_forward_observations`; its only
blocker is `post_start_forward_observations`. Evidence digest is
`902726abbefc98db1c282647b04a7c398b24e21c819fa6192114f1dc50b5a10d` and
decision digest is
`4b154a55d2814fd9370c1f500a80e47f711acba90d03a506efc1981a23d9b415`.
The evidence builder is read-only, observed but did not perform activation, and
grants no production, order, live, strategy, sizing, or AI authority.

Issue #84's bounded governed restart is therefore implemented, merged,
deployed, and accepted as an active paper trial. Do not force a cycle or claim
forward-trade acceptance: there is still no post-start execution receipt, and
ordinary market-driven forward observations remain required. Keep Issue #202
and `hold_10d` promotion frozen under `VALIDATION_POLICY.md`; the governed
restart does not relax any performance-promotion gate.


## 2026-09-30 Issue #84 — pre-append abort recovery-forensics successor — IN PROGRESS

PR #282 exact head `ea8d9856bbbfc0f589886337195d39dd23b97226`
passed every mandatory exact-head workflow, including both exact Gunicorn
smokes, and squash-merged as
`2ff5a1201db9b50144a04e72ec587c772f583eba`. The merge-head Repository
Safety (`36762833034`), Architecture Debt (`36762833114`), Change Safety
(`36762833090`) and Refactor/runtime (`36762833109`) gates passed; Splendid
deployed that exact commit successfully.

Settled read-only runtime acceptance did not pass. The research job
`110050289773` in run `36762833109` reached all 12 monitored endpoints and
proved the exact deployed commit, 88 chain-valid canonical rows with unchanged
digest `f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`,
projection parity, zero accounting coverage/economic issues, healthy runner and
market data, and the flat account at cash `13429.13048559457` / equity
`13429.13`. It also correctly showed the system halted with one sentinel
incident and reason `governed pre-append abort recovery evidence drift`; the
evidence builder rejected acceptance. No cycle was forced.

The governed restart endpoint supplied the missing diagnosis. PR #282's
fail-closed recovery latch replaced `restart.last_discrepancy` and its original
incident timestamp with its own `not_applicable` recovery diagnostic. That
diagnostic failed exactly `exact_preappend_abort_boundary`,
`exact_incident_time`, and `exact_entry_wrapper_error`, while its no-append,
canonical digest/row/chain/parity, flat-state, accounting and hard-risk checks
all passed. Issue #84 comment `5897148822` independently preserves the original
exact incident at `2026-09-29 08:49:52 CDT`, operation `entry`, intent
`0787369dd4481d57c6d73f944f3e14cb89f3088b80ea08e8fe464d95ccac2547`,
the exact wrapper `TypeError`, 88 canonical rows before/after and
`state_restored=true`.

The single active repair branch is `fix/issue84-preserve-recovery-forensics`.
It keeps future recovery failures in separate fields without overwriting the
historical discrepancy, accepts only the complete exact deployed PR #282
failure signature as a non-destructive successor, records the independent
incident reference, and rejects near matches. It also adds
`/paper/governed-v5-restart-status` to the mandatory read-only runtime snapshot
and raises the exact settled-endpoint requirement from 12 to 13. Focused tests
currently pass 37/37. Exact-head workflows, review, merge, deployment and
settled recovery acceptance are still pending and must not be inferred from
the local result.

No canonical/accounting/state/history/day-peak evidence was rewritten, no halt
was manually cleared, `/paper/run` was not called, and no live, AI, strategy,
sizing or hard-risk authority changed. Resume by committing and publishing this
same branch, recording its exact head in Issue #84, requiring every exact-head
gate, and only then performing settled read-only Splendid acceptance.


## 2026-09-30 Issue #84 — exact recovery active; acceptance contract mismatch — IN PROGRESS

PR #283 exact head `ca2d19bf66ed4052961afa8fe5bb1eef8bbbb610`
passed all four mandatory exact-head workflows, including both exact Gunicorn
smokes, and squash-merged as
`31df5830bcab6fbba112471b7c0f38bdfe4a0788`. All merge-head code gates and
both Gunicorn smokes passed, and Splendid accepted the exact merge deployment.

The governed successor then recovered exactly and non-destructively:
`status=active`, `overall=pass`, `risk_halted=false`, recovery mode
`pr282_failed_recovery_successor`, version
`governed-v5-preappend-abort-recovery-2026-09-30-v2-pr282-successor`, all
recovery checks true, historical discrepancy preserved/not rewritten, and
incident reference `issue-84-comment-5897148822`. The canonical ledger remains
88 rows with unchanged digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`,
valid chain and state parity; the account remains flat at cash
`13429.13048559457` and equity `13429.13`. Daily audit, accounting, market data,
runner and sentinel are clean; sentinel is quiet and binds exact merge commit
`31df5830...`.

Post-merge run `36778209521` nevertheless failed only at the evidence-builder
step after its 13-endpoint read-only capture succeeded. The exact error was
`CanaryInvariantError: runtime snapshot is incomplete or unsettled`: the
builder still hard-coded the old 12-endpoint count and still read governed
status indirectly from bootstrap instead of the newly mandatory direct
endpoint. This is an acceptance-contract defect, not a recovery/runtime defect
and not settled acceptance.

The single follow-up branch `fix/issue84-recovery-acceptance-contract` updates
the builder to require 13 endpoints, consume the direct governed status, and
bind post-start acceptance to the exact recovery version/mode/independent issue
reference, preservation flags and all-true recovery checks. It adds rejection
coverage for receipt drift. No cycle was forced, no execution occurred, and no
canonical/accounting/state/history/day-peak, strategy, sizing, hard-risk, live
or AI authority changed. Resume through focused tests and every exact-head gate;
do not claim settled acceptance until the builder succeeds after deployment.


## 2026-10-01 Issue #84 — governed recovery accepted; single-owner transaction — IN PROGRESS

PR #284 exact head `00cf8bf97d6144ec706cbbc1aef4ff073c3f8a2b`
passed every mandatory workflow, including both exact Gunicorn smokes, and
squash-merged as `db196dd8423f6e27e87d7142905524c8655a62f7`.
All merge-head code gates passed. Refactor/runtime run `36779557598` completed
successfully, including settled exact-head Splendid acceptance, the 13-endpoint
read-only capture, governed evidence builder, and artifact upload.

Artifact `11126529322` has ZIP digest
`sha256:0b68af825342e9f837ca9ece1bfa398cb6444f353acdf2797d2d1bf23ee62fc3`.
It binds exact deployed commit `db196dd...`, evidence/acceptance SHA
`d189aafaeeb9d55673692cbc9e5af7cb91bdd4e0d24b907e6c8d81c02a89d9dc`,
and decision SHA
`1aa6e614d6d9cd805c07b85d6f9dd1550e158266eb86b2525f81f8636d3d40ea`.
Its state is `active_pending_forward_observations`; the only blocker is
`post_start_forward_observations`, and the builder observed rather than
performed activation. Production authority remains false.

The exact governed recovery is active/pass with risk halt and validation hold
false. Recovery version
`governed-v5-preappend-abort-recovery-2026-09-30-v2-pr282-successor`, mode
`pr282_failed_recovery_successor`, incident reference
`issue-84-comment-5897148822`, historical discrepancy preservation and every
recovery check are accepted. The account remains flat at cash
`13429.13048559457` / equity `13429.13`; canonical ledger remains 88 rows,
chain-valid and parity-clean with unchanged digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.
Daily audit, accounting, risk, runner, market data and sentinel are pass/quiet.
Issue #84 comment `5932092317` records the durable acceptance checkpoint.

The restart recovery path is therefore settled. Forward observations remain
required evidence but are not a prerequisite for safe offline architecture
implementation. The active branch is
`fix/issue84-single-owner-transaction`. It adds a pure fail-closed transaction
that requires a typed, chain-valid canonical ledger append proof before
composing accounting projection, protected valuation, risk evaluation and
exactly one next StateStore revision. It performs no ledger append, state-file
write, runtime registration, order, live/AI action, strategy change or risk
limit change; production writer activation still requires a separately
reviewed cutover decision and settled acceptance. Focused tests currently pass
9/9. Continue through exact-diff inspection and every mandatory exact-head gate
before merge.


## 2026-10-01 Issue #84 — atomic transaction recovery journal — IN PROGRESS

PR #285 exact head `ba733c881d9f9ad76fccd3221869f6a2aa78b014`
passed every mandatory exact-head gate, including both exact Gunicorn smokes,
and squash-merged as `f7063fe2ce68a9c45c8d70cbc3f5963fa0e6e15e`.
All merge-head gates passed. Refactor/runtime run `36867526955` completed with
settled exact-deployment Splendid acceptance and artifact `11163819359` (ZIP
digest
`sha256:f07fa3a01c3060a107fe371eecff71075977199de274e06dd95c072e130767d9`).
The 13/13 read-only snapshot is PASS; sentinel is pass/quiet and binds the exact
merge commit. Governed v5 remains active/pass with paper execution enabled,
risk halt false and validation hold false. The account is flat at equity
`13429.13`; canonical ledger remains chain-valid at 88 rows with unchanged
digest
`f8ef69407af64f4c2eafc41bd95b9dcc01d0cea51d1aa577431c6f65367f0166`.
Acceptance SHA is
`ea92e20adaa5ad2d07ef117aabc925bed5434e71599ad0a62b846b99ea799a11`
and decision SHA is
`207d5706e41d20c39388107ba407916c78f1e259307b676ccbb5e01456a4a4c9`.
State remains `active_pending_forward_observations`; the only blocker is
`post_start_forward_observations`, and production authority remains false.
Issue #84 comment `5932374465` is the durable settlement record.

The active functional branch is
`fix/issue84-atomic-transaction-journal`. It adds a sandbox-only, unregistered
write-ahead journal for the reviewed single-owner transaction. Recovery is
fail-closed at the immutable ledger boundary: a prepared transaction with no
append is abandoned without state mutation; an exact settled append rolls
forward exactly one bound StateStore revision; a crash after the state commit
is idempotently recognized without creating another revision. The journal is
digest-bound, process-locked, rejects unrelated ledger/state boundaries and
never rewrites a canonical ledger row. It holds no production state, order,
live or AI authority. Focused transaction/journal and audit tests currently
pass. Continue through exact-diff inspection and every mandatory exact-head
gate before merge and settled read-only deployment acceptance.

## 2026-10-22 Issue #313 — price-integrity deployment blocked; evidence exclusion in progress

PR #314 merged as `46cc50394b0c8f0ca7a439289c9ce62e18a031e5`. Its merge-head
Repository Safety run `39672181445`, Architecture Debt run `39672181507`,
Change Safety run `39672181272`, and refactor-audit job in run `39672181513`
all passed; the Change Safety exact Gunicorn smoke passed. The same refactor
run's runtime job `119473262955` failed at the mandatory settled Splendid step
after timing out for the exact merge commit. A later scheduled read-only
snapshot (`39706329925`, artifact `12395560661`, ZIP digest
`sha256:da9c580235e6ab39dd201569f5ca599ca4b6654c34dc3062e4c844c9e58cffeb`)
was operationally healthy, but did not prove exact-head deployment. A fresh
direct read of `/paper/exit-price-integrity-status` still returned v3 with the
old 0.40–2.50 envelope, not PR #314's v4 0.667–1.50 guard. Therefore PR #314
is merged but not deployed or accepted; do not close that gate from the later
generic snapshot. No cycle was forced and no halt or evidence was changed.

The active follow-up branch is `fix/issue313-suspect-outcome-exclusion`, based
on exact current main `46cc5039...`. It preserves every immutable execution and
accounting row while partitioning suspect or unverifiable exit outcomes out of
performance/ML qualification. The concrete SNOW 310.80 short entry to 528.61
exit is retained as accounting history but classified inconclusive at ratio
1.7008. ML pre-3A observed-outcome, walk-forward, readiness, and weighting gates
fail closed when such an exclusion exists. The Change Safety selector now binds
this surface to the complete performance-integrity regressions. Focused local
tests pass 36/36; broader unittest discovery ran 411 tests and was blocked only
by ten missing-environment dependencies (`pytest`, `flask`, `yfinance`), which
the mandatory workflow installs. Exact-head CI, review, merge, deployment, and
settled runtime acceptance remain pending.
## 2026-10-23 Issue #313 — deployed exact head; bounded risk-warn acceptance repair

PR #315 passed every exact-head workflow at
`236da829129ea439510258e46b7ab6748b62e3a5` and squash-merged as
`4cd3ae975795dc609d9a67c8a5a4e98edca66d93`. All merge-head code gates also
passed (`39966263493`, `39966263892`, `39966263945`, and the refactor job in
`39966264119`). Runtime job `120457491985` proved the exact Splendid deployment:
13/13 endpoints reachable, sentinel quiet/pass with zero incidents and exact
generated commit `4cd3ae9...`, self-check pass, 141-row chain-valid canonical
ledger with clean projection parity and 53 current-epoch rows, accounting zero
coverage/economic issues, and a flat account at equity `12952.06`. Artifact
`12507716442` has ZIP digest
`sha256:78a8f76b2f0bf6bd741628dd559e012899dbca5b3586fcaaf79681362c7a692f`.

Settled governed acceptance nevertheless failed only at `daily_audit_pass`.
The daily audit was `warn` because the non-halting risk status reported 1.478%
intraday drawdown; risk halt was false, self-defense was clear, runner and
market data passed, the provider circuit was closed, and there were zero
unclassified requests. This is an acceptance-contract mismatch, not a code
deployment, accounting, ledger, price-integrity or runtime failure.

Branch `fix/issue313-safe-risk-warn-acceptance` narrowly permits `warn` only
for that bounded safe combination. Any audit failure, risk halt, self-defense,
runner error, market-data warning, open provider circuit or unclassified
request remains fail closed; every existing sentinel, exact-commit,
accounting, ledger, projection, epoch, recovery and hard-risk condition remains
unchanged. Thirty-five focused artifact and Change Safety tests pass. Replaying
the exact merge-head artifact now emits governed post-start acceptance with
`daily_audit_safe=true`; the only blocker is the already-established
`post_start_forward_observations`. Exact-head CI, review, merge, redeployment
and settled runtime acceptance are still required before Issue #313 is closed.

Issue #316 holds the separate scorecard checkpoint at remote branch
`feat/daily-performance-scorecard-20261023`, exact head
`c77a34efe655e98be779c99cfd2e895fa4a1187a`; resume it only after this repair
is accepted.

## 2026-10-23 Issues #313/#316 — exact deployment proven; risk-warn acceptance repair required

PR #315 exact head `236da829129ea439510258e46b7ab6748b62e3a5`
passed Repository Safety (`39792816332`), Architecture Debt
(`39792816400`), Change Safety including the exact Gunicorn smoke
(`39792816367`), and the refactor audit (`39792816285`). It squash-merged as
`4cd3ae975795dc609d9a67c8a5a4e98edca66d93`. All four merge-head code
workflows also passed (`39966263493`, `39966263892`, `39966263945`, and the
refactor job in `39966264119`).

The merge-head runtime job `120457491985` then proved the exact Splendid
deployment: 13/13 endpoints were reachable, sentinel was quiet/pass with zero
incidents and exact generated commit `4cd3ae9...`, self-check passed, the
141-row canonical ledger was chain-valid and projection-clean at 53 current
epoch rows, accounting had zero coverage/economic issues, and the account was
flat at equity `12952.06`. Artifact `12507716442` has ZIP digest
`sha256:78a8f76b2f0bf6bd741628dd559e012899dbca5b3586fcaaf79681362c7a692f`.
However, governed acceptance correctly remains open: the daily audit was
`warn` solely because risk reported a non-halting 1.478% intraday drawdown;
market data and runner passed, risk was not halted, and self-defense was clear.
The acceptance builder still required literal `daily_audit.overall=pass` and
failed `daily_audit_pass`. Repair that bounded acceptance-contract mismatch
without weakening any accounting, ledger, halt, sentinel, hard-risk or
deployment requirement, then repeat every exact-head gate and settled runtime
acceptance. Do not describe PR #315 as fully accepted before that succeeds.

Issue #316 owns the separate daily performance scorecard. The specialist's
bounded 2026-10-22 observation proves 4 entries, 3 final exits and 3 completed
matched lifecycles with matched realized P/L `-109.40`: PANW long `-0.62`, FPS
short `-75.68`, and TTMI short `-33.10`; MOD short remained open. The missing
session-close account snapshot means canonical daily P/L, unrealized P/L,
equity, exposure, fees and slippage are unknown, so the observation is
explicitly non-comparable and rolling 5/20 samples remain zero. The standalone
read-only scorecard builder preserves prior observations on correction, never
mutates source rows, does not infer P/L from balance changes, and keeps suspect
fills canonical while excluding them from eligible research. Fifty-eight
focused scorecard, Change Safety and performance-integrity regressions pass
locally. The one-variable `risk_off` short-admission cap is recorded only as a
hypothesis with full VALIDATION_POLICY gates; it has not started and is not a
promotion. Branch `feat/daily-performance-scorecard-20261023` is the durable
checkpoint; hold it behind the Issue #313 acceptance repair before PR review.

## 2026-10-24 Issues #313/#316 — correctness accepted; scorecard merged; one-variable research bounded

Issue #313 is settled at exact deployed main
`9b1e78622be5279a2aacbf4c97c07485e5f77d01`. Repository Safety
`39968447911`, Architecture Debt `39968447769`, Change Safety
`39968447858`, Stage F `39968447642`, and refactor audit
`39968447865` all passed; both exact Gunicorn smokes passed. Splendid and
runtime job `120465167617` passed. Runtime artifact `12508412973` has digest
`sha256:2b3d340cb336112a3df301cf29c10a29bb58d06ba469eab4ef90c1579f922d8c`.
It proves 13/13 endpoints, exact sentinel commit `9b1e786...`, sentinel
pass/quiet with zero incidents, self-check pass, 141 chain-valid canonical rows
with clean projection parity and 53 current-epoch rows, zero accounting
coverage/economic issues, no risk halt, and flat equity `12952.06`. The
bounded non-halting 1.478% risk warning now passes only through
`daily_audit_safe=true`; every accounting, ledger, halt, runner, market-data,
sentinel and exact-commit gate remained true. Governed state is
`active_pending_forward_observations`, with only
`post_start_forward_observations` remaining. No immutable evidence, strategy,
sizing, hard-risk limit, live or AI authority changed.

Daily scorecard PR #318 exact head
`5c5835355e660377bf1056333b8b2b5401f26a02` passed every exact-head PR gate,
including both Gunicorn smokes, and squash-merged as
`f3417292c633ecc65ae39942faf254f9997d5e84`. Every merge-head code gate also
passed, including both exact Gunicorn smokes. Refactor/runtime run
`40100655913` completed successfully with settled exact-head Splendid
acceptance; runtime artifact `12563001313` has digest
`sha256:b70aa70943ccf24a20f751691713b9af61a5942366cf52692fba2d246f0ba50a`.
The scorecard is read-only and keeps 2026-10-22 explicitly
incomplete/non-comparable: four entries, three
final exits, three matched lifecycles and matched realized P/L `-109.40`;
MOD remained open and no provable session-close account, equity, exposure or
cost snapshot exists. Rolling comparable 5/20 samples remain zero.

The single performance specialist then evaluated the predeclared one-variable
candidate: cap new `risk_off` short lifecycles at one per session while
holding ranker, sizing, exits and cost model constant. The result is
`insufficient_evidence`, not improvement: zero complete comparable same-epoch
sessions; no exact ordered `risk_off` admission rows with net-after-cost
outcomes; unknown fees/slippage; no research/holdout partitions; and absent
sample, duration, regime, concentration, stress, walk-forward and forward-shadow
gates. The Oct. 22 FPS+TTMI combined `-108.78` after MOD is hypothesis
motivation only. Branch `research/issue316-risk-off-short-cap-20261024` adds a
fail-closed, isolated static-admission evaluator, focused tests and a dated
evidence record; it never synthesizes fills or changes runner authority.
Validate its exact diff and all exact-head gates before review. The next
executable performance step is to repair/collect the specifically missing
ordered admission plus net-after-cost source coverage, then rerun the same
predeclared baseline/candidate without retuning.


## 2026-10-26 Issue #321 — fail-closed session evidence adapter — IN PROGRESS

Exact accepted main at session start is
`a5f42663dda1ef73e05fb8c7a080cf09043f5db6`; no competing PR was open. The
prior completed market session remains Friday 2026-10-23 and is already
preserved by the merged scorecard. Monday activity is in progress and is not a
completed-session scorecard.

The bounded source audit proves the exact missing coverage rather than assuming
more observations will solve it. Existing trade-journal snapshots are bounded
timestamped observations, not session-close receipts: they have no close
window contract, direct epoch identity, canonical daily P/L, persisted gross
exposure or cost coverage. Canonical plus state-primary execution rows can
prove gross executed lifecycles and execution order, but there is no exact
fees/slippage ledger and no complete durable ordered rule-admission universe.
Latest-cycle scanner rows remain insufficient for all-day causation. The
`risk_off` cap experiment therefore remains `insufficient_evidence`; no policy
or promotion state changed.

Branch `fix/session-performance-evidence-adapter` adds a pure archived-JSON
adapter. It verifies the complete canonical hash chain, requires one-to-one
execution-ID joins to state-primary journal rows, enforces Chicago session and
accounting epoch, groups partial and final exits into one lifecycle, exposes a
close observation only inside a declared window, preserves suspect paths while
excluding them from eligible research, and refuses net-after-cost output unless
every joined execution has explicit fees and slippage. It labels the only
currently provable ordering as `executed_admission_order_only`, declares the
complete entry universe unavailable, and cannot promote a candidate. It does
not import the runner or write runtime/accounting/history state. Twelve focused
adapter and scorecard regressions plus compile and exact-diff checks pass
locally. Mandatory exact-head CI, review, merge, deployment and settled
acceptance remain pending.

Next executable step: publish the focused Issue #321 PR, run every exact-head
gate including the exact Gunicorn smoke, and merge/deploy only if all required
checks pass. After acceptance, use a digest-bound archived artifact as adapter
input; missing close or cost sources must remain explicit rather than inferred.


## 2026-10-28 Issues #324/#325 — emergency broker/runtime stabilization checkpoint

All strategy features, ML promotion, performance optimization and optional
architecture work are frozen. Exact current main is
`92c23ed45ea9abcf074956bb37d326239de47768`. PR #323 was closed unmerged as
nonessential; its evidence branch remains preserved.

Read-only runtime evidence collected 09:00–09:03 CDT proves both Railway
services deploy the same code but are independent internal simulation writers
to separate volumes. Clean is `dazzling-dedication / Clean / Trading-bot`,
state `/data/state.json`; Splendid is
`splendid-creativity / production / web`, state `/app/data/state.json`.
Both internal auto-runners are enabled at 300-second intervals. Clean is flat
at equity/cash `-26064.31`, halted, daily-audit FAIL, with 193 accounting
coverage issues and 18 canonical current-epoch executions missing from the
mutable state projection; its canonical ledger is not authoritative for new
executions. Clean's latest internal execution is
`e746b3e674654f9199402c8904df1f43` at 2026-08-14T13:51:07Z. Splendid is
flat at equity/cash `12879.85`; sentinel, audit, accounting, canonical chain
and projection, risk, runner and market data pass. Its ledger is authoritative
for internal executions. Splendid's latest execution is
`9c87c9a3f3d44fb4ad8729cc078fee85`, a PLTR short exit at
2026-10-27T15:03:18Z.

Exact-SHA source inspection proves the deployed application is an internal
simulator: the entry/exit functions only update internal portfolio state and
append internal execution rows. Current runtime source has no Alpaca SDK
import/client, broker REST endpoint, or submit/place/create-order call path.
The Alpaca dependency is declared but unused by runtime code; no other tracked
broker integration was found. The retired GitHub paper runner is manual-only
and performs no HTTP request. Consequently neither current Railway runtime can
be identified as the source of the user-observed Alpaca PAPER positions from
the available evidence. Those six broker positions do not match either flat
runtime.

Broker identity remains the blocking gap: neither runtime exposes a broker
account fingerprint, broker positions/open orders or broker order/client IDs,
and the connected Alpaca surface is market-data-only. Do not compare broker
and internal P/L, claim a single brokerage writer, or stop Clean. Obtain
read-only Alpaca PAPER account fingerprint (non-secret hash), positions, open
orders, recent order IDs/client IDs/timestamps and fills, then match them
one-to-one to journal/execution IDs or list explicit exceptions. Until then the
brokerage writer is unassigned and blocked. The proposed internal single-writer
boundary is Splendid; Clean remains evidence-only/consolidation-candidate, but
both continue internal cycles today.

Acceptance before any Clean compute stop: prove PAPER endpoint and non-secret
account identity; match broker orders/fills/positions against named ownership;
separate broker from simulation reporting; recheck SHA, risk, accounting,
ledger and runner; prove no other credential consumer/order writer; measure the
Railway monthly cost baseline and savings; preserve/export Clean deployment
configuration; retain its volume; and prove rollback can reattach the volume.
Only then propose an operator-reviewed Clean compute stop and duplicate
auto-deploy disable. Never delete the project/volume or rotate credentials as
a blind first action.

One route named `/paper/runtime-controls-repair-status` unexpectedly performs
an atomic rewrite of `runtime_controls.json`. It was called once on each
service while inspecting permission boundaries. Both calls reported successful
rewrites with no trading action, no canonical/history edit, and no strategy,
threshold, sizing, risk, live or ML authority change. It is not an
observational endpoint and must not be called again for evidence capture. No
`/paper/run`, EOD report, reset, close-all, service, volume, credential,
halt-clear or broker action was performed.

Issue #324 comment 6471095866 holds the detailed map and acceptance checklist.
Issue #325 comment 6471096281 records milestone accountability: 34 days remain
to the 2026-12-01 hard review. Next executable step is direct read-only Alpaca
PAPER account/order/position evidence and exact order-to-execution matching.

## 2026-10-29 Issues #324/#325 — Alpaca screenshot reconciliation narrows ownership gap

Emergency stabilization remains the only objective; no strategy, ML, research,
merge, deployment, service, credential, volume or automation change was made.
Exact repository main and both runtime deployments remain
`92c23ed45ea9abcf074956bb37d326239de47768`.

Three user-supplied Alpaca screenshots were inspected as read-only broker
evidence. `IMG_2415.png`
(`sha256:7f2a8eddbdec4eff4a4e4f97bb602ddea794982188b9146813c6db826d48a283`)
explicitly says Paper Trading and shows the Open-orders filter with zero rows.
`IMG_2413.png` and `IMG_2414.png`
(`sha256:35656864fe80795757d0239ad24d710d5198aecf6b9a7a5038d1306a1e12ab2f`
and
`sha256:ff0a72cc85cfaad9aed51b3df9ad764afda0921468a3e5b7d763cee79364238a`)
show the same separate broker context: current equity `169719.66`, cash
`45969.45`, long market value `123936.11`, short market value `-185.90`
and last-close equity `169712.09`. No account number or credential was
captured or recorded. The user separately reports that Alpaca shows no trades
after 2026-04-22. This is useful first-party attestation, but the screenshots
do not expose the all-orders export, order/client IDs, fills or a non-secret
account fingerprint, so the exact broker writer remains unassigned.

The 09:01–09:06 CDT read-only runtime refresh strengthens separation rather
than proving broker ownership. Clean is still flat at `-26064.31`, halted,
with its 300-second runner active but entry-blocked; its audit still fails with
193 coverage issues, 18 state-projection omissions and a non-authoritative
current ledger. Its latest internal execution remains
`e746b3e674654f9199402c8904df1f43`. Splendid is flat at `12876.37`,
with its 300-second runner active and capable of new internal entries. Its
audit passes: 159 chain-valid ledger rows, 71 current-epoch rows, zero
accounting coverage/economic issues and exact state parity. Since the prior
checkpoint it added 18 internal execution rows; the latest is
`72f24a8d09f4426c938b5fb6892d0bdd`, a RIOT long
`market_regime_protection` exit. The broker screenshots and user-reported
2026-04-22 last-trade boundary therefore do not match these current internal
execution IDs. At this exact SHA, the tracked runtime has no broker submit
path, so these are internal-simulation executions, not evidence of Alpaca
orders.

Current safe boundary: Splendid is the sole proposed owner of the internal
simulation ledger; Clean is a halted evidence-preservation/consolidation
candidate. This is not yet an accepted single broker writer. Clean still runs
read-only/blocked cycles, Splendid still writes internal simulation evidence,
and an external Alpaca API consumer cannot be excluded until read-only broker
order history and connected-client evidence are obtained. Do not stop Clean,
disable auto-deploy, rotate keys or compare broker/internal P/L yet.

Acceptance remains fail closed:

1. Export/read the Alpaca PAPER all-orders and fills history with immutable
   order ID, client order ID, status and timestamps; derive only a non-secret
   account fingerprint.
2. Match every broker position and fill to a named writer and internal
   execution ID, or record an explicit exception; separately prove zero open
   broker orders.
3. Confirm no other API-key consumer or broker integration can submit orders.
4. Recheck exact deploy SHA, risk, accounting, canonical chain/projection and
   runner state for both runtimes.
5. Capture the Railway monthly cost baseline and expected Clean savings;
   export Clean deployment/volume attachment configuration and prove rollback.
6. Only after 1–5 pass, submit an operator-reviewed proposal to stop Clean
   compute while retaining its volume and disabling duplicate auto-deploy.

There are 33 days to the 2026-12-01 hard review. The next executable step is
the read-only Alpaca PAPER all-orders/fills export plus connected API-client
inventory. If that cannot be obtained through the current tools, the exact
user-only action is to export those records from Alpaca without changing or
revoking credentials; no pause or consolidation is claimed.

## 2026-10-30 Issues #324/#325 — paper endpoint and account fingerprint bound, key ownership still open

Emergency stabilization remains the only objective. Exact repository main and
both deployments are still
`92c23ed45ea9abcf074956bb37d326239de47768`; no merge, deployment,
service, runner, credential, volume, halt, strategy, ML, research or
automation mutation was performed.

Two new user-supplied screenshots add a non-secret broker identity and
dependency boundary without exposing credentials. Alpaca profile screenshot
`IMG_2420.png`
(`sha256:d12f0803f3033b09e22f16e57bf6962676759969213fdfeeb176902ea7987ee7`)
shows a distinct Paper Account whose identifier is recorded only as the
one-way, truncated fingerprint `sha256:9870d64de4a2fa5e`; its paper API
endpoint is `https://paper-api.alpaca.markets/v2`. The same page separately
shows Alpaca's live endpoint, but no live-account identity or live order
evidence was captured. Railway Clean screenshot `IMG_2421.png`
(`sha256:3d0c68e6e0d281260e30a670c53623cef48ae01f9c438439bc7f48f6307fd47a`)
shows `ALPACA_BASE_URL` configured to the paper endpoint family and masked
Alpaca key variables plus an `AUTO_TRADING` variable. No secret value was
read, copied or recorded.

This proves Clean is configured with paper-broker credentials and a paper
endpoint, but it does **not** prove those masked keys belong to the displayed
paper account and does not prove Clean submitted any order. Current exact-SHA
source still has no runtime Alpaca client or broker-submit path, and both
deployment-info surfaces declare `places_orders=false`. A focused repository
history check cannot resolve the 2026-04-22 ownership boundary because the
available Git history begins on 2026-09-08; no April deployment/source commit
is present locally to inspect. Historical Clean ownership therefore remains an
explicit exception, not an inference.

Read-only runtime observations at 08:49–08:57 CDT remain unchanged in all
material identity fields. Clean is flat at `-26064.31`, halted and
entry-blocked while its 300-second runner continues; latest internal execution
is still `e746b3e674654f9199402c8904df1f43`. Splendid is flat at
`12876.37`, not halted, with its 300-second runner capable of internal
entries; latest internal execution remains
`72f24a8d09f4426c938b5fb6892d0bdd`. There are no new internal executions
since the 2026-10-29 checkpoint. The prior exact-SHA accounting/ledger audit
remains reusable because deploy SHA and execution boundaries are unchanged:
Clean failed with 193 coverage issues and 18 state-projection omissions;
Splendid passed with 159 chain-valid rows, 71 current-epoch rows, zero
coverage/economic issues and exact projection parity.

Single-writer boundary remains proposed, not accepted: Splendid is the sole
intended internal-simulation writer; Clean is a halted
evidence-preservation/consolidation candidate. Broker ownership remains
unassigned because the paper account fingerprint is not cryptographically
bound to Clean's masked keys and there is no all-orders/fills export or API
client inventory. Do not stop Clean, disable auto-deploy, rotate keys or
compare broker/internal P/L.

Acceptance checklist remains fail closed:

1. Obtain read-only PAPER account/order/fill data using the account fingerprint
   above; capture immutable order ID, client order ID, status and timestamps.
2. Bind the masked Clean credential set to the fingerprint without revealing
   secrets, then match every fill and current position to a named writer and
   internal execution ID or an explicit exception.
3. Obtain an Alpaca connected-client/key-usage inventory or equivalent audit
   proving no other submitter, and independently confirm zero open orders.
4. Recheck both runtime SHAs and risk/accounting/ledger/runner state.
5. Measure Railway monthly cost, export Clean configuration/volume attachment,
   and prove retained-volume rollback before any stop proposal.

There are 32 days to the 2026-12-01 hard review. Next executable step is a
read-only Alpaca PAPER API account/orders/fills call using already configured
credentials through an approved, non-logging path, or an Alpaca-generated
order/activity statement if API access cannot be safely exposed. No broker
pause or consolidation is claimed.

## 2026-10-31 Issues #324/#325 — April source recovered; historical broker writer still unassigned

Emergency stabilization remains the only objective. Repository `main`, Clean,
and Splendid all remain at exact SHA
`92c23ed45ea9abcf074956bb37d326239de47768`. No merge, deployment,
service, runner, credential, volume, halt, strategy, ML, research or automation
mutation was performed.

GitHub's remote commit collection resolves the prior local-history limitation:
ten repository commits from 2026-04-22 through 2026-04-23 were retrieved and
their exact `app.py` blobs inspected. The latest is
`03bc3413ef740253e2e8df1338bec0353cffd979` at
2026-04-23T02:48:27Z; the sequence includes
`de8da15ede5729a2c39e7cf98d3a7eec7cbf3ecc` through that commit.
None of the ten files contains an Alpaca import/client, broker endpoint,
`submit_order`, `create_order`, `place_order`, APCA credential use or other
broker-submit call. The latest tree contains only `Procfile`, `app.py`,
`requirements.txt` and `runtime.txt`; `app.py` imports yfinance and mutates an
in-memory `portfolio`, while `alpaca-trade-api` is only an unused dependency in
`requirements.txt`. Its exposed routes are internal dashboard/status/metrics
surfaces. This strongly excludes the repository code visible for the reported
2026-04-22 broker activity as an Alpaca writer.

That is source evidence, not historical deployment evidence: no Railway
deployment record currently binds Clean's 2026-04-22 running deployment to one
of those exact commits, and no Alpaca all-orders/client-order-ID export is
available. Therefore historical broker ownership remains unassigned; manual
orders, another service, or another API-key consumer remain explicit possible
exceptions. Do not infer Clean placed the Alpaca orders merely because its
current environment has masked Alpaca variables.

Read-only runtime observations at 09:01–09:03 CDT show both deployments still
declare `places_orders=false` and the same exact SHA. Clean remains flat at
`-26064.31`, halted and entry-blocked; its latest internal execution remains
`e746b3e674654f9199402c8904df1f43`. Splendid is now an active internal
simulation context with one DELL short position, equity `12897.85`, cash
`12243.665477`, and unrealized P/L `6.90`. Its Oct 30 internal cycle added
ALAB/DELL/COHR entries and exits/partial exits; the retained DELL path begins
with entry `73a529ef23804cfba4d3fb32922158d2` and partial exit
`adcbcd3d48424d4ca5a0ef326eb447f6`. These are internal ledger IDs, not
broker order IDs. Weekend runner attempts correctly skipped because the market
was closed.

Because Splendid's execution boundary changed, its compact daily audit was
rerun read-only. It passes with 166 chain-valid ledger rows, 78 current-epoch
rows, exact state projection parity, zero accounting coverage/economic issues,
and a reconstructed open DELL position matching state. Clean's prior audit was
not redundantly rerun because its SHA and execution boundary remain unchanged;
its recorded 193 coverage issues and 18 projection omissions still apply.

The ownership boundary remains proposed, not accepted: Splendid is the sole
intended internal-simulation writer; Clean is a halted evidence-preservation
candidate; the Alpaca PAPER writer is unassigned. Independent paper-order
generation cannot be ruled out until the configured Clean key is bound to the
non-secret paper-account fingerprint and the Alpaca all-orders/fills plus
key/client-usage inventory are reconciled.

Acceptance remains fail closed:

1. Obtain a read-only Alpaca PAPER all-orders/fills export with immutable order
   ID, client order ID, status and timestamps; independently confirm open-order
   count.
2. Bind Clean's masked key set to `sha256:9870d64de4a2fa5e` without revealing
   secrets, then match each broker fill/position to a named writer/internal ID
   or an explicit exception.
3. Obtain historical Railway deployment evidence for 2026-04-22 and an Alpaca
   key/client-usage inventory; prove no other submitter can act.
4. Recheck both runtime SHAs and risk/accounting/ledger/runner state at the
   consolidation decision boundary.
5. Measure Railway monthly cost, export Clean configuration/volume attachment,
   and prove retained-volume rollback before any stop proposal.

There are 31 days to the 2026-12-01 hard review. The next executable step is
the Alpaca-generated PAPER order/activity statement plus historical Railway
deployment record and key-usage/client inventory. If unintentional paper-order
generation cannot be excluded, the operator-controlled pause remains: identify
the actual submitter first, capture pre-state, pause only that submitter with
its documented control, and verify no new broker orders; no pause is claimed.

## 2026-11-02 Issues #324/#325 — historical Alpaca PAPER submitter found in repository

Emergency stabilization remains the only objective. This checkpoint explicitly
corrects and supersedes the 2026-10-31 source conclusion: that run inspected
only the final ten April 22–23 revisions, after the broker path had already
been removed. Expanding the same focused GitHub history inspection to the
preceding revisions found an actual Alpaca PAPER client and order-submission
path. No runtime, service, credential, volume, runner, halt, strategy, ML,
research, deployment or automation mutation was performed.

The source ownership window is now bounded:

- Commit `8a7ab523dbae55e8c77a1e5762e24bb707354e90` at
  2026-04-10T21:17:59Z introduced Alpaca credentials, the paper endpoint and an
  `/auto_trade` route capable of `api.submit_order`. Its initial safeguards
  depended on `AUTO_TRADING_ENABLED` and optional request confirmation.
- Multiple later commits retained real Alpaca PAPER submit calls. The latest
  exact inspected submit-capable revision is
  `c24fd2b482257fb60dbede38fa77d833c6d4da31` at
  2026-04-22T01:59:04Z (2026-04-21 20:59:04 CDT). It reads
  `APCA_API_KEY_ID`/`APCA_API_SECRET_KEY`, hard-codes the paper endpoint,
  starts a daemon scheduler on process import, calls `run_bot()` every 300
  seconds, reads broker account/positions/latest trades, and submits market
  buy orders with day time-in-force. Its risk path can also submit market sell
  orders to liquidate all positions.
- That revision has no broker market-clock gate, no open-order deduplication
  and no position deduplication in `run_bot()`. Its universe includes CRWD,
  PANW and MSFT, three of the six positions later visible in the user's Alpaca
  PAPER account. This is strong source-level evidence that a main deployment
  using the configured keys could independently place paper orders.
- Commit `82cee66fbf322e95234bfa1160bbfab8d1f12238` at
  2026-04-22T02:03:42Z removed `run_bot`, the scheduler, liquidation and both
  submit calls while retaining an Alpaca client. Commit
  `3dc611493a4be1e0e730d77d3cc2cf7b962160ab` at
  2026-04-22T02:09:47Z removed the Alpaca import/client and APCA credential use.
  The later ten revisions inspected on Oct 31 therefore correctly lacked a
  broker path but did not represent the earlier submit-capable window.

Inference, not yet accepted fact: Clean/main auto-deploy is now the leading
historical Alpaca writer candidate because the exact repository source had a
paper submitter, its scheduler interval matches the later Clean architecture,
and Clean is provisioned with masked Alpaca variables. The final submit-capable
commit landed after the regular session and could have created day orders for
the following session; removing the code minutes later would not by itself
cancel already accepted broker orders. This timing can explain a final Alpaca
trade dated 2026-04-22, but only the broker order `submitted_at`, client/order
ID and Railway deployment SHA can prove it. The source universe explains only
CRWD/PANW/MSFT directly; SNOW/ARM/NFLX remain unmatched exceptions. Manual
orders or another API consumer still cannot be excluded.

Current runtime read-only evidence at 09:06–09:11 CST remains separate from
the historical broker context. Repository `main`, Clean and Splendid all
remain exact SHA `92c23ed45ea9abcf074956bb37d326239de47768`, and both current
deployment surfaces declare `places_orders=false`. Clean remains flat at
`-26064.31`, halted and entry-blocked, with latest internal execution
`e746b3e674654f9199402c8904df1f43`. Splendid continued internal simulation:
it closed DELL short for `23.97`, closed ANET short for `-5.45`, and opened a
SOUN long at `4.265` under execution ID
`8cc8ff5d43b744cbaea338d135220b09`. Snapshot equity is `12913.97`, cash
`11627.181`, with only SOUN open. These are internal executions, not Alpaca
orders.

Because Splendid's boundary changed, its compact audit was rerun read-only and
passes: 170 chain-valid ledger rows, 82 current-epoch rows, exact state
projection parity, zero accounting coverage/economic issues, reconstructed
cash/equity/open SOUN matching state, risk and runner PASS. Clean's exact SHA
and execution boundary remain unchanged, so its recorded 193 coverage issues
and 18 state-projection omissions remain the current evidence without a
redundant full audit.

The safe boundary remains fail closed. Splendid is the current internal-only
simulation writer; Clean is a halted evidence-preservation candidate whose
historical main lineage is now a credible Alpaca PAPER writer candidate. No
current broker writer is accepted and no service is stopped. Before
consolidation:

1. Retrieve Alpaca PAPER all-orders/fills with order ID, client order ID,
   `submitted_at`, fill time, status and symbol. Specifically match the Apr
   10–22 source window and list SNOW/ARM/NFLX as exceptions until proven.
2. Retrieve Clean Railway deployment history for
   `8a7ab523...`, `c24fd2b...`, `82cee66...` and `3dc61149...`, including start
   and settle times, to bind the submit-capable source to the running service.
3. Bind Clean's masked credential set to paper-account fingerprint
   `sha256:9870d64de4a2fa5e` without revealing secrets and obtain Alpaca
   key/client-usage inventory; independently confirm current open orders.
4. Recheck both current SHAs, positions, runner, risk, accounting and ledger at
   the consolidation decision boundary; keep broker and simulation P/L
   separate.
5. Measure Railway monthly cost, export Clean configuration/volume attachment,
   and prove retained-volume rollback before proposing a Clean compute stop or
   duplicate auto-deploy disable.

There are 29 days to the 2026-12-01 hard review. If broker ownership cannot be
proven through the current tools, the exact operator action is read-only:
capture Alpaca order-detail screenshots for the April orders including order
ID/client order ID/submitted/filled timestamps, and capture Railway Clean
deployment entries for the four boundary commits. Do not reveal credentials.
If unintentional paper submission remains possible, pause only the identified
submitter with its documented control after pre-state capture and verify no new
orders; no pause is claimed here.

## 2026-11-03 Issues #324/#325 — Railway status binds the submit-capable revision to Clean

Emergency stabilization remains the only objective. GitHub commit-status
evidence now resolves the historical runtime assignment left open on Nov 2:
the exact final Alpaca PAPER submit-capable revision ran on Clean, while its
contemporaneous Splendid deployment failed. No runtime, service, credential,
volume, runner, halt, strategy, ML, research, deployment or automation mutation
was performed.

The exact deployment sequence is:

- `c24fd2b482257fb60dbede38fa77d833c6d4da31`, the final inspected revision
  containing Alpaca PAPER `submit_order` calls and the import-started scheduler,
  received Railway **SUCCESS** for `dazzling-dedication - Trading-bot` at
  `2026-04-22T01:59:56Z`. The status target identifies the same Clean project,
  service and environment IDs exposed by today's runtime, and deployment
  `be304d7c-cc62-47cc-a384-e8b570c356f5`. Splendid's deployment for this exact
  commit **FAILED** at `2026-04-22T02:00:09Z` (deployment
  `1fc1b59e-baad-4c59-8baf-ee4e150cec51`).
- `82cee66fbf322e95234bfa1160bbfab8d1f12238`, which removed `run_bot`, the
  scheduler, liquidation and both submit calls, reached Clean **SUCCESS** at
  `2026-04-22T02:04:17Z` (deployment
  `777877a8-7629-491e-9341-2ce60f53c776`); its Splendid deployment failed.
  Clean therefore had a bounded 4 minute 21 second successful-deployment window
  on the final submit-capable source before the submit path removal settled.
- `3dc611493a4be1e0e730d77d3cc2cf7b962160ab`, which removed the Alpaca client
  and APCA credential use, reached Clean **SUCCESS** at
  `2026-04-22T02:10:20Z` (deployment
  `4e95b877-9535-47b0-a2c7-8d4adafe4ae7`) and Splendid success one second
  earlier. Clean retained the non-submitting Alpaca client for a further 6
  minutes 3 seconds before that removal settled.

This establishes Clean as the historical runtime owner of the exact
submit-capable source, not merely a candidate. It does **not** prove that a
particular broker order or fill was submitted: the scheduler calls `run_bot()`
before its first 300-second sleep, so one immediate attempt was possible, but
no retained runtime log or broker order ID proves that the attempt completed or
submitted. The successful deployment began after regular hours; accepted day
orders could have remained for Apr 22 even after code removal. Splendid's failed
deployment excludes it as the running owner of this exact submit-capable
revision. The GitHub deployments REST collection was unavailable through the
connector, but commit statuses provided the exact Railway service/environment,
settle time and deployment target; this scoped endpoint limitation does not
invalidate the status evidence.

Read-only runtime observations at 09:02–09:05 CST keep current contexts
separate. Clean and Splendid both run exact SHA
`92c23ed45ea9abcf074956bb37d326239de47768` and declare
`places_orders=false`. Clean remains flat at `-26064.31`, halted and
entry-blocked, with latest internal execution
`e746b3e674654f9199402c8904df1f43`. Splendid continued internal simulation
and was flat at the observation: equity/cash `12975.08`, canonical realized P/L
today `30.68`, with three completed trade paths today (SNDK `-0.79`, STX
`-5.00`, LITE `+36.47`; prior partial exits are not counted as separate
completed trades). Latest internal execution is
`cab83753537f4b8ca04e7496c1bacf99`. These are internal ledger executions, not
broker orders.

Splendid's execution boundary changed, so its compact audit was rerun
read-only. It passes at `2026-11-03 09:05:34 CST`: 180 chain-valid ledger rows,
92 current-epoch rows, exact state projection parity, zero accounting coverage
or economic issues, reconstructed flat state matching cash/equity, risk PASS
and runner PASS. Clean's exact SHA and execution boundary remain unchanged, so
its recorded 193 accounting coverage issues and 18 state-projection omissions
remain the applicable evidence without a redundant audit.

The explicit ownership boundary is now:

- **historical Alpaca submit-capable runtime:** Clean, verified at exact source
  and successful Railway deployment;
- **current internal-simulation writer:** Splendid, verified read-only and
  currently healthy;
- **current broker writer:** none in current repository runtime code, but an
  external/manual/API-key consumer cannot be excluded without current Alpaca
  order and key-client evidence;
- **broker fill ownership:** still unaccepted until immutable broker IDs bind
  each fill to Clean or an explicit exception.

Consolidation remains fail closed. Acceptance requires:

1. Alpaca PAPER all-orders/fills for the Apr 10–22 window with order ID, client
   order ID, `submitted_at`, fill time, status and symbol, plus current open
   order count. Match each to Clean or record an explicit exception.
2. Bind Clean's masked credential set to paper-account fingerprint
   `sha256:9870d64de4a2fa5e` without revealing secrets and obtain Alpaca
   key/client-usage inventory. Source coverage directly explains only
   CRWD/PANW/MSFT; SNOW/ARM/NFLX remain unresolved exceptions.
3. Confirm no other current submitter can act; if this cannot be proved,
   recommend an operator-controlled pause only after identifying the submitter
   and capturing pre-state. No pause is claimed.
4. Recheck exact SHA, positions/open orders, risk, accounting, ledger and runner
   state at the consolidation decision boundary, preserving broker and
   simulation P/L as separate contexts.
5. Measure Railway monthly cost, export Clean configuration and volume
   attachment, and prove retained-volume rollback before proposing a Clean
   compute stop or duplicate auto-deploy disable.

There are 28 days to the 2026-12-01 hard review. The next executable step is a
read-only Alpaca PAPER order/activity export and key/client inventory. The
minimum operator capture is order-detail evidence for the Apr 21–22 orders,
including immutable order/client IDs and submitted/filled timestamps, without
revealing account numbers or credentials. No Clean stop, auto-deploy change or
single-writer acceptance is authorized yet.

## 2026-11-04 Issues #324/#325 — historical local rows cannot prove broker fills

Emergency stabilization remains the only objective. Focused inspection of the
exact submit-capable Clean source resolves how its local evidence must be
interpreted. No runtime, service, credential, volume, runner, halt, strategy,
ML, research, deployment or automation mutation was performed.

Commit `c24fd2b482257fb60dbede38fa77d833c6d4da31` creates one
`alpaca_trade_api.REST` client pointed at the hard-coded PAPER endpoint and has
only two submit paths: market/day buys from `run_bot()` and market/day sells
from drawdown liquidation. It does not pass a `client_order_id`, inspect or
persist the returned order object, query order status/fills, or expose an order
history route. Immediately after `api.submit_order(...)` returns, it records a
six-field SQLite row in relative-path `trading.db` containing UTC attempt time,
symbol, side, quantity, the pre-submit `get_latest_trade()` quote and strategy.
Broad exception handlers silently discard submit or data failures. Therefore:

- a recovered `trading.db` row can show only that the code reached a submit
  attempt and returned without raising; it cannot prove broker acceptance,
  immutable order identity, fill, status or execution price;
- its recorded price is a latest-trade quote, not a broker fill price, and must
  never be used to reconcile or fabricate broker P/L;
- absence of a row does not prove absence of an attempt because failures were
  swallowed; and
- because no explicit client-order namespace was supplied, there is no
  source-generated identifier that can be deterministically joined to Alpaca.
  Reconciliation must start from Alpaca's immutable order/fill records and use
  submitted time, symbol, side and quantity as corroborating attributes, with
  ambiguity retained explicitly.

The exact source universe is CRWD, CAT, MDB, NET, AMD, PANW, ZS, MSFT, SHOP and
ROKU, and entries are buy-only. It can directly explain the direction and
symbols CRWD/PANW/MSFT among the six reported broker positions, subject to
broker-order proof. SNOW/ARM/NFLX remain outside this source universe and must
remain explicit manual/other-client/other-version exceptions. The current
tracked repository still lists `alpaca-trade-api` as an unused dependency, but
focused source search finds no Alpaca import or order call and no IBKR, Tradier,
Robinhood, Schwab or other broker adapter. Repository validation explicitly
classifies broker-submit names as forbidden. This excludes another tracked
current-code broker path; it does not exclude an external service, manual
orders, untracked code or another credential consumer.

Read-only runtime observations at 08:53–08:59 CST show both deployments still
on exact SHA `92c23ed45ea9abcf074956bb37d326239de47768`, with unchanged
deployment identities and `places_orders=false`. Clean remains flat at
`-26064.31`, halted and entry-blocked; latest internal execution remains
`e746b3e674654f9199402c8904df1f43`. Splendid added one internal MU short entry
at `838.26`, execution `c8c4cb0c020146878ac2525f6a12758f`; snapshot equity
is `12980.60`, cash `12001.94525`, unrealized P/L `5.53`. This is an internal
simulation execution, not an Alpaca order.

Because Splendid's boundary changed, its compact audit was rerun read-only at
`2026-11-04 08:59:53 CST`. It passes with 181 chain-valid ledger rows, 93
current-epoch rows, exact state projection parity, zero accounting coverage or
economic issues, reconstructed MU position/cash/equity matching state, and
risk/runner/market-data PASS. Clean's exact SHA and execution boundary remain
unchanged, so its recorded 193 accounting coverage issues and 18 state
projection omissions remain applicable without a redundant audit.

Ownership remains fail closed: Clean is verified as the historical runtime
owner of submit-capable source; Splendid is the current internal-simulation
writer; individual Alpaca fills and the current no-other-writer assertion are
not accepted. The acceptance checklist is refined, not relaxed:

1. Export Alpaca PAPER Apr 10–22 all-orders/fills with immutable order ID,
   broker-generated client order ID, submitted/accepted/filled/canceled times,
   side, quantity, status and fill price; independently record current open
   order count.
2. For each order, compare submitted time/symbol/side/quantity to the bounded
   Clean deployment and source universe. Treat a match as corroboration, not a
   deterministic join; retain ambiguous and unmatched records explicitly.
3. Bind Clean's masked keys to paper-account fingerprint
   `sha256:9870d64de4a2fa5e` without revealing secrets and obtain key/client
   usage evidence. Resolve SNOW/ARM/NFLX separately.
4. Confirm no external submitter can act. If that cannot be proved, capture
   pre-state and recommend an operator-controlled pause only for the identified
   submitter; no pause is claimed.
5. At the consolidation decision boundary recheck exact SHA, broker positions
   and open orders, internal positions, risk, accounting, ledger and runner;
   preserve broker and simulation P/L as separate contexts.
6. Measure Railway monthly cost, export Clean configuration and volume
   attachment, and prove retained-volume rollback before proposing a Clean
   compute stop or duplicate auto-deploy disable.

There are 27 days to the 2026-12-01 hard review. The next executable step
remains the Alpaca-generated PAPER order/activity export plus key/client usage
inventory. A recovered Clean `trading.db` is optional corroborating attempt
evidence only and must not be treated as the broker ledger. No consolidation,
pause or single-writer acceptance is claimed.

## 2026-11-05 Issues #324/#325 — Alpaca screenshots prove API orders but contradict the final Clean revision

Emergency stabilization remains the only objective. Eight user-supplied Alpaca
PAPER order-table screenshots (`IMG_2455.png` through `IMG_2462.png`) were
inspected read-only and hashed locally; the SHA-256 checksum-manifest digest is
`818d6a84ac09b43a678727125ee345c67348713b0bb181a0a3c876b4460bb353`.
They materially narrow the ownership question without changing any runtime,
service, credential, volume, runner, halt, strategy, ML, research, deployment
or automation state.

Every visible broker row is a market order with status `filled` and source
`access_key`. This is independent evidence that the displayed orders were
submitted by an API-key consumer rather than through the manual dashboard.
The screenshots do not expose immutable order ID or client order ID and do not
identify which service held the key, so they cannot yet establish a
deterministic runtime-to-order join.

The dominant Apr 22 group contains at least 24 distinct visible filled rows,
all showing submitted time `Apr 22, 2026, 03:01:15 AM`. Representative rows
include NVDA sell 78, AVGO sell 1, ARM buy 85, PANW buys 12/100/1, CRWD buys
1/4, MSFT buys 5/1, AMD sell 154, NFLX sells, META sell 25, INTC sell 327 and
SNOW buy 100. Fill times cluster between 08:30 and 08:33 AM. The table itself
does not state its display timezone; ownership conclusions below therefore do
not rely on timezone conversion.

This Apr 22 group is incompatible with the exact final Clean revision
`c24fd2b482257fb60dbede38fa77d833c6d4da31` as a complete explanation:

- the group is at least six times the revision's four-entry-per-cycle cap;
- it mixes buys and sells in one submitted-time group, while the revision's
  entry path is buy-only and its only sell path liquidates all open positions
  after a drawdown trigger;
- NVDA, AVGO, ARM, NFLX, META, INTC and SNOW are outside that revision's
  ten-symbol entry universe; and
- the shared submitted time is later than the successful Clean removal of the
  submit path (`82cee66...` at `2026-04-22T02:04:17Z`) and Alpaca client
  (`3dc61149...` at `2026-04-22T02:10:20Z`) if the dashboard uses either UTC
  or a United States local timezone. The source incompatibilities stand even
  if the dashboard timezone is not one of those.

The screenshots also show an older access-key sequence: INTC buy 327 submitted
Apr 21 13:22:09 and sell 9 submitted 13:21:58, INTC buy 9 and AVGO buy 1 near
09:07, plus NVDA buy 78, META buy 25 and AMD buys 73/81 on Apr 13. Focused
history inspection found an earlier Alpaca-PAPER implementation at
`ff8069701902d4e1d56448ff035f4c868e23a3ca`: it supports both long and short
entries, manages both directions, and includes NVDA/AMD/META/AVGO/NFLX/INTC in
its universe. GitHub commit status binds that exact commit to a successful
Clean deployment (`dazzling-dedication - Trading-bot`, deployment
`12250b02-5487-4f0b-a1be-dda64d1498ca`) while Splendid failed it. This makes
Clean a credible historical API-key consumer for the Apr 13/21 symbol set, but
still not a proven order owner: that implementation has a three-position cap,
checks that the market is open, does not provide a client-order namespace and
does not retain broker IDs. Symbol overlap and a successful deployment are
corroboration, not a fill join.

The corrected ownership map is therefore:

- **historical API-key consumer:** Clean is verified to have run multiple
  Alpaca PAPER submit-capable revisions, including the mixed-direction April
  implementation and the bounded final revision;
- **Apr 22 broker batch owner:** an unidentified `access_key` consumer,
  earlier revision or external process. The final Clean revision is excluded
  as a complete source and must not be credited with this batch without new
  broker/key evidence;
- **current internal-simulation writer:** Splendid;
- **current broker writer:** none in tracked current runtime code, but active
  external/untracked key consumers and current Alpaca open orders remain
  unverified.

Read-only runtime observations at 09:03–09:06 CST show both services have
advanced together to exact main SHA
`78d36138198eeec0895ecef998539467e4943edb`; both deployment-info endpoints
declare `places_orders=false`. Clean remains flat at `-26064.31`, halted and
entry-blocked. Splendid holds internal-simulation MU and MTZ shorts, with
equity `13151.38`, cash `11673.959501518026`, unrealized P/L `171.38`, and a
profit-guard entry pause. These are not broker positions. Splendid's compact
audit passes at `2026-11-05 09:06:28 CST`: 186 chain-valid ledger rows, 98
current-epoch rows, exact state-projection parity, zero accounting coverage or
economic issues, reconstructed MU/MTZ state matching the account, and
risk/runner/market-data PASS. Clean's retained accounting and ledger failures
remain a separate context.

Consolidation remains fail closed. Acceptance now requires this smaller,
explicit checklist:

1. Export Alpaca PAPER order details for the Apr 13–22 rows with immutable
   order ID, broker/client order ID, submitted/accepted/filled/canceled times,
   side, quantity and status; record current broker positions and open-order
   count from the same dated source.
2. Obtain masked Alpaca key/client usage evidence and bind each key fingerprint
   to a service or explicit exception without revealing account numbers or
   credentials. Treat the Apr 22 03:01 batch as unresolved until this is done.
3. Match broker orders/fills/positions against candidate runtime rows and
   deployment windows. Preserve unmatched records; never infer fill prices or
   P/L from local attempt rows.
4. At the decision boundary verify exact deployed SHA parity, risk,
   accounting, canonical-ledger parity, runner permissions and rollback state,
   while keeping broker and simulation reporting source/date separated.
5. Measure Railway monthly cost and prove Clean configuration plus persistent
   volume retention/restore before proposing a Clean compute stop or duplicate
   auto-deploy disable.

There are 26 days to the 2026-12-01 hard review. Because no evidence yet proves
that all API-key submitters are inactive, the precise operator-controlled
pause recommendation is unchanged: first identify the active key consumer and
capture broker/service pre-state; then pause only that submitter through its
documented writer control (or revoke only its key after dependency and rollback
verification), and confirm no new orders. No pause, stop, credential change,
consolidation or single-writer acceptance is claimed. The next executable step
is the immutable Alpaca order-detail/client-key export for the Apr 22 batch,
not another strategy or architecture change.

## 2026-11-06 Issues #324/#325 — Clean deployment family explains the missing ARM/SNOW source path

Emergency stabilization remains the only objective. The focused action was to
test the unresolved Apr 22 `access_key` batch against the complete nearby
submit-capable source/deployment lineage rather than only the final revision.
No runtime, service, credential, volume, runner, halt, strategy, ML, research,
deployment or automation mutation was performed.

Nine successive April 21 revisions contain Alpaca PAPER submit calls and a
universe that includes ARM and SNOW. Every one received a successful Railway
status for Clean (`dazzling-dedication - Trading-bot`) and a failed status for
Splendid (`splendid-creativity - web`):

- `704a34e478a9f9663c3ebfb67545de45d24d7070`
- `0912cb7c8e00954736403c66e6aa983053c4c296`
- `2f25136962a162a4761c6e83f68a589269d454a7`
- `3c7569708b34592097d9d9e403dec9cfd96f1564`
- `0997200bb7f718729d29ef4b950dd71f48a7d932`
- `6f1096ddf525224c795e9e1047512894f0cd8431`
- `b83e403d70c9524eae009fe0ef0b2ae9ba15f106`
- `ab7bb485f4dfbd7294a942bee084fe4da77140fb`
- `5e1414ebb00c9d1a9f26c7e23e5dc85a962a6f1a`

The sequence spans source commits from 16:55:13 through 18:12:06 CDT. The
first and last Clean deployment IDs are
`d2dcbddb-a145-4467-9800-ac8b005e6c7f` and
`6de37584-cd1d-4ef8-a9e0-5d46d73a0273`. Each inspected revision uses the
hard-coded `https://paper-api.alpaca.markets` endpoint, reads APCA credentials,
starts a scheduler during module import, invokes `run_bot()` before its first
300-second sleep, and has neither a broker-market-clock gate nor an
`AUTO_TRADING` gate. Each sets `MAX_POSITIONS = 5`; the family supports market
buys and market sells through entry, trailing-stop, rotation and, in some
revisions, short logic. Across the family its universe covers the screenshot
symbols including ARM, SNOW, NVDA, AVGO, AMD, META, INTC, NFLX, MSFT, PANW and
CRWD.

None of these revisions queries or deduplicates open orders, supplies a
`client_order_id`, or persists the returned broker order. Rapid successful
redeploys could therefore start a fresh immediate scheduler nine times and
submit overlapping pending orders before positions or orders were visible to a
new process. A five-entry cap applies per process cycle, not across the deploy
sequence, and sell paths can add further orders. This is a concrete mechanism
capable of producing more than the 24 visible Apr 22 rows and resolves the
previous source-universe objection for ARM/SNOW. The immediately following
`ce24a544f9b72bf6d199fa5604531cc572eb5b5d` at 18:19:27 CDT retained the
universe/scheduler but no longer submitted orders; it also succeeded only on
Clean (deployment `8cb9d9c5-b412-4282-80df-8237ee182904`).

This does not complete broker attribution. The screenshots' shared submitted
time `Apr 22, 2026, 03:01:15 AM` has no displayed timezone and is not yet bound
to an individual deployment/order attempt. The screenshots omit immutable
order and client-order IDs. The user's statement that no manual trades were
placed is retained as operator attestation and makes an automated API consumer
the expected source, but it is not independent key-to-service evidence. Clean
is now the only tracked, successfully deployed runtime family proven capable
of the full symbol/direction pattern; another untracked/external consumer of
the key cannot yet be excluded.

Fresh read-only runtime evidence keeps current contexts separate. At
09:01–09:06 CST, Clean and Splendid both remain on exact main SHA
`78d36138198eeec0895ecef998539467e4943edb` and both declare
`places_orders=false` and `read_only=true`. Clean remains flat at
`-26064.31`, halted and entry-blocked. Its 09:06:58 compact audit remains FAIL
with 193 accounting coverage issues, 50 economic issues, 18 state rows missing
from the canonical projection, parity false, and risk/self-defense latched;
the runner itself is active and PASS. No halt was cleared.

Splendid closed the internal-simulation MU short under execution
`d446a3eebd604431a0c98f947a502d43` for `+104.37` and the MTZ short under
execution `3c8ddf5913f54c1fa9accb6c41445412` for `+70.94`; these are internal
ledger executions, not broker orders. At 09:05:49 CST Splendid was flat at
cash/equity `13155.30757677119` / `13155.31`. Its compact audit passes with
188 chain-valid ledger rows, 100 current-epoch rows, exact state-projection
parity, zero accounting coverage/economic issues, reconstructed flat state,
and risk/runner/market-data PASS.

The explicit owner boundary is now:

- **historical tracked broker-capable runtime:** Clean, verified across the
  exact full-symbol revision family and successful deployments;
- **Apr 22 batch attribution:** strongly consistent with repeated Clean
  redeploys, but not accepted order-by-order without broker IDs/timezone and
  key-client evidence;
- **current internal-simulation writer:** Splendid, healthy and currently
  flat;
- **current broker writer:** none in tracked current code; current Alpaca
  positions/open orders and other key consumers remain unverified.

Consolidation remains fail closed. The acceptance checklist is:

1. Obtain immutable Alpaca PAPER order/client IDs and timestamp timezone for
   Apr 13–22, plus a dated current broker position and open-order count.
2. Bind the masked key/client usage to Clean's nine deployment IDs or retain an
   explicit external/unmatched exception; never expose credentials or account
   numbers.
3. Match broker orders/fills/positions to submitted time, symbol, side and
   quantity plus any recovered local attempt rows. Do not invent missing fills
   or combine broker and simulation P/L.
4. At the decision boundary verify exact SHA parity, order permissions,
   risk/accounting/canonical-ledger state, rollback, and source-dated reporting.
5. Measure Railway monthly cost and prove Clean configuration plus persistent
   volume retention/restore before proposing a Clean compute stop or duplicate
   auto-deploy disable.

There are 25 days to the 2026-12-01 hard review. The exact blocker is private
broker/key evidence unavailable through the connected Alpaca market-data tool:
immutable order/client IDs, timestamp timezone, current open orders and
key-client usage. The safe operator-controlled action remains read-only capture
of those fields. If a still-active unintentional submitter is identified,
capture pre-state and pause only that writer through its documented control (or
revoke only its key after dependency/rollback verification), then confirm no
new broker orders. No pause, stop, credential change, consolidation or
single-writer acceptance is claimed.

## 2026-11-14 Issues #324/#325 — visible Alpaca PAPER order inventory normalized

Emergency stabilization remains the only objective. This run converted the
eight preserved Alpaca PAPER order-table screenshots, `IMG_2455.png` through
`IMG_2462.png`, from representative examples into a row-level visible-order
inventory. No service, runner, halt, variable, credential, order, volume,
deployment, strategy, ML, research or automation state was changed.

At 09:00 CST, GitHub main, Clean and Splendid still matched exact SHA
`78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged and both declared
`places_orders=false`. Only each runtime's read-only
`/paper/deployment-info` endpoint was called.

The screenshots contain 33 unique, fully readable filled market-order rows:
25 in the Apr 22 queued batch, four additional Apr 21 rows and four Apr 13
rows. One Apr 22 CRWD row appears again at the top of the older-page capture;
it is counted once. Every row shows source `access_key`. The normalized
inventory is:

| session shown | asset | side | quantity | average fill | submitted at (dashboard) | filled at (dashboard) |
| --- | --- | --- | ---: | ---: | --- | --- |
| Apr 22 | NVDA | sell | 78 | 200.545513 | 03:01:15 AM | 08:33:01 AM |
| Apr 22 | AVGO | sell | 1 | 406.51 | 03:01:15 AM | 08:31:16 AM |
| Apr 22 | ARM | buy | 85 | 181.00 | 03:01:15 AM | 08:30:54 AM |
| Apr 22 | PANW | buy | 12 | 176.586667 | 03:01:15 AM | 08:32:21 AM |
| Apr 22 | CRWD | buy | 1 | 456.33 | 03:01:15 AM | 08:31:26 AM |
| Apr 22 | MSFT | buy | 5 | 425.574 | 03:01:15 AM | 08:32:06 AM |
| Apr 22 | MSFT | buy | 1 | 425.63 | 03:01:15 AM | 08:30:24 AM |
| Apr 22 | CRWD | buy | 1 | 457.90 | 03:01:15 AM | 08:31:46 AM |
| Apr 22 | AMD | sell | 154 | 289.44987 | 03:01:15 AM | not visible in preserved crop |
| Apr 22 | NFLX | sell | 1 | 92.95 | 03:01:15 AM | not visible in preserved crop |
| Apr 22 | CRWD | buy | 4 | 456.695 | 03:01:15 AM | not visible in preserved crop |
| Apr 22 | CRWD | buy | 1 | 456.00 | 03:01:15 AM | 08:30:20 AM (later overlapping capture) |
| Apr 22 | MSFT | buy | 5 | 425.17 | 03:01:15 AM | not visible in preserved crop |
| Apr 22 | PANW | buy | 100 | 176.9235 | 03:01:15 AM | not visible in preserved crop |
| Apr 22 | PANW | buy | 1 | 176.95 | 03:01:15 AM | not visible in preserved crop |
| Apr 22 | MSFT | buy | 1 | 426.22 | 03:01:15 AM | not visible in preserved crop |
| Apr 22 | META | sell | 25 | 673.2312 | 03:01:15 AM | 08:31:03 AM |
| Apr 22 | NFLX | sell | 1 | 92.94 | 03:01:15 AM | 08:30:41 AM |
| Apr 22 | INTC | sell | 327 | 68.14 | 03:01:15 AM | 08:32:51 AM |
| Apr 22 | CRWD | buy | 4 | 456.2825 | 03:01:15 AM | 08:32:46 AM |
| Apr 22 | SNOW | buy | 100 | 152.1433 | 03:01:15 AM | 08:32:43 AM |
| Apr 22 | PANW | buy | 1 | 176.40 | 03:01:15 AM | 08:30:39 AM |
| Apr 22 | NFLX | sell | 1 | 93.44 | 03:01:15 AM | 08:31:48 AM |
| Apr 22 | PANW | buy | 12 | 176.1825 | 03:01:15 AM | 08:32:45 AM |
| Apr 22 | CRWD | buy | 1 | 455.89 | 03:01:15 AM | 08:30:32 AM |
| Apr 21 | INTC | buy | 327 | 66.10 | 01:22:09 PM | 01:22:11 PM |
| Apr 21 | INTC | sell | 9 | 66.13 | 01:21:58 PM | 01:21:59 PM |
| Apr 21 | INTC | buy | 9 | 67.28 | 09:07:02 AM | 09:07:02 AM |
| Apr 21 | AVGO | buy | 1 | 397.76 | 09:07:01 AM | 09:07:02 AM |
| Apr 13 | NVDA | buy | 78 | 186.355 | 08:30:47 AM | 08:35:00 AM |
| Apr 13 | META | buy | 25 | 628.1572 | 08:30:47 AM | 08:36:35 AM |
| Apr 13 | AMD | buy | 73 | 245.481233 | 08:30:47 AM | 08:35:56 AM |
| Apr 13 | AMD | buy | 81 | 246.25 | 03:00:43 AM | 08:30:59 AM |

The Apr 22 batch therefore contains 17 visible buys totaling 335 shares and
eight visible sells totaling 588 shares. These are broker order quantities,
not matched trades or P/L. All 25 rows share the exact displayed submission
time already bound through the detailed NVDA record to
`2026-04-22T08:01:15Z` (03:01:15 CDT). Six Apr 22 rows still lack a visible
fill timestamp because `IMG_2458.png` ends at the submitted-at column. Only the
NVDA row has an immutable order ID and exact `created_at`; the other 24 Apr 22
rows and all eight older rows remain unmatched to journal/execution IDs.

This inventory strengthens the historical Clean-lineage classification without
overstating it. The Apr 22 symbols, directions and quantities are consistent
with the nine rapidly deployed Clean submit-capable revisions; all relevant
Splendid deployments failed. It does not cryptographically exclude another
consumer of the same PAPER key, establish current open-order/position state,
or reconcile broker fills to the Clean or Splendid internal ledgers.

Acceptance checklist status:

| gate | status on 2026-11-14 |
| --- | --- |
| authoritative broker versus simulation source/date | explicit; Alpaca PAPER screenshots remain separate from both internal ledgers |
| matched orders/fills/positions | 1/33 visible orders has immutable ID/created-at binding; 32 remain exceptions; current positions/open orders unavailable |
| risk/accounting/ledger checks | current deployment identity observed; Clean's historical WARN/FAIL evidence remains unresolved and no state-mutating audit was called |
| deployed SHA parity | accepted for observation: main, Clean and Splendid all `78d3613…` |
| rollback/durable evidence | screenshot digest and GitHub checkpoints retained; Railway volume backup/restore proof still unavailable |
| cost impact | unmeasured; no compute-stop proposal is allowed yet |

There are 17 days to the 2026-12-01 hard review. The next executable step is
the same narrowly defined blocker: obtain an authenticated read-only Alpaca
Trading API/order-detail export for all 33 visible rows plus current positions,
current open orders and a masked account/key-client fingerprint. Use each
order's `created_at` to match exact Clean deployment windows and retain every
unmatched row as an exception. Railway volume backup/restore and measured cost
evidence remain required before any Clean compute-stop proposal. No pause,
stop, cancellation, credential change, backup, restore, deployment,
consolidation or current single-writer acceptance is claimed.

## 2026-11-07 Issues #324/#325 — historical Tradier path bounded; no tracked current broker submitter

Emergency stabilization remains the only objective. The focused action was to
enumerate other tracked broker integrations and determine whether any current
or historical Railway path could independently place orders. No service,
credential, volume, runner, halt, strategy, ML, research, deployment or
automation mutation was performed.

The scan covered 547 locally available commit objects: 213 reachable from
current refs and 334 retained unreachable objects. It found no tracked
Robinhood or Interactive Brokers implementation. It did find a historical
Tradier integration in 83 successive `App.py`/`app.py` snapshots from
2026-04-09 17:24:45 through 2026-04-10 02:25:11 CDT. Every snapshot used the
production endpoint `https://api.tradier.com/v1`; none used the Tradier sandbox.
Each defined a `requests.post` option order using `buy_to_open`, a limit price,
day duration and an OTOOCO-style stop/profit structure.

That order function was not reachable from the deployed application in any of
the 83 snapshots. Each contained exactly one `place_trade(` occurrence, which
was the function definition itself. There was no scheduler. The `/webhook`
route performed signal/ML checks and returned `ready` but never called
`place_trade`; the Procfile ran only `python app.py`. Therefore the repository
proves historical Tradier order-capable code and credential-variable consumption,
but does not prove any Tradier order submission. Direct external import/use and
retained Railway credentials cannot be excluded without authenticated
configuration evidence.

GitHub/Railway combined statuses independently show 82 of the 83 Tradier
revisions had deployment status records. Fifty-four succeeded on Clean and 53
succeeded on Splendid; the first successful revision was
`0088321fac60bb24fdc355344783c5ddaef7ecbb` at 17:31:35 CDT, and the last was
`3d818b57981c117a2999450a78bb45c54bf22053` at 02:25:11 CDT. The last deployed
successfully to both services (Clean deployment
`67a9b079-f5dc-4da3-aa9b-4976510d9f89`; Splendid deployment
`b03c1484-b3fb-4e9b-b59a-37bf6c9088b9`). The next inspected revision,
`482e1221c9ebf999c621f0b80fd3901f45982e36` at 02:53:50 CDT, removed the
Tradier endpoint/order function and also deployed successfully to both services
(Clean `f93e30fd-b051-4fb4-b065-f6696011290f`; Splendid
`58af7dfb-7ead-4770-b7f6-0460c2049044`). This bounds the tracked Tradier code
window to Apr 9-10 and excludes it as the source of Alpaca `access_key` fills.

Current main still includes the `alpaca-trade-api` package dependency, but a
focused source scan found no current provider import, Alpaca/Tradier endpoint,
or broker submit/place/send/create-order call outside tests and repository
safety scanners. The package alone is not execution authority. At 09:03:06-10
CST, fresh read-only deployment-info from both runtimes remained on exact main
`78d36138198eeec0895ecef998539467e4943edb`, with `places_orders=false`.
Clean deployment `e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` had both been running since Nov 5; no
new deployment or code divergence was observed.

Authenticated private evidence remains unavailable in this run. The connected
Alpaca tool exposes market data only, and the direct Alpaca PAPER dashboard
opened at a login screen. Railway configuration also opened at a login screen.
Because this automation is non-interactive, no credential request or login was
initiated. No credential value, account number or secret was read or printed.
This is a scoped access blocker, not evidence that no broker orders, positions,
open orders or retained credentials exist.

The owner boundary is now:

- **historical tracked Alpaca PAPER submitter:** Clean's Apr 21 full-symbol
  revision family, strongly consistent with the Apr 22 batch but still missing
  order-by-order IDs/timezone;
- **historical tracked Tradier code:** present Apr 9-10 across both Railway
  projects, production endpoint but dead/uninvoked in all inspected snapshots;
- **current tracked broker submitter:** none in exact current code;
- **current internal simulation writer:** Splendid;
- **untracked/external broker writer and current broker state:** still
  unverified until private Alpaca and masked Railway configuration evidence is
  available.

Consolidation remains fail closed. Acceptance requires:

1. Read-only Alpaca PAPER immutable order/client IDs and timezone for Apr 13-22,
   plus dated current positions/open orders and a masked account fingerprint.
2. Masked key/client usage binding for the Alpaca key and presence/absence only
   of retained Tradier credential variables in Clean and Splendid.
3. Broker-order/fill/position matching to Clean deployment attempts or explicit
   exceptions, without combining broker and simulation P/L.
4. Exact SHA/order-permission parity plus risk, accounting, canonical-ledger,
   reporting and rollback checks at the consolidation decision boundary.
5. Railway cost baseline and proof that Clean configuration and persistent
   volume remain recoverable before proposing a compute stop or auto-deploy
   disable.

There are 24 days to the 2026-12-01 hard review. Concrete progress: the “other
broker integration” question is no longer unknown for tracked repository
history, and the Tradier path is bounded as historical and uninvoked. The exact
remaining blocker is authenticated private account/configuration evidence. The
next executable action is a read-only Alpaca order/state export or authenticated
dashboard capture plus masked Railway variable-name/configuration capture. No
pause, stop, credential change, consolidation, live-order claim or single-writer
acceptance is claimed.

## 2026-11-09 Issues #324/#325 — unchanged deployment identity; new internal rows bounded

Emergency stabilization remains the only objective. This run performed only
read-only GitHub and public-runtime checks. No service, credential, volume,
runner, halt, strategy, ML, research, deployment or automation state was
changed.

At 09:04–09:05 CST, GitHub main, Clean and Splendid all remained on exact SHA
`78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged and had both been
running since November 5. Both deployment-info responses continued to declare
`places_orders=false`; the compact status responses were read-only and reported
zero internal positions. These application declarations do not prove the
current Alpaca PAPER open-order count, key-client inventory or absence of an
external credential consumer.

Clean remained flat at cash/equity `-26064.308324919723` / `-26064.31`, with
the daily-loss halt and self-defense latch still active. Its 09:05:44 compact
audit remained FAIL: 193 accounting coverage issues, 50 economic issues, 18
canonical rows missing from state, projection parity false, and risk halted.
The runner remained enabled/PASS but entry-blocked by the retained safety
controls. No halt was cleared.

Splendid remained a separate internal simulation and was flat at cash/equity
`13124.874992017432` / `13124.87`. Its canonical ledger advanced since the
November 7 checkpoint from 188 total / 100 current-epoch rows to 192 total /
104 current-epoch rows. The newly visible bounded lifecycle pairs were the
internal WULF short entry `3c5fe83e985e4b97920881d2457afd7d` and exit
`13104cd436b2434cbef3bda19d01d99c`, and the internal WDC short entry
`17e8431b69ac4bc3a31edcb53f066e50` and exit
`8821035526c94b65a1fa7e9bfc3f539b`. They are canonical internal simulation
executions, not Alpaca broker order IDs. Splendid's 09:05:50 compact audit
passed with exact state-projection parity, zero accounting coverage/economic
issues, chain-valid authoritative ledger, clean risk/runner/market data and no
open internal position.

The explicit owner boundary is unchanged:

- historical tracked Alpaca PAPER submitter: Clean's April 21 full-symbol
  revision family, strongly consistent with the April 22 batch but not joined
  order-by-order;
- current tracked broker submitter: none in exact current source;
- current internal simulation writer: Splendid;
- current broker state and untracked/external credential consumers: unverified.

Consolidation remains fail closed. Before any Clean compute-stop proposal:

1. Capture source-dated Alpaca PAPER immutable order/client IDs, timestamp
   timezone, masked account fingerprint, current positions and open orders.
2. Bind masked key/client usage to Clean or retain explicit unmatched/external
   exceptions; record only variable names/presence, never secrets.
3. Match broker orders, fills and positions to Clean deployment attempts or
   explicit exceptions without mixing broker and simulation P/L.
4. Recheck exact SHA/order permissions, risk, accounting, canonical-ledger,
   reporting and rollback evidence at the decision boundary.
5. Obtain authenticated Railway usage/billing evidence for a monthly cost
   baseline and prove Clean configuration plus persistent-volume retention and
   restore before proposing compute stop or duplicate auto-deploy disable.

There are 22 days to the 2026-12-01 hard review. Concrete progress is a bounded
fresh-state checkpoint: no deployment or declared order-authority change was
observed, while four new Splendid internal ledger rows were identified and kept
separate from broker evidence. Alpaca order-by-order ownership, current broker
positions/open orders, masked key-client binding, Railway credential presence,
broker/internal reconciliation, cost reduction and single-writer acceptance
remain open. The exact blocker is authenticated private Alpaca and Railway
account/configuration/usage evidence. The next executable step remains a
read-only Alpaca order/state export plus masked Railway variable-name and
usage/cost capture. If an unintentional submitter is identified, capture pre-
state and pause only that verified writer through its documented control, then
confirm no new broker orders. No pause, stop, credential change, consolidation
or single-writer acceptance is claimed.

## 2026-11-10 Issues #324/#325 — Clean volume dependency and rollback boundary mapped

Emergency stabilization remains the only objective. This run advanced the
evidence-retention/rollback gate required before any Clean compute-stop
proposal. It performed source inspection plus read-only GitHub and
`/paper/deployment-info` checks only. No service, credential, volume, backup,
runner, halt, strategy, ML, research, deployment or automation state was
changed.

At 09:03 CST, GitHub main, Clean and Splendid still matched exact SHA
`78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged and both continued to
declare `places_orders=false`. Only deployment-info was called. This is
deliberate: exact current source wraps many `/paper` status, journal, report and
risk views with a post-response `trade_journal.mirror_state(...)` hook, so a
nominally informational view can write journal/status files. Runtime reads must
not be described as observational unless the selected endpoint avoids that
wrapper or its write behavior is explicitly accounted for.

Exact current source resolves its persistent root in this order:
`STATE_DIR`, then `PERSISTENT_STATE_DIR`, then
`RAILWAY_VOLUME_MOUNT_PATH`. The repository does not declare the actual Clean
volume identity, mount path, capacity or backup schedule. Those remain private
Railway configuration evidence. Within the resolved root, the consolidation
dependency map is:

- **active account/runtime state:** configured state basename (normally
  `state.json`), including cash/equity, positions, trades/history, day peak,
  risk halt and runner telemetry;
- **immutable execution source:** `canonical_execution_ledger.jsonl`;
- **independent journal evidence:** `trade_journal.json` and
  `trade_journal_backup.json`, plus journal/hook status files;
- **state recovery evidence:** `state.json.bak`,
  `state_backup_latest.json`, `state_backup_largest.json`,
  `state_backup_prewrite.json`, timestamped `state_pre_restore_*.json`,
  `state_recovery_status.json` and `state_io_status.json`;
- **bounded snapshots:** `state_snapshots/` and its `manifest.json`;
- **forensic/cutover evidence:** `forensic_archives/` plus clean/successor/
  reconciliation marker JSON files, including the Issue #222 verified-flat
  successor marker;
- **operational evidence:** `runtime_controls.json`, `runtime_errors.json` and
  `module_load_trace.json`;
- **ephemeral coordination:** `.state_io.lock`,
  `.governed_v5_paper_execution.lock` and temporary write files. These are not
  substitutes for the durable evidence above and must not be treated as proof
  of a completed transaction or blindly promoted as recovery state.

The restart boundary is material. `wsgi.py` calls
`state_guard.preflight_recover()` before importing `app.py`; the guard also
runs on module import. With `STATE_RECOVERY_ENABLED` defaulting true, startup
may copy `state_backup_largest.json` over `state.json` and
`state_backup_latest.json` when the current state is materially smaller and the
backup has more trades/history or newer runner telemetry. It writes
`state_recovery_status.json` and can create a timestamped pre-restore copy.
Therefore a restart is not observational, and merely retaining the volume does
not prove byte-for-byte rollback.

Provider documentation adds a safe, testable rollback primitive. Railway
volume backups cover arbitrary files in a mounted volume. A restore creates a
new volume mounted at the same location, retains the prior volume unmounted,
and requires a deployment to apply the staged restore. Manual backups are
limited to 50% of volume capacity. Restore is therefore a reviewed deployment
operation, not a read-only check, and was not attempted. Sources:
https://docs.railway.com/volumes/backups and
https://docs.railway.com/volumes/reference.

The pre-stop evidence/rollback acceptance checklist is now concrete:

1. Authenticated Railway capture of Clean project/environment/service,
   persistent volume ID/name, mount path, capacity, attachment, backup schedule
   and current backup IDs/timestamps; record configuration variable names and
   presence only, never values.
2. Create and verify a provider-native manual volume backup without restoring
   it. Record backup ID/time and incremental size. Also capture a read-only file
   manifest for the durable classes above with byte sizes and SHA-256 digests;
   exclude secret values and classify transient lock/tmp files separately.
3. Confirm the backup fits Railway's manual-backup capacity limit. Do not wipe,
   detach, restore or redeploy. A future restore test must use the staged-new-
   volume workflow, preserve the old volume unmounted, and pass an exact-digest
   comparison before any production attachment change.
4. Record the exact deployed SHA, startup/recovery variable names, order
   permissions, auto-deploy source/setting and a rollback target before a stop.
   Because startup may restore state, post-rollback acceptance must recheck the
   state/ledger/journal digests and recovery-status decision before trusting
   account output.
5. Capture Clean service-level CPU, RAM, egress, volume and backup cost for a
   defined billing window from authenticated Railway usage evidence. Railway's
   official `railway usage` service breakdown or project Usage page is the
   required source; public list pricing alone is not a measured saving. Source:
   https://docs.railway.com/cli/usage.
6. Only after Alpaca order ownership/current open-order state and the preceding
   evidence gates pass may an operator-reviewed proposal compare the measured
   cost of continued Clean compute with retaining its volume/backups and
   disabling duplicate auto-deploy. No stop is authorized by this map.

There are 21 days to the 2026-12-01 hard review. Concrete progress: the Clean
rollback dependency set, startup mutation hazard, safe provider backup
primitive and measured-cost source are now explicit. Still blocked are the
authenticated Clean volume/configuration/usage capture and private Alpaca
order/key evidence. The next executable step is an authenticated read-only
Railway capture of the named fields plus an operator-approved manual volume
backup; backup creation is a future external action and is not claimed here.
Alpaca order-by-order ownership, current broker positions/open orders,
broker/internal reconciliation, cost reduction and single-writer acceptance
remain open. No pause, stop, backup, restore, credential change, deployment,
consolidation or acceptance is claimed.

## 2026-11-11 Issues #324/#325 — containment controls resolved; `AUTO_TRADING` is not a broker pause

Emergency stabilization remains the only objective. This run resolved one
control ambiguity needed for a safe single-writer plan: whether Clean's
`AUTO_TRADING` variable can contain the proven Alpaca PAPER writer. It cannot.
The work was exact-source inspection plus read-only GitHub and
`/paper/deployment-info` checks only. No service, runner, halt, variable,
credential, order, volume, deployment, strategy, ML, research or automation
state was changed.

At 08:59 CST, Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` both remained on exact main SHA
`78d36138198eeec0895ecef998539467e4943edb`; both declared
`places_orders=false`. Clean identified project `dazzling-dedication`,
environment `Clean`, service `Trading-bot`; Splendid identified project
`splendid-creativity`, environment `production`, service `web`. Only
deployment-info was called, avoiding the current post-response journal-mirror
write wrapper on many nominal status routes.

All nine previously identified April 21 Clean-only submit-capable revisions
were rechecked commit-by-commit. Each hard-codes the Alpaca PAPER endpoint,
reads `APCA_API_KEY_ID` and `APCA_API_SECRET_KEY`, calls
`api.submit_order(...)`, and starts an import-time daemon scheduler whose first
action is `run_bot()` before sleeping. None reads `AUTO_TRADING`,
`AUTO_RUN_ENABLED` or another enable/disable gate. Therefore changing
`AUTO_TRADING=false` would not have paused that writer family.

Exact current source contains no `APCA_API_KEY_ID`,
`APCA_API_SECRET_KEY`, `AUTO_TRADING`, Alpaca PAPER URL or tracked
`submit_order(...)` call; only the unused `alpaca-trade-api` dependency remains.
The current internal scheduler uses `AUTO_RUN_ENABLED` (and worker registration
accepts `AUTO_RUN_REQUESTED` falling back to it) to control internal simulation
cycles. Thus `AUTO_RUN_ENABLED=false` would affect the current internal runner,
not prove brokerage containment. It would not stop a historical deployment or
an external consumer of the paper credentials.

The resulting containment map is:

| writer class | proven execution path | effective control | controls that do not prove containment |
| --- | --- | --- | --- |
| April 21 Clean broker writer | hard-coded Alpaca PAPER endpoint, API-key variables, import-time scheduler, `submit_order` | stop the exact verified service/revision, or revoke/rotate only its verified PAPER key after dependency and rollback proof | `AUTO_TRADING`; `AUTO_RUN_ENABLED` |
| current Clean/Splendid main | internal `run_cycle`; no tracked broker submitter; deployment authority says `places_orders=false` | `AUTO_RUN_ENABLED` controls only the internal simulation runner | `AUTO_TRADING`; changing the internal runner does not contain an external broker client |
| external or untracked key consumer | not yet identified | broker-level PAPER key containment after masked key/client inventory and dependency proof | every application flag until the consumer is bound |

If a fresh unintentional Alpaca PAPER order appears, the operator-controlled
pause protocol is now explicit:

1. Capture the broker order ID and client-order ID, submitted/filled timestamps
   with timezone, status, symbol, side, quantity, masked account fingerprint,
   current open orders and key/client fingerprint. Do not expose secrets.
2. Bind the order to an exact service, revision and key client, or retain it as
   an unmatched external exception. Capture that service's deployment SHA,
   relevant variable names/presence, startup behavior and dependency set.
3. Before a service action, capture the persistent-volume identity, verified
   provider backup and durable-file manifest/digests described in the 2026-11-10
   checkpoint. A restart or rollback is not observational because preflight
   recovery may replace state files.
4. If service-bound, pause only the exact writer using its real scheduler or
   service control. If external/unmatched, revoke or rotate only the implicated
   PAPER key after dependency and rollback review. Neither action was taken.
5. Open-order cancellation changes broker state and is a separate explicit
   operator action; do not infer cancellation from pausing a writer and do not
   perform it automatically.
6. Verify no new orders over a defined observation window, recheck positions
   and open orders, and prove that no live endpoint/key was involved before
   declaring containment.

There are 20 days to the 2026-12-01 hard review. Concrete progress: the known
writer classes now have explicit effective and ineffective controls, removing
`AUTO_TRADING` as a false pause mechanism. The exact blocker remains
authenticated private Alpaca order/key-client evidence and authenticated
Railway configuration, volume/backup and usage evidence. The next executable
step is the read-only Alpaca order/state export plus masked key-client binding;
if it shows fresh unintended activity, execute the operator-controlled protocol
above against only the verified writer. Broker order ownership, current broker
positions/open orders, broker/internal reconciliation, measured cost reduction
and single-writer acceptance remain open. No pause, stop, cancellation,
credential change, backup, restore, deployment, consolidation or acceptance is
claimed.

## 2026-11-12 Issues #324/#325 — one Alpaca PAPER order independently bound to Clean

Emergency stabilization remains the only objective. This run reconciled the
newest user-supplied Alpaca/Railway screenshots with immutable GitHub commit
statuses and the exact historical source. It establishes historical broker
ownership for one specific order. It does not establish current key ownership
or current broker inactivity. No service, runner, halt, variable, credential,
order, volume, deployment, strategy, ML, research or automation state was
changed.

At 09:01 CST, GitHub main, Clean and Splendid still matched exact SHA
`78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged and both declared
`places_orders=false`. Only `/paper/deployment-info` was called.

The user-supplied Alpaca PAPER order detail in `IMG_2416.png`, observed on
2026-10-28 at approximately 14:59 CDT, records:

- order ID `fa0e7da5-2d5b-49ac-bfb7-504d71bb593c`;
- NVDA market sell, quantity 78, time-in-force `day`, status `filled`;
- created `2026-04-21T21:55:50.135835Z`;
- submitted `2026-04-22T08:01:15.628239Z`.

GitHub commit `704a34e478a9f9663c3ebfb67545de45d24d7070` was authored at
`2026-04-21T21:55:13Z`. Its immutable combined status records a successful
Clean deployment (`dazzling-dedication - Trading-bot`, deployment
`d2dcbddb-a145-4467-9800-ac8b005e6c7f`) at `21:55:44Z`, followed 6.135835
seconds later by the Alpaca order creation. The same commit's Splendid
deployment failed at `21:56:01Z`, after the order already existed. Exact source
at that commit uses the Alpaca PAPER endpoint and credential variables, calls
`api.submit_order`, and starts an ungated import-time scheduler whose first
action is `run_bot()`. It does not retain the returned broker order object or
set a client-order ID, so no repository journal/execution identifier exists for
an exact ID match.

The eight subsequent April 21 submit-capable revisions tell the same deployment
story: every one has a successful Clean status and failed Splendid status. This
is independent evidence that Clean was the only successfully deployed runtime
in that submit-capable lineage. Combined with the six-second timestamp binding,
the NVDA order is attributable to the Clean deployment with high confidence;
Splendid did not place that order. This narrows, but does not yet prove, the
ownership of every April order.

Additional screenshot evidence is scoped by observation date:

- `IMG_2393.png`, `IMG_2395.png`, `IMG_2397.png` and `IMG_2421.png` show Clean
  connected to repo `main` with auto-deploy, persistent `STATE_DIR`, presence
  (not values) of the Alpaca base URL and credential variables, and the PAPER
  API endpoint. No secret or account number was read or recorded.
- `IMG_2399.png`/`IMG_2400.png` show the separate Alpaca PAPER account context
  and positions on 2026-10-27; they remain non-comparable to Splendid's internal
  simulation ledger.
- `IMG_2415.png` shows zero open orders under the Alpaca PAPER `Open` filter at
  approximately 14:57 CDT on 2026-10-28. This is dated evidence, not proof of
  the current 2026-11-12 open-order state.
- The user identified the NVDA order as the most recent and reported no trades
  after April 22. That report is retained as user-verified evidence, but an
  authenticated current Trading API order export is still required for
  independent completeness.

The broker-to-runtime ownership map is now:

| context | writer ownership | evidence status |
| --- | --- | --- |
| Alpaca PAPER order `fa0e7da5-…` | Clean deployment `d2dcbddb-…` at commit `704a34e…` | high-confidence independent timestamp/deployment/source binding |
| other April Alpaca PAPER orders | likely Clean submit-capable lineage | not yet order-by-order matched; only symbols/actions visible in screenshots |
| Splendid April deployment lineage | did not own the bound NVDA order | failed deployment status on all nine submit-capable revisions |
| current Clean/Splendid main | no tracked broker submitter; both declare `places_orders=false` | current source/deployment evidence, but not a broker account activity export |
| current Alpaca PAPER key client | unverified | private account/order/key-client evidence unavailable |

The available Alpaca integration exposes market data only; it cannot read the
private PAPER account, orders, positions, open orders or API-key client identity.
Therefore the remaining broker gap is specifically private Trading API access,
not a general Alpaca/market-data outage.

Acceptance status: the authoritative broker versus simulation boundary is now
explicit, one broker order is matched to Clean, deployed SHA parity is current,
and rollback/cost gates remain defined. Still open are the complete broker order
and fill export, order-by-order matching, a current positions/open-orders
snapshot, masked key-client binding, Clean risk/accounting/ledger reconciliation,
provider backup/rollback proof and measured Railway cost impact. Clean must not
be stopped merely from this historical attribution.

There are 19 days to the 2026-12-01 hard review. The next executable step is an
authenticated read-only Alpaca Trading API export covering orders since
2026-04-01, current positions, current open orders and a masked account/key
fingerprint. Match it against the successful Clean deployment windows and
retain all unmatched orders as explicit exceptions. If that export confirms no
orders after April 22 and no open orders, current broker inactivity can be
accepted separately from the historical Clean ownership finding. No pause,
stop, cancellation, credential change, backup, restore, deployment,
consolidation or single-writer acceptance is claimed.

## 2026-11-13 Issues #324/#325 — Apr 22 queued-order timing reconciled to Clean lineage

Emergency stabilization remains the only objective. This run reconciled the
exact NVDA order timestamps from `IMG_2416.png` with the previously preserved
Apr 22 order-table evidence in `IMG_2455.png` through `IMG_2462.png`. It
resolves the batch's timezone and the distinction between order creation and
later broker submission. No service, runner, halt, variable, credential,
order, volume, deployment, strategy, ML, research or automation state was
changed.

At 09:05 CST, GitHub main, Clean and Splendid still matched exact SHA
`78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged and both declared
`places_orders=false`. Only `/paper/deployment-info` was called.

The Apr 22 table shows at least 24 distinct filled `access_key` orders with the
same displayed submitted time, `Apr 22, 2026, 03:01:15 AM`. The detailed NVDA
row is one of that batch and supplies the missing absolute timestamps:

- created `2026-04-21T21:55:50.135835Z`;
- submitted `2026-04-22T08:01:15.628239Z`;
- dashboard display `Apr 22, 2026, 03:01:15 AM`.

The exact UTC-to-dashboard offset is five hours, so the table was displaying
Central Daylight Time for this order. More importantly, the order existed for
10 hours, 5 minutes and 25.492404 seconds before Alpaca marked it submitted.
The shared 03:01:15 time is therefore the broker's later release/submission
boundary for queued orders, not the time the Clean process created them.

This corrects a material ambiguity in the 2026-11-05 checkpoint. The fact that
the table's submitted time is after Clean's successful submit-path removal at
`2026-04-22T02:04:17Z` and Alpaca-client removal at `02:10:20Z` does not exclude
Clean as owner. The proven NVDA order was created 4 hours, 8 minutes and 26.864165
seconds before the submit-path removal, remained queued, and was submitted
5 hours, 56 minutes and 58.628239 seconds after the removal. Runtime attribution
must therefore use `created_at`/accepted-at evidence where available, not the
later exchange-release timestamp alone.

The batch's source pattern now has a concrete tracked mechanism:

1. Clean successfully deployed commit
   `704a34e478a9f9663c3ebfb67545de45d24d7070` at `21:55:44Z`; Splendid failed
   the same commit.
2. Six seconds later Clean created the NVDA sell-78 order. The exact source
   covers the batch symbols, supports buys and sells, calls `run_bot()` on
   import and repeats every 300 seconds.
3. Eight additional expanded-universe submit-capable revisions subsequently
   succeeded on Clean and failed on Splendid through `23:13:40Z`. Every fresh
   deployment immediately started another scheduler.
4. None of the nine revisions checked the broker market clock or open orders,
   supplied a client-order ID, deduplicated pending orders, or persisted the
   returned broker order. Their five-position limit was per process cycle, not
   across redeploys; sell paths added further orders.
5. The queued batch was released by Alpaca at the common `08:01:15Z` boundary,
   after the application submit path had already been removed.

The visible batch includes NVDA sell 78, AVGO sell 1, ARM buy 85, PANW buys
12/100/1, CRWD buys 1/4, MSFT buys 5/1, AMD sell 154, NFLX sells, META sell 25,
INTC sell 327 and SNOW buy 100. All are covered by the expanded Clean revision
family's universe and direction paths. The exact final revision
`c24fd2b482257fb60dbede38fa77d833c6d4da31` still cannot explain the complete
batch by itself; the rapid Clean deployment family can.

`IMG_2412.png` is only a clipped description-only activity extract. It shows
17 visible fill/activity descriptions but no timestamps, IDs, prices or source.
Its visible NVDA sells total 67 shares rather than the bound 78-share order,
and its visible buys are far smaller than the later position quantities. It is
therefore incomplete and cannot be used as closed-trade coverage or an exact
lifecycle reconstruction.

The corrected ownership classification is:

| scope | classification | limitation |
| --- | --- | --- |
| NVDA order `fa0e7da5-…` | independently bound to Clean deployment `d2dcbddb-…` | no client-order ID or durable local execution row |
| Apr 22 queued `access_key` batch | high-confidence Clean submit-capable lineage | only NVDA has an immutable order ID/created time; an external user of the same key is not cryptographically excluded |
| Splendid Apr 22 ownership | excluded for the proven NVDA order and unsupported for the batch | all nine relevant Splendid deployments failed |
| current broker writer | unverified; no tracked current submitter | private current orders/open orders and key-client usage remain unavailable |

This establishes a provisional historical owner and removes the post-removal
submission-time objection. It does not establish current inactivity or make the
broker/internal ledgers comparable. Formal batch acceptance still requires the
immutable order details or Trading API export for every row, especially each
`created_at`, plus masked key-client evidence. Missing rows remain exceptions;
no fill price or P/L is inferred.

There are 18 days to the 2026-12-01 hard review. The next executable step is
still an authenticated read-only Alpaca Trading API/order-detail capture for
the remaining Apr 22 rows and current positions/open orders. Match each
`created_at` to the exact Clean deployment window; if the remaining orders were
created inside those windows and no conflicting key-client evidence exists,
accept Clean as the historical batch owner while separately proving current
broker inactivity. Railway volume backup/rollback and measured cost evidence
remain required before any compute-stop proposal. No pause, stop, cancellation,
credential change, backup, restore, deployment, consolidation or current
single-writer acceptance is claimed.

## 2026-11-14 latest resume pointer

The detailed 2026-11-14 Issues #324/#325 checkpoint above is the latest
authoritative section. It normalizes 33 unique visible Alpaca PAPER filled
market orders from `IMG_2455.png` through `IMG_2462.png`, including 25 Apr 22
queued-batch rows. One of 33 rows has immutable order-ID/`created_at` binding;
32 remain explicit lifecycle exceptions. Main, Clean and Splendid were still
at `78d36138198eeec0895ecef998539467e4943edb`; both current runtimes declared
`places_orders=false`. With 17 days remaining to the 2026-12-01 review, the
next executable step is the authenticated read-only Trading API/order-detail,
positions, open-orders and masked account/key-client export described in that
checkpoint. No consolidation or current single-writer acceptance is claimed.

## 2026-11-16 Issues #324/#325 — Apr 13/21 order windows separated by deployment ownership

Emergency stabilization remains the only objective. This run tested the eight
older visible Alpaca PAPER rows against the exact source and Railway status of
the revisions active near their displayed submission times. It corrects the
previous broad treatment of the Apr 13/21 rows as one Clean-candidate group.
No service, runner, halt, variable, credential, order, volume, deployment,
strategy, ML, research or automation state was changed.

At 10:03 CST, GitHub main, Clean and Splendid still matched exact SHA
`78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged and both declared
`places_orders=false`. Only each runtime's read-only
`/paper/deployment-info` endpoint was called.

### Apr 13 morning rows

Commit `495d9e70f9161f9c58205f2f13d5a4978908398b`, authored on Apr 12
at 17:14:17 CDT, is the last repository revision before the Apr 13 broker
rows. GitHub status records Clean deployment
`fc563853-4903-4d51-8830-651beeb65bea` as successful and Splendid deployment
`45ff9133-1c0f-4fad-a7ab-e75520d228ce` as failed.

The exact source uses Alpaca PAPER mode, reads `AUTO_TRADING` dynamically,
starts a daemon five-minute loop on import, checks Alpaca's market clock, and
can submit GTC market buys for `NVDA`, `AMD` and `META` with a three-position
cap. It does not inspect open orders, provide a client-order ID or persist the
returned broker order. The three orders submitted at 08:30:47 CDT — NVDA buy
78, META buy 25 and AMD buy 73 — exactly match that source's universe,
direction, open-boundary timing and three-position cap. This is high-confidence
Clean-lineage attribution, but remains corroboration rather than an immutable
order join.

The separate AMD buy 81 submitted at 03:00:43 CDT does **not** fit that
revision's broker-clock gate. Its later 08:30:59 fill does not repair the
creation-time mismatch. Without immutable `created_at`, client/key evidence or
an earlier still-running process record, this row remains runtime-unassigned.

### Apr 21 rows

The two 09:07 CDT orders — INTC buy 9 and AVGO buy 1 — fall under commit
`12e97a97c53228f93ba1af7d66180c12fe5f8289`, authored the prior evening.
Its source has the matching watchlist and day-order submit path, but no
background scheduler; submission requires an external call to its `/run`
route. GitHub status records **both** Clean deployment
`8d0163fc-a793-4d7d-9e05-83db81d4db08` and Splendid deployment
`e980f9c6-0307-4e96-b420-4dd993dfbd60` as successful. The invocation source
and credential presence at that historical moment are not retained, so these
orders cannot be assigned to either runtime.

The INTC sell 9 at 13:21:58 CDT and INTC buy 327 at 13:22:09 CDT occurred 41
and 52 seconds after commit
`8203d8a8817db38f634d6431b8bb8e574e1998d1` was authored at 13:21:17 CDT.
That revision starts a background bot immediately, uses a five-minute loop,
sells qualifying positions before refreshing and buying one new watchlist
symbol, and includes INTC. The sell-then-buy sequence and timing are therefore
a strong source-level match. But GitHub status again records both Clean
deployment `c3d78928-040d-499f-b58e-a6327289b5dd` and Splendid deployment
`c9dd1a3b-f5e9-464c-9301-425b526ebd06` as successful. The connector does not
expose their settle timestamps, and historical masked-key presence/client use
is unavailable. Neither service can be selected as owner without fabricating
evidence.

The 33-row visible inventory is now classified as:

| scope | row count | attribution |
| --- | ---: | --- |
| Apr 22 NVDA sell 78 | 1 | independently bound to Clean deployment `d2dcbddb-…` |
| remaining Apr 22 queued batch | 24 | high-confidence Clean submit-capable lineage; no immutable row join |
| Apr 13 08:30:47 buys | 3 | high-confidence Clean lineage from exact successful-only deployment/source match |
| Apr 13 03:00:43 AMD buy | 1 | runtime-unassigned; contradicts candidate revision's market-clock gate |
| Apr 21 09:07 and 13:21–13:22 rows | 4 | runtime-unassigned; candidate revisions succeeded on both Clean and Splendid |

Thus 1/33 visible orders has an immutable ID/`created_at` Clean binding,
27/33 additional rows have high-confidence Clean-lineage corroboration, and
5/33 rows remain runtime-unassigned. All 32 rows without immutable order IDs
remain lifecycle exceptions regardless of lineage confidence.

Acceptance checklist status remains fail closed:

| gate | status on 2026-11-16 |
| --- | --- |
| authoritative broker versus simulation source/date | explicit; dashboard orders remain separate from both internal ledgers |
| matched orders/fills/positions | 1 exact join; 27 lineage candidates; 5 runtime-unassigned; current broker positions/open orders unavailable |
| risk/accounting/ledger | current deployments declare no order authority; historical Clean WARN/FAIL evidence remains unresolved |
| deployed SHA parity | accepted for observation: main, Clean and Splendid all `78d3613…` |
| rollback/durable evidence | GitHub status/deployment IDs and screenshot evidence retained; Railway volume backup/restore proof unavailable |
| cost impact | unmeasured; no compute-stop proposal is allowed |

There are 15 days to the 2026-12-01 hard review. The next executable step is
the authenticated read-only Alpaca order-detail export and masked key/client
inventory, with special focus on the five runtime-unassigned rows. For the Apr
21 rows, obtain immutable `created_at` plus historical key/client identity and
exact Railway deployment settle time; symbol/time matching alone cannot break
the Clean/Splendid tie. Current positions/open orders, Railway volume
backup/restore and measured cost evidence remain required before any Clean
compute-stop proposal. No pause, stop, cancellation, credential change,
backup, restore, deployment, consolidation or current single-writer acceptance
is claimed.


## 2026-11-17 Issues #324/#325 — Apr 21 runtime tie reaches scoped access boundary

Emergency stabilization remains the only objective. This run attempted to break
the remaining Apr 21 Clean/Splendid ownership tie using exact historical
Railway deployment timing and historical credential/config dependency. It
establishes why the available successful-deployment statuses cannot assign the
four rows to one runtime and records the exact operator evidence needed next.
No service, runner, halt, variable, credential, order, volume, deployment,
strategy, ML, research or automation state was changed.

At approximately 09:05 CST, GitHub main, Clean and Splendid still matched exact
SHA `78d36138198eeec0895ecef998539467e4943edb`. Clean deployment
`e3f17e68-caab-4694-977b-928d8fc878cd` and Splendid deployment
`878d4a63-044a-46b2-bb8c-10ca8b2884ab` were unchanged and both declared
`places_orders=false`. Only each runtime's read-only
`/paper/deployment-info` endpoint was called.

The relevant immutable GitHub statuses remain:

- Apr 21 09:07 CDT candidate revision `12e97a97c53228f93ba1af7d66180c12fe5f8289`:
  Clean deployment `8d0163fc-a793-4d7d-9e05-83db81d4db08` and Splendid
  deployment `e980f9c6-0307-4e96-b420-4dd993dfbd60`, both successful.
- Apr 21 13:21-13:22 CDT candidate revision
  `8203d8a8817db38f634d6431b8bb8e574e1998d1`: Clean deployment
  `c3d78928-040d-499f-b58e-a6327289b5dd` and Splendid deployment
  `c9dd1a3b-f5e9-464c-9301-425b526ebd06`, both successful.

The GitHub connector exposes the deployment identifiers and final success
state but not exact deployment settle times or historical Railway logs. Direct
read-only navigation to each exact Railway deployment URL returned the public
unauthenticated `404 / Looks like you are lost` page. No login or credential
access was attempted. Exact settle times, logs and historical variable-name
presence are therefore unavailable through the presently authorized surfaces.

A successful status is not proof of a usable Alpaca client. At
`8203d8a...`, Alpaca initialization is conditional and the application can
continue running when the package or credential variables are unavailable.
Consequently both services could report successful deployment while only one
(or neither) had usable PAPER credentials. Source/timing fit remains strong for
the INTC sell-9 then buy-327 sequence, but selecting Clean or Splendid from
success status alone would fabricate evidence. The four Apr 21 rows remain
runtime-unassigned; the broader 1 exact / 27 high-confidence lineage / 5
runtime-unassigned classification is unchanged.

The exact missing evidence is now bounded:

1. For both Apr 21 deployments, export settle timestamps and retained logs
   covering 13:21:17-13:22:09 CDT. Search specifically for `API initialized`,
   `Bot loop started`, `SOLD INTC` and `BOUGHT INTC`.
2. Export only the historical presence/absence of `APCA_API_KEY_ID`,
   `APCA_API_SECRET_KEY` and `APCA_API_BASE_URL` for each deployment;
   never export values.
3. Export immutable Alpaca PAPER order details for the Apr 21 INTC/AVGO rows,
   including order ID, `created_at`, `submitted_at`, client-order ID if any,
   and a masked key/client identity. Bind those records to the two service
   windows.
4. For the 09:07 pair, also export Railway access logs showing which service,
   if either, received the required external `/run` request. Source inspection
   proves that revision had no scheduler, so deployment success cannot explain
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
