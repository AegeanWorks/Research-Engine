# Decisions

Why this project is built the way it is, oldest first. One entry per decision that changes a
contract, a dependency, a data format or the architecture; IDs are consecutive and never reused.

### ADR-001: Compose mechanics, do not fork the reference projects
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Four existing projects each solve one part of research discipline. Forking all four
  would duplicate schemas and mix domain content into a general engine.
- **Decision**: Build one standard-library SQLite graph and implement six transferable mechanics:
  provenance-first claims, a falsification-first verdict vocabulary, executable kill tests, two-run
  verification, pre-registration, and transitive cascade invalidation.
- **Consequences**: The engine has no literature crawler and no domain pipeline. Domain work is
  hosted as research programs. Mechanics are clean-room implementations, not code copies.

### ADR-002: Closed verdict vocabulary with INVALIDATED
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Reference ledgers distinguish proven, numeric, unverified, falsified and retracted
  claims. None has a state for "a premise collapsed, so this claim is no longer established".
- **Decision**: Add `INVALIDATED` as a distinct status written only by cascade or an explicit
  evidence-backed verdict. Keep `RETRACTED` for deliberate withdrawal.
- **Consequences**: Reports can separate author withdrawal from premise collapse. Integrity can
  detect a dependent left standing after its premise failed.

### ADR-003: Numeric claims require two agreeing process runs
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: A single run cannot distinguish a measurement from a one-off artifact.
- **Decision**: `test verify` runs a command twice in separate processes and compares exit code plus
  stdout/stderr hashes. `NUMERIC` integrity requires a run group with two passing, identical runs.
- **Consequences**: Tests with timings or randomness fail verification by design. The recorded
  output tail is for diagnosis; the hashes are the audit evidence.

### ADR-004: Dependency edges drive invalidation, evidence edges do not
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: A supporting citation is not always a premise. Collapsing everything that cites a
  failed claim would over-invalidate.
- **Decision**: Only `derived_from` and `depends_on` propagate invalidation. `supports`,
  `contradicts`, `replicates`, `extends`, `uses_method`, `measures` and `related` remain evidence
  relations.
- **Consequences**: Authors must declare structural dependence explicitly. Cascade preview shows the
  exact transitive closure before a collapse is recorded.

### ADR-005: Keep the command surface in one adapter module
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: The domain modules need one stable entry point, but a CLI that owns business rules
  would duplicate validation.
- **Decision**: `engine/cli.py` only parses arguments and renders results. Every rule lives in a
  domain module and raises `EngineError` with a Why/Fix explanation.
- **Consequences**: Tests can call domain functions without a subprocess. The CLI stays replaceable
  by another adapter.

### ADR-006: Schema v2 with additive in-place migration
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Evidence binding and source status need new columns. `CREATE TABLE IF NOT EXISTS`
  never adds a column to an existing table, and the previous `initialize` rejected any version
  other than its own, so an existing database could not be upgraded.
- **Decision**: Bump the schema to 2 and add `_add_missing_columns`, an additive `ALTER TABLE`
  migration keyed by the old version. Migration runs inside one transaction, preserves every row,
  is idempotent, and still refuses a version newer than the build without modification.
- **Consequences**: Version-1 databases open and upgrade on first use. Destructive migrations are
  out of scope; a future one needs a documented backup step first.

### ADR-007: Bind evidence to code, declared inputs and command
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Verification probes showed that two agreeing runs still pass after the tested input
  file changes and after the stored command is rewritten. Integrity could not see either.
- **Decision**: Record `command_sha256`, `code_sha256` (engine package only) and `inputs_sha256`
  (declared `--input` paths) per run. A NUMERIC claim is current only while a verified group
  matches all three; otherwise integrity reports `EVID-005`.
- **Consequences**: Editing the engine, the command or a declared input retires numeric evidence
  until it is re-verified. Git commit, dirty flag, Python and platform are metadata, not binding,
  so unrelated worktree edits do not invalidate durable measurements. Undeclared inputs stay
  invisible; the README states this limit. Runs written before schema 2 carry an empty binding and
  therefore count as stale until `test verify` runs again.

### ADR-008: Source status and retraction cascade
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: A retracted paper invalidates the claims that cite it, but the engine had no source
  state, so the cascade had to be started by hand claim by claim.
- **Decision**: Sources carry `active`, `expression_of_concern` or `retracted` plus a required
  note. `source retract` marks the source, retires its live claims as `RETRACTED`, and cascades to
  dependents in one transaction. Integrity adds `PROV-003` (error) and `PROV-004` (warning).
- **Consequences**: A source status change always needs a note. Reinstating a retracted source is
  recorded but never restores claim verdicts; the claims must re-establish their evidence with a
  fresh verdict and test run.

### ADR-009: Report manifests and drift checks
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Reports were deterministic but unverifiable: nothing recorded which graph state a
  committed report described, and the report had no stated limits.
- **Decision**: `report --out` writes a sidecar manifest with a schema id, engine version, research
  id, `report_sha256`, `graph_sha256` (over the deterministic JSONL record set), counts, finding
  totals and a shared `LIMITS` block. `report --check` recomputes both digests and exits 1 on drift.
- **Consequences**: A committed report is only valid with its manifest. Generation time stays out
  of the digests, so re-running an unchanged graph produces an identical manifest body.

### ADR-010: Typed, glob-aware input binding
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Probes showed that `--input data/` hashed nothing, `--input data/*.csv` was hashed as
  a literal filename, and an absent file collided with a file whose content was the text `missing`.
  Each of those makes a declaration silently useless, which is worse than refusing it.
- **Decision**: `resolve_inputs` expands globs deterministically, de-duplicates and sorts names, and
  refuses a directory with an Error/Why/Fix triad. The digest is length-prefixed with a typed
  `file`/`missing` tag, so absence, content and boundaries cannot collide. A declaration that
  matches nothing is kept as written so later creation changes the digest.
- **Consequences**: Declarations are canonical from the moment a test is created. Unmatched globs
  are intentional and observable. Directories are rejected rather than approximated.

### ADR-011: Two report digests, semantic by default
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: `report --check` compared an exact record digest. Re-verifying an unchanged test
  allocates new run ids, a new group and new timings, so every re-verification reported drift for a
  report that was still true. A gate that fires on correct behaviour gets ignored.
- **Decision**: Store `content_sha256` (a projection: run allocation fields dropped, identical runs
  de-duplicated) and `graph_sha256` (exact). `--check` compares content, rendered text and counts;
  `--strict` also compares the exact records. Both digests live in manifest schema
  `research-engine.report/2`.
- **Consequences**: Routine re-verification stays clean; release checks can demand exactness.
  Counts are now compared too, so a tampered manifest is detected rather than only a stale graph.

### ADR-012: Promotion cites a run group, and the gate is at write time
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: A claim could be promoted to `NUMERIC` with no registered test, and later could keep
  `NUMERIC` while its supporting command changed and a fresh run was recorded. The gate only asked
  whether *some* historical group existed.
- **Decision**: `verdict.evidence_group` records the group a numeric promotion cites. `set_verdict`
  refuses `NUMERIC` when no current group exists, and rejects a group that is not current. Integrity
  adds `EVID-006` for a promotion whose group is no longer current. Any current group is accepted,
  not only the newest, so a pure re-verification does not invalidate the promotion.
- **Consequences**: Numeric promotion is impossible without reproducible, current evidence. Legacy
  numeric claims from schema 1 or 2 have no group and are reported until they are re-verified and
  re-recorded; the migration notice states how many.

### ADR-013: UNKNOWN is a state, not a failure
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: The verdict vocabulary could say a claim was unverified or refuted, but not that the
  evidence does not exist. Missing data therefore looked like weak support and counted 0.4 in
  consensus.
- **Decision**: Add `UNKNOWN` to the claim vocabulary with zero consensus weight, a required
  evidence note, and a place in `NON_SUPPORTING_STATUSES` so it blocks promotion of dependents.
  It is deliberately not a `FAILED_STATUSES` member, so it never cascades an invalidation.
- **Consequences**: `EVID-007` warns when the reason is absent. A dependency on missing evidence
  blocks promotion without destroying the graph beneath it.

### ADR-014: Views are budgeted and self-reporting
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Reports are complete documents; an agent reading the graph needs a bounded view and
  must know when it is seeing a clipped one.
- **Decision**: `engine/context.py` estimates tokens with `(chars + 3) / 4`, packs lines with a
  40-token reserve, always keeps the anchor line, and appends `OMITTED: n` on truncation.
  `outline`, `brief` and `claim context` are read-only and deterministic.
- **Consequences**: A view at a small budget is still meaningful and never silently incomplete.
  The estimate is a heuristic, not a tokenizer, and is documented as such.

### ADR-015: Discovery is advisory, merging is recorded
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Contradiction discovery can produce false positives; automatically writing edges
  would corrupt the graph. Duplicate claims, by contrast, need an operation that removes the noise
  without deleting history.
- **Decision**: `analysis` only reads and proposes; a human records a link. Pairing is scoped to a
  single question so unrelated claims are never called contradictory. `claim merge` repoints edges
  to a survivor and retires duplicates as `RETRACTED` with the survivor as evidence.
- **Consequences**: `DUP-001` ignores retired claims. Merging never removes a verdict, and a merge
  that would create a self-edge drops that edge instead.

### ADR-016: Audit fixes after the T-004 review
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: A review of the new analysis surface found four defects. Semantic diff keyed every
  projected run as the empty string, so distinct runs collapsed and a changed run could hide. The
  contradiction dedupe key omitted the question, silently dropping a pair attached to a second
  question. `merge_claims` imported the private `_insert_edge` and left kill tests pointing at the
  retired duplicate. `outline` counted every program's audit findings as its own.
- **Decision**: Projected runs carry `run:<test>:<run_tag>`. The contradiction key includes the
  question. `_insert_edge` is public as `record_edge`; merge repoints tests, refuses a retired
  survivor, and integrity reports `TEST-001` for a test left on a retired claim. Findings gain
  `findings_for_research`, and `DUP-001` is attributed to its program.
- **Consequences**: A changed run is reported by identity rather than as an anonymous record. A
  contradiction visible under two questions is visible twice. Merging keeps the evidence chain
  attached. `outline` is honest about its own program's gate state.

### ADR-017: Negative control in the kill test
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: `test verify` accepted a command that cannot fail, so a permanently green test was
  indistinguishable from a real one. The reference project solved the same problem by measuring a
  gate's base rate before trusting it.
- **Decision**: `killtest.control_command` declares a negative control that must fail reproducibly.
  Control runs are stored with `role='control'` in the same group; `verification_complete` requires
  both sides. The control is part of the command binding. `EVID-008` warns when evidence-bearing
  tests lack one; `EVID-009` is an error when a declared control never failed.
- **Consequences**: `test verify` runs the command twice per side. Existing tests keep verifying but
  warn until a control is added. A control proves falsifiability, not correctness, and the limits
  block says so.

### ADR-018: Screening states and a PRISMA projection
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Sources had an evidence status but no record of whether they were ever screened, or
  why they were left out.
- **Decision**: Add `source.screening`, `screening_reason` and `screening_at` with the five lattice
  states and a closed reason taxonomy. `source prisma` and the report compute counts, reasons and
  the included fraction. A live claim citing an excluded source warns (`SCREEN-001`).
- **Consequences**: New sources start as `identified`, which is accurate. An out-status always
  records a reason (`other` by default) so an exclusion cannot look like an oversight.

### ADR-019: Append-only event log for non-verdict actions
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Verdicts and invalidations recorded themselves, but a source losing its status, a
  merge, or a report generation left no ordered trail.
- **Decision**: Add an `event` table and `engine/events.py`. Writers append inside their own
  transaction; `db.migrate` is inserted inline during migration to avoid an import cycle. `events`
  lists newest first with program and kind filters.
- **Consequences**: The log cannot contain an event for a rolled-back action. It is append-only, so
  correcting an earlier action means appending a new event, not editing one.

### ADR-020: Verified backup, integrity gate, domain-separated digests and safe text
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: The engine could not verify or copy its own state, its digests shared one domain, and
  untrusted claim text could break a Markdown table or inject a heading.
- **Decision**: Add `db integrity` and `db backup` (backup API, verify, fsync, atomic rename, refuse
  overwrite). Prefix every digest with its artifact kind and record the licence id and digest in
  the manifest (schema 3). Render all untrusted text through `engine/markdown.py`.
- **Consequences**: A report digest cannot collide with a graph digest, a licence change is drift,
  and a claim can no longer alter document structure. Backup files are copies, not incrementals.

### ADR-021: Observations and deterministic statistics
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: The engine could run a command and compare its output, but could not hold repeated
  measurements or report an effect size. N1-Engine's statistics were the strongest unported
  mechanic, but its implementation depends on pandas/scipy and has an unseeded bootstrap.
- **Decision**: Add an append-only `observation` table (claim, group, finite value, note, void flag)
  and a pure `engine/stats.py`. The statistics use only the standard library: regularized incomplete
  beta for t p-values, dynamic-programming exact Mann-Whitney for untied samples up to 400
  comparisons, tie-corrected normal otherwise, and a seeded bootstrap. `analysis stats` logs a
  `claim.stats` event; `OBS-001` warns when observations lack one.
- **Consequences**: Results are reproducible across machines for a fixed seed. A measurement is
  retired by voiding, never by editing. The tests disclose their own assumptions instead of
  presenting one p-value as the truth.

### ADR-022: Scoped reports, complete exports, and a golden run
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Review found three composition defects. A report included every program's findings,
  so an unrelated program could dirty a committed report and its digest. Snapshots and manifest
  digests silently omitted observations and events. No test exercised the command surface as a
  sequence.
- **Decision**: Reports and manifests compute findings with `findings_for_research`. `export`
  includes `observation` and `event`, and their rows participate in drift: a new observation changes
  both digests. The audit log is excluded from the digests because events follow hashed state and
  `report.write` is created during manifest generation; including it would make the manifest
  self-referential. `tests/test_golden.py` drives every command in one sequence and asserts state.
- **Consequences**: A report is true for its own program only. Adding a measurement invalidates a
  committed report until it is regenerated; writing a report does not. The golden run is the gate
  that catches interface drift between otherwise passing modules.

### ADR-023: Self-verifying exports and reported measurements
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: Snapshots could be compared but not verified: nothing in the file said whether it had
  been altered, and a legacy snapshot was indistinguishable from an intact one. The report also
  omitted the measurements that `observation` now stores.
- **Decision**: Export meta carries `export_digest` over every record (including the audit log) and
  a record count; `export --check` recomputes both and exits 1 on mismatch, while a digest-less
  export is refused. This digest is separate from the manifest's, which excludes the log and tracks
  evidence drift. The report gains a measurements table and the last statistics or trend run per
  claim.
- **Consequences**: An export is self-describing and tamper-evident. A file edited with a text
  editor fails verification; a legacy file must be re-exported before it can be trusted. The report
  now shows the numbers a claim rests on, not just its verdict.

### ADR-024: Review fixes for evidence selection and label handling
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: A review of the last three pushes found three defects. `EVID-009` inspected the
  oldest verified run group instead of the newest, so adding a control after an early run produced
  a false error. Group labels were compared verbatim while observations store them lowercased, so
  `--baseline Baseline` failed. A group could be compared with itself, producing a meaningless
  zero-difference result. `OBS-001` also cleared forever after the first statistics run, even when
  new measurements arrived.
- **Decision**: Control checks and default promotion binding use the newest verified group. Labels
  are normalised in the analysis layer, self-comparison is refused, and a bootstrap with fewer than
  ten resamples is refused. `OBS-001` compares the latest observation or void timestamp with the
  latest `claim.stats`/`claim.trend` event and warns when data is newer. `export --check` refuses a
  `--research` filter, and an insufficient trend records that fact instead of printing a slope of 0.
- **Consequences**: A late-added control no longer breaks the gate. Label case never matters.
  Comparisons must be between two distinct groups. Analysis is flagged as stale when data changes,
  with a documented one-second resolution limit.

### ADR-025: Review fixes for diff identity, export trust and finding scope
- **Date**: 2026-10-27
- **Status**: Accepted
- **Context**: A review of six pushes found three defects. Semantic diff keyed projected runs by
  `(test, run_tag)`, so several run groups shared a key and the index overwrote all but one; a
  changed run could be masked. `export --check` ignored the meta schema and raised `ValueError` on a
  non-numeric record count instead of reporting it. `PRE-001` used the verdict id as its subject, so
  a program-scoped report never showed it.
- **Decision**: `_index` keeps colliding semantic records as a sorted list, so any change in any
  group is visible. Export verification reports `schema`/`schema_supported`, handles an unparsable
  count as a mismatch, and the CLI exits 1 for an unsupported schema. `PRE-001` is attributed to its
  hypothesis and names the verdict in the message.
- **Consequences**: A snapshot diff cannot hide a group's change behind another group's identical
  run. A snapshot from another schema is refused rather than trusted by accident. Scoped reports
  now include pre-registration ordering violations.

### ADR-026: Information-poor quote warning
- **Date**: 2026-10-29
- **Status**: Accepted
- **Context**: The engine stores a quote and a locator, not the source body. A quote can restate a
  linked question, duplicate another claim's quote, or contain only stopwords and still satisfy the
  presence-only provenance rule. The full frequency/entropy weight model needs a corpus the engine
  does not store, so it cannot be implemented as written.
- **Decision**: Add `engine/information.py` with normalization, question-restatement,
  duplicate-quote and stopword-only checks. `integrity.check` emits `EVID-010` as a warning for
  live claims with quotes. The check is text-only, runs on stored data, does not gate promotion and
  does not add a numeric weight.
- **Consequences**: Obvious echo and duplicate quotes are visible in `check` and reports as
  warnings, never errors. A legitimate repeated quote needs a recorded reason but is not blocked.
  The weight threshold remains deferred until a source-body store exists.

### ADR-027: Earliest-valid attempt authority
- **Date**: 2026-10-29
- **Status**: Accepted
- **Context**: `set_verdict` accepted any current verified group, so a researcher could re-run a
  failing kill test until a later group passed and promote that group. The earlier subject failure
  remained in `test_run` but did not constrain the verdict. Without an attempt outcome, the engine
  could not distinguish a legitimate retry after an infrastructure failure from a retry after a
  subject failure.
- **Decision**: Bump the schema to 6 and add the append-only `test_attempt` table. Each execution
  records a monotonic attempt number, its run group, one outcome from `completed`,
  `subject_failed`, `infra_failed` or `indeterminate`, and a reason for replaceable outcomes. The
  earliest non-replaceable attempt bound to the current command, code and inputs is authoritative;
  only its group may be used for a `NUMERIC` promotion. `test attempts` lists the ledger and
  `test runs` shows the attempt beside each run. Legacy run groups without an attempt row keep the
  old any-current-group behaviour until they are re-run.
- **Consequences**: Retry-until-pass is blocked for new runs, including a later pass after an
  earlier subject failure. An infrastructure failure, timeout, workspace drift, non-reproducible
  run or a control that does not fail is replaceable only with a recorded reason. Existing
  databases migrate without a backfill; their historical runs remain readable and keep the legacy
  promotion path.

### ADR-028: Claim revisions without inherited evidence
- **Date**: 2026-10-29
- **Status**: Accepted
- **Context**: `claim.text` was immutable. Refining a claim forced a second, silently contradicting
  claim or left a stale statement in the graph. The OpenSpec-style delta chain was the candidate
  mechanic, but its blueprint proposed lowercase `superseded`/`active` statuses that would break
  the closed uppercase `CLAIM_STATUSES` vocabulary used by consensus, integrity and cascade.
- **Decision**: Bump the schema to 7 and add `revision_of`, `superseded_by` and `revision_reason`
  to `claim`. `claim revise` inserts a new claim through the normal provenance rules, sets the
  links, and moves edges from the old claim to the new head in one transaction. The new claim
  starts `UNVERIFIED`; old verdicts are never copied. Tests stay on the old claim and raise
  `REV-002`; `REV-001` catches a dependency edge still pointing at a superseded claim. `claim list`
  hides superseded rows unless `--history` is passed, and `claim history` renders the chain.
- **Consequences**: A refinement keeps the old text, provenance and verdict history auditable while
  the graph uses one head. The status machine is unchanged. A superseded claim cannot be revised
  again or merged; the head is the only live target. Existing claims migrate as heads with empty
  links.

### ADR-029: Measurement provenance and protocol comparability
- **Date**: 2026-10-29
- **Status**: Accepted
- **Context**: `observation` stored a value and a group label, so a number could not be traced to
  the instrument, rater or procedure that produced it. Two numbers called "accuracy" could be
  compared even when one measured top-1 accuracy and the other an end-to-end judge score. The
  source idea's separate `measurement` table would have duplicated the observation value.
- **Decision**: Bump the schema to 8 and add the immutable `protocol` table plus observation
  provenance columns: instrument kind/id/digest, rater kind/id/version, protocol id, sample size,
  aggregation and unit. Provenance is all-or-nothing on insert; an unprovenanced record is legacy
  and warns `OBS-002`. `analysis stats` refuses to compare groups with different protocols,
  instruments, raters or units unless `--allow-incomparable` is explicit, and records the caveat
  in the result. The report prints protocol, unit and instrument beside each measurement.
- **Consequences**: A numeric comparison now names the procedure it compares. The protocol id is
  immutable, so changing a procedure requires a new id. Legacy observations remain readable but
  are visibly unverified; comparisons involving them warn rather than silently passing.

### ADR-030: Nested event provenance
- **Date**: 2026-10-29
- **Status**: Accepted
- **Context**: The event log was flat, so a reviewer could see that a merge, cascade or report
  write happened but not which action caused it. The source mechanic used a per-program sequence
  plus root and parent ids to turn the log into a causal tree.
- **Decision**: Bump the schema to 9 and add `seq`, `root_id` and `parent_id` to `event`. `record`
  allocates the next per-program sequence inside the writer transaction; a parent must already
  exist in the same program, and the child inherits its root. A root event points at itself.
  `events --tree ROOT` renders the descendants breadth-first and `events --path EVENT` renders the
  root-to-event chain. Legacy events keep `seq` 0 and no root.
- **Consequences**: New events can be audited as a cause tree without a second store. A parent
  that crosses a program boundary or does not exist is refused. The flat `events` listing remains
  the default, so existing scripts are unaffected.

### ADR-031: Self-produced metric quarantine
- **Date**: 2026-10-29
- **Status**: Accepted
- **Context**: A measurement produced by the system under study could enter the evidence base and
  be compared with an independent measurement as if they were the same kind of observation. The
  source idea classified a producer by module path; the engine has no module-under-study registry,
  so that automatic classification would have been guesswork.
- **Decision**: Bump the schema to 10 and add `provenance_class`, `producer_path` and
  `producer_digest` to `observation`. The class is `independent`, `self_reported` or
  `unclassified`; a self-reported value must name its producer path, and a producer digest is
  validated when supplied. `analysis stats` refuses a comparison involving a self-reported group
  unless `--allow-self-reported` is explicit, and refuses a group that mixes self-reported and
  independent rows. The report prints self-reported measurements in a separate table. `OBS-003`
  warns on unclassified rows and `OBS-004` on self-reported rows.
- **Consequences**: Self-reported numbers stay available for diagnosis but cannot silently support
  an independent comparison. The operator must state the class; the engine does not infer it from
  a path. Legacy observations are unclassified and warn rather than being retroactively labelled.

### ADR-032: Failed Claims Are Revived Only by Revision
- **Date**: 2026-10-29
- **Status**: Accepted
- **Context**: `set_verdict` allowed a claim to move from `FALSIFIED`, `RETRACTED` or `INVALIDATED`
  back to `PROVEN` or `NUMERIC`. The verdict history kept the failure, but the latest status won,
  so a negative result could be overwritten in place.
- **Decision**: Refuse any transition from a failed status (`FALSIFIED`, `RETRACTED`,
  `INVALIDATED`) to a non-failed status. A failed claim may still move to another failed status to
  correct the label. Reviving the assertion requires `claim revise`, which creates a new head that
  starts `UNVERIFIED`.
- **Consequences**: A failure stays a failure in the live graph; the new attempt is a new claim
  with its own evidence and verdict history. The status vocabulary is unchanged, and deliberate
  corrections remain possible through a revision.

### ADR-033: New Test After a Sibling Failure Is Visible
- **Date**: 2026-10-29
- **Status**: Accepted
- **Context**: Attempt authority is per test. Creating a new test after a failed attempt on the
  same claim is a new evidence path, but it can also be a way to bypass the authoritative failure
  without recording why the new test is independent.
- **Decision**: Add `TEST-002` as a warning when a test's `created_at` is later than a
  `subject_failed` attempt of another test on the same claim. The warning names both tests; it does
  not block the new test or promotion.
- **Consequences**: The bypass is visible in `check` and reports, while legitimate new tests remain
  possible. A future rule could require a recorded independence reason; that would be a new
  contract and is not part of this change.

### ADR-034: Superseded Claims Are Read-Only
- **Date**: 2026-10-30
- **Status**: Accepted
- **Context**: Revisions moved edges to the head but left the old claim addressable. A verdict,
  observation, test, edge or prerequisite could still be attached to the superseded row, creating
  evidence that looks live but is not on the current assertion.
- **Decision**: Refuse a new verdict, observation, test, outgoing or incoming edge, or prerequisite
  link on a claim with `superseded_by` set. The head is the only live target; history remains
  readable through `claim history` and the old verdict trail.
- **Consequences**: The live graph has one target per assertion. A caller that names the old id
  gets the Error/Why/Fix triad naming the head. No schema change is needed.

### ADR-035: Deterministic Lexical Search Without an Index
- **Date**: 2026-10-30
- **Status**: Accepted
- **Context**: The graph could only be read through lists and budgeted views. Finding a phrase
  across claims, sources, questions and hypotheses required opening each table, and the reference
  research graph already ranks a phrase before scattered terms.
- **Decision**: Add `engine/search.py` and `search QUERY`. It scans program-scoped rows in
  identifier order, scores an exact phrase before matched terms, returns the matched field and a
  centred snippet, hides superseded claim revisions by default, and packs text output through the
  existing budget. No persistent index and no FTS5 dependency.
- **Consequences**: A result cannot be stale and the standard-library-only contract holds on every
  Python 3.10 build. Search is lexical, not semantic; a future embedding index would be a new
  adapter, not a change to this ranking rule.

### ADR-036: Split Sources Are Detected, Not Merged Automatically
- **Date**: 2026-10-30
- **Status**: Accepted
- **Context**: A source registered twice splits its provenance and doubles its apparent evidence.
  The reference graph normalizes DOIs and titles before ingest, and the duplicate-file tool groups
  exact identities before reporting.
- **Decision**: Add `engine/duplicates.py`, `source duplicates` and the `DUP-002` warning. DOIs are
  stripped of resolver prefixes and case-folded; titles are accent-, case- and punctuation-folded;
  sources group by DOI, then normalized title/year, then title alone. Only DOI and title/year groups
  warn; a title-only match is a variant. The lowest identifier is the suggested survivor.
- **Consequences**: Hard duplicates become visible in `check` without deleting history or crossing
  a program boundary. A source merge would change provenance, so it stays a deliberate human action
  rather than an automatic repair.

### ADR-037: Calibration Scores Recorded Confidence
- **Date**: 2026-10-30
- **Status**: Accepted
- **Context**: Every hypothesis stores the confidence recorded before its outcome, but nothing
  compared that probability with what happened. The reference research archive keeps a calibration
  log, and the N=1 engine warns when a small sample cannot support a confident reading.
- **Decision**: Add `engine/calibration.py` and `analysis calibration`. `SUPPORTED` scores 1,
  `REFUTED` 0, and `INCONCLUSIVE` is excluded from the score but counted in coverage. Report the
  Brier score, clipped log loss, base-rate baseline, skill score and fixed reliability bins; label
  a resolved set below `--min-n` descriptive and a one-sided set non-discriminating. The CLI appends
  one `hypothesis.calibration` event; the report calls the pure summary.
- **Consequences**: A program can see whether its probabilities were calibrated without changing a
  hypothesis. Calibration is a scoring rule, not a posterior, and it does not touch verdicts.

### ADR-038: AI output enters as UNVERIFIED with hash-only provenance
- **Date**: 2026-11-02
- **Status**: Accepted
- **Context**: Automating sweeps, idea generation and drafting needs the engine as skeptic:
  AI text is a hypothesis source, never evidence. Stage-2 verification found three bypasses
  in a naive design: `PROVEN` needs only a free-text kill-test name and evidence string
  (presence, never validity), `invalidate`/`retract`/`merge` destroy with free-text reasons,
  and the CLI verdict path never records an actor, so AI and human verdicts were
  indistinguishable. It also found that quote text is unverifiable by construction (the
  engine stores no body), that model-supplied shell would execute via `shell=True` in test
  runs, and that no network import exists in the engine to guard.
- **Decision**: Add `engine/ai.py` plus a schema-11 `ai_artifact` table (kind, model id,
  prompt/output SHA-256, cited source ids, optional claim/hypothesis/test links). Raw
  prompt/output bytes are never stored. Ingest creates `UNVERIFIED`/`PREREGISTERED` rows
  linked to the artifact or refuses (`ai.reject` event keeps the failed run flagged). The
  adapter never calls `set_verdict`, `invalidate`, `retract`, `merge` or `record_outcome`;
  CLI `verdict`/`outcome` gain `--actor` (default `agent`, adapter stamps `model:<id>`).
  Test proposals come only from fixed deterministic templates; free-form model shell and
  the external API are refused in code. Integrity adds `AI-001` (unresolvable AI citation),
  `AI-002` (AI-origin `PROVEN` with no twice-passing test) and `AI-003` (AI test off its
  template). The event-log-only alternative was rejected because the claim-to-artifact
  join needed for `AI-002` is not queryable from free-text event detail. Draft assembly
  reuses `report` digests, refuses on error-level findings, withholds non-surviving claims
  with their status, and never writes a verdict.
- **Consequences**: A fabricated source id fails closed at ingest; a fake quote against a
  real source stays `UNVERIFIED` until a kill test it cannot pass. Per-claim kill tests
  with real discriminating power remain researcher-authored; template probes prove the
  plumbing, not the science. The external adapter is a later ADR, not this change.

### ADR-039: Diff refuses non-object snapshot lines
- **Date**: 2026-11-03
- **Status**: Accepted
- **Context**: `export --check` reports a tampered snapshot whose JSONL line is valid JSON
  but not an object (for example `[1, 2]`) as a digest mismatch, while `diff` crashed on
  the same file with `AttributeError` in `load_jsonl`. The first-30 audit reproduced the
  crash against the current head; the export-side guard from the earlier malformed-snapshot
  fix did not cover the diff path.
- **Decision**: `engine/diffing.py load_jsonl` refuses any non-dict record with an
  `EngineError` Error/Why/Fix triad naming the line number, matching the existing
  malformed-JSON refusal. `verify_export` keeps its pinned behaviour of reporting
  `ok=False` with a count mismatch for the same input.
- **Consequences**: A tampered snapshot fails closed in both commands with no traceback.
  `diff_records` keeps its `List[dict]` contract; file-level refusal is the boundary.

### ADR-040: Harden AI ingest citations, actor default and file boundary
- **Date**: 2026-11-03
- **Status**: Accepted
- **Context**: Stage-2 verification of the AI integration found three gaps around a
  sufficient core: a claim with a valid `source_ref` but one fake `cited_json` entry
  entered as `UNVERIFIED` with only an async `AI-001` flag (promotion not blocked in
  code); AI-proximate ingest/test events defaulted to `agent`, so AI/human actions were
  indistinguishable without operator discipline; `--prompt-file/--output-file` inside the
  checkout would commit raw payloads despite the hashes-only DB invariant.
- **Decision**: Validate cited existence in-program at ingest time (`sweep` stays outside
  the gate as pre-source notarization) and require an empirical `source_ref` to appear in
  the cited list; both refuse with `ai.reject`, closing the divergence without a schema
  change. Default AI-proximate ingest/test actors to the artifact's `model:` identity
  unless `--actor` is explicit. Refuse model I/O paths resolving inside the project
  checkout in `engine/cli.py`. No new loop engine code: the automation is the documented
  gated operator sequence `sweep -> extract/idea -> propose-test -> verify -> verdict ->
  draft`. `fetch_external` stays a refusing stub; no new templates.
- **Consequences**: A fabricated cited entry dies at entry with a flagged run; copy-paste
  around `ai ingest` remains operator malfeasance, not a code path, and stays visible via
  the artifact join and `AI-002`. Raw payloads cannot enter the repo through the CLI.
  `AI-001` remains as the backstop for legacy rows and direct DB edits.

### ADR-041: Test identity binds the expected exit and the timeout
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-979: `evidence.binding()` covered the command, the negative control,
  the engine code and the declared inputs, but not `expect_exit` or `timeout_seconds`.
  A pass is `exit_code == expect_exit` inside a bounded run, so editing either after a
  twice-passing verification silently redefined what the recorded evidence proved.
- **Decision**: Fold `expect_exit` and `timeout_seconds` into the command-identity hash
  in `evidence.binding()`; no schema change. Groups verified under the weaker identity
  read as stale (`EVID-005`) until re-verified, exactly like a command edit today.
- **Consequences**: Post-verdict edits to the expected exit or the timeout retire the
  group instead of redefining the pass. One upgrade cost: pre-existing verified groups
  need one fresh `test verify` to rebind under the stronger identity.

### ADR-042: Retraction covers every row of the retracted work
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-980. `retract_source` retired only the single cited row: a twin row
  sharing the normalized DOI stayed `active`, so the retraction was bypassed without
  touching the retracted record. `DUP-002` already detects the split, and ADR-036 keeps
  detection advisory, but nothing closed the bypass at retraction time.
- **Decision**: `retract_source` resolves the work identity via `normalize_doi` and
  retracts every same-program sibling row with its claims in one transaction; the CLI
  names the covered twins. No schema change, no insert-time refusal: `DUP-002` stays the
  detection path and the advisory-merge workflow is untouched. Full terminality
  (refusing `retracted -> active`) is deliberately not added: reinstatement after a
  withdrawn retraction is pinned behavior
  (`test_reinstatement_requires_a_note_and_keeps_claim_verdicts`) and stays a per-row
  operator action with its claim verdicts preserved.
- **Consequences**: A twin row can no longer shelter live claims past a retraction;
  `PROV-003` stays clean without a second pass. Cross-program rows are out of scope:
  programs are separate boundaries and retract in their own scope.

### ADR-043: Collapse bulk tripwire and missing-volume finding
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-982 and IDEA-974. `invalidate`/`retract_source` retired unbounded
  record sets in one command; and a moved evidence folder turned every `NUMERIC` claim
  stale at once, burying the single root cause under N `EVID-005` errors.
- **Decision**: `CASCADE_BULK_LIMIT = 10` tripwire in `engine/cascade.py`: collapses
  retiring more than 10 records refuse unless `allow_bulk` (`--allow-bulk` on
  `claim invalidate` and `source retract`); the refusal names `cascade preview` for
  inspection. When 3 or more stale `NUMERIC` claims in one program share a missing
  ancestor folder, `check` reports one `EVID-011` volume error instead of per-claim
  `EVID-005`s; smaller or heterogeneous stale sets keep per-claim findings.
- **Consequences**: Fat-fingered program-wide collapses need an explicit opt-in; a
  moved folder reads as one error naming the volume and the count. Ten and three are
  tripwires in the MIN_GROUP tradition, not safety proofs; the limits registry
  (IDEA-1613, Proposed) stays the follow-up.

### ADR-044: Anchored event ledger (schema v12)
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-981. The event log had no tamper evidence: deleting the newest
  rows was invisible. `event` gains `prev_hash`/`event_hash` (schema v12 with an
  additive 11 -> 12 migration); every new row chains to its program predecessor.
- **Decision**: `record()` recomputes the tip digest and refuses to extend a broken
  chain; `verify_ledger()` replays each program and `check` reports every break as
  `LEDGER-001`; `events --verify` exposes the same replay on demand. Rows written
  before v12 carry no digest and are grandfathered: the chain restarts at the first
  hashed row instead of condemning the archive.
- **Consequences**: Silent log edits surface as errors naming the row; legacy
  databases keep a clean gate after migration. Cross-program chains stay separate:
  the hash restarts per program, matching the causal-tree boundary.

### ADR-045: Preregistered analysis plans and the amendment ledger (schema v13)
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-986 and IDEA-993. Comparisons ran without declared predictions,
  so unmatched runs could not be told apart from planned ones; and hypothesis or
  protocol text had no correction path, forcing direct database surgery for typos.
- **Decision**: New `analysis_plan` table (`analysis plan` preregisters a claim's
  baseline/treatment pair with a prediction before data is seen);
  `claim_statistics` accepts `--plan`, cites it in the result, and warns
  `exploratory` when plans exist for the pair but none is cited. New `amendment`
  table: `hypothesis amend` and `protocol amend` correct live records with a
  mandatory reason, keep the original registration timestamp and digest, and append
  the before/after to the ledger plus a causal event. Closed hypotheses are frozen
  (register a new one); protocols stay immutable except for measures text.
  `plan-list` is deliberately omitted: plan ids print at creation and surface in
  `events --kind analysis.plan`, which is enough discovery until a registry pass.
- **Consequences**: Planned vs exploratory comparisons are explicit in the result;
  typo corrections no longer bypass the record. No integrity finding is attached to
  exploratory runs yet: verdict-time linkage of evidence groups to plans is the
  follow-up, not this milestone.

### ADR-046: Coverage-gated consensus display
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-978. The consensus number weighted status by confidence with no
  coverage fraction: one untested stance, or a single cited source, could crown a
  claim with a confident-looking score.
- **Decision**: New `coverage()` (tested fraction over `PROVEN`/`NUMERIC`/
  `FALSIFIED` stances plus distinct cited sources) and `consensus_display()`: a
  number prints only with at least half the stances tested and never from exactly
  one source (unsourced questions judge on tests alone). `consensus()` stays a pure
  number for composition; the report, outline and brief views print the display
  string, which names the shortfall when it refuses.
- **Consequences**: Thin or single-sourced questions read as `insufficient coverage`
  instead of a score; well-tested questions are unchanged. The half-coverage bar
  and the source rule are tripwires, not proofs; tuning them is a calibration
  follow-up, not this milestone.

### ADR-047: Preview-bound collapse and retraction
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-975. `cascade preview` described the blast radius but the
  action never verified it: a status, edge or claim change between preview and
  action silently redefined what fell.
- **Decision**: `preview()` carries a digest over exactly the rows the action
  re-reads (claim id/status/supersession plus source id/status, canonical sorted
  form). `invalidate` and `retract_source` accept an optional `preview_digest`
  and refuse on mismatch, naming a fresh preview in the fix. The digest is opt-in
  so existing flows keep working; `cascade preview` also accepts a source ref and
  previews the retraction across twin rows. Single-writer scope means no lock is
  needed between a verified preview and its transaction.
- **Consequences**: Bound actions fail closed on drift instead of retiring a
  changed graph. Operators who skip the digest keep today's behavior with today's
  risk, stated in the refusal text.

### ADR-048: Reports refuse verdict-less programs
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-1103. `report()` rendered even with zero answered items: a
  program of bare claims produced a trustworthy-looking document with no
  adjudication behind it.
- **Decision**: `report()` refuses when the program holds claims but no verdict
  adjudicates any claim or hypothesis, naming `claim verdict` /
  `hypothesis outcome` and the WIP views (`brief`, `outline`, `scorecard`) in the
  fix. Empty programs still render scaffolding; `scorecard`, `brief` and
  `outline` are untouched.
- **Consequences**: Unadjudicated work can no longer ship as a report; WIP reading
  moves to the summary views. Three report fixtures gained a `FALSIFIED` verdict
  to keep exercising the rendered sections.

### ADR-049: Robust summaries and the polarity bit
- **Date**: 2026-11-04
- **Status**: Accepted
- **Context**: IDEA-988 and IDEA-989. `observation_summary` reported only the
  mean, so one extreme observation silently dragged the location; and keyword
  overlap dropped negations with the stopwords, so "S rises" vs "S does not rise"
  scored as near-identical while true paraphrases ranked lower.
- **Decision**: Summaries now carry median and MAD beside the mean; when they
  disagree the group deserves a second look before comparison (no auto-trim: the
  engine never rewrites data). Contradiction pairs and unlinked proposals carry
  an advisory-only `polarity_mismatch` bit plus a text marker; scores and ranking
  are untouched.
- **Consequences**: Skewed groups are visible in the summary dicts; negated
  opposition is flagged instead of outranked. No new gate, no refusals: both
  changes inform, they do not block.

### ADR-050: Audit wave 1 - total blast radius, thin consensus, Holm boundary
- **Date**: 2026-11-05
- **Status**: Accepted
- **Context**: Wave 1 audit of the pushed history found three verified gaps: (1)
  `retract_source` counted only direct citing claims for the bulk tripwire, so
  six direct claims with two dependents each retired 18 records without
  `--allow-bulk`; (2) `coverage()` allowed a single tested stance with no source
  to display `+1.0000` as consensus; (3) `holm_adjust` rejected only when
  adjusted `< ALPHA`, so an adjusted `p == 0.05` did not reject, against the
  standard Holm rule. The canonical gate also took 513s on Windows, and the
  README/Data Model omitted the v13 `analysis_plan`/`amendment` tables.
- **Decision**: (1) The retraction tripwire counts every `would_retire` entry
  from `_retraction_plan` (direct plus transitive), matching the preview digest;
  (2) `coverage()` requires at least two linked claims (`total >= 2`), so lone
  stances read as insufficient however tested; (3) Holm rejects when adjusted
  `<= ALPHA`. `run_test()` captures git/environment once per verification group
  instead of once per role, halving process spawns; README and ARCHITECTURE now
  list the v13 tables, with the README tightened to stay inside the 22_500-char
  cold-start budget.
- **Consequences**: Sharded retractions trip correctly; thin questions refuse;
  boundary families reject per standard; the demo runs in ~1s warm and the full
  suite drops proportionally. No binding change: git identity stays diagnostic.

### ADR-051: N1 suitable ports - correlation, batch stats-all, CSV import
- **Date**: 2026-11-05
- **Status**: Accepted
- **Context**: N1-Engine holds deterministic comparison mechanics plus CSV/GUI/domain
  models. Only stdlib-compatible advisory patterns fit the provenance/digest
  constraints; pandas, scipy, SQLAlchemy and PyQt are excluded by the
  standard-library-only non-negotiable.
- **Decision**: (1) `stats.pearson` plus `analysis correlation` computes advisory
  pairwise Pearson r paired by recording order, provenance-gated, read-only, never
  a `claim.stats` event so `OBS-001` still requires a real run; (2)
  `analysis stats-all` batches one baseline/treatment pair across every claim in a
  program with per-claim `EngineError` isolation and a multiple-comparison warning
  beyond `MAX_SAFE_CLAIMS=3`; (3) `observation import-csv` bulk-records
  `group_label,value` plus optional provenance columns through `add_observation`
  validation with per-row skip reasons; no CSV export, JSONL digests stay canonical.
- **Consequences**: Discovery gains a correlation view without a new gate;
  batch runs cannot be aborted by one bad group; N1 legacy values migrate without
  breaking digests. GUI, date windows, HTML reports, SQLAlchemy models and
  mutable settings remain deliberately unported.

### ADR-052: Golden coverage plus CSV template
- **Date**: 2026-11-05
- **Status**: Accepted
- **Context**: T-020 shipped three CLI paths with unit tests but no end-to-end
  composition proof; the CSV header contract lived in docs only.
- **Decision**: (1) `test_golden` drives `import-csv --template`, bulk import to a
  fresh claim, `analysis correlation` and `analysis stats-all` before `report --out`
  so the manifest stays clean; (2) `observation import-csv --template` prints the
  canonical header with no DB write (CLAIM/PATH optional when flagged).
- **Consequences**: Full surface stays composable; template removes guesswork with
  zero digest impact; default report bytes unchanged.

### ADR-053: Time windows, import dry-run, cross-claim Holm
- **Date**: 2026-11-05
- **Status**: Accepted
- **Context**: Stats could not slice by record time; CSV imports wrote before the
  user saw skip reasons; `stats-all` warned about multiplicity without adjusting it.
- **Decision**: (1) `--since/--until` on `stats`, `stats-all` and `correlation`
  bound the read to record time `at` (bare date = start/end of day, naive = UTC),
  stored in the result and event detail; (2) `import-csv --dry-run` reuses
  `add_observation` validation inside a rolled-back transaction; (3)
  `stats-all --holm` reuses `holm_adjust` for a display-only cross-claim table.
- **Consequences**: Temporal slicing without a domain model; safe migration preview;
  rigorous family view with no verdict change and unchanged default output.

### ADR-054: Trend time window
- **Date**: 2026-11-05
- **Status**: Accepted
- **Context**: T-022 gave windows to `stats`, `stats-all` and `correlation` but left
  `trend` full-range, so paired analyses disagreed on `n`.
- **Decision**: `trend --since/--until` bounds the fit to record time `at` with the
  same parser, re-indexing recording positions inside the window; window stored in
  the result and the `claim.trend` event detail.
- **Consequences**: Consistent windowing across all analysis reads; report totals
  stay all-time by design.

### ADR-055: Audit fixes for time windows
- **Date**: 2026-11-05
- **Status**: Accepted
- **Context**: Audit of T-021..T-023 found non-UTC `--since/--until` offsets compared
  as raw strings against `+00:00` record times, and `stats-all` folded invalid
  bounds into per-claim errors instead of refusing loudly.
- **Decision**: Normalize every bound with `astimezone(UTC)` before comparison;
  `batch_statistics` validates bounds once up front; flag hint names the offending
  flag (`--since` vs `--until`).
- **Consequences**: Correct cross-timezone windows; invalid batch flags exit loudly;
  no schema or default-output change.

### ADR-056: Merge six research projects into one host without forking them
- **Date**: 2026-11-07
- **Status**: Accepted
- **Context**: lattice, N1-Engine, fluid-universe, PNN, obezite-mekanizma-projesi and
  Atlas each hold research mechanics that the lifecycle host lacks, while the host
  already owns programs, sources, claims, hypotheses, kill tests, verdicts,
  observations, reports and audit. Forking or moving the sources would freeze six
  running projects and lose their history. The host is ASL-1.1; the sources are
  AL-1.1 or ASL-1.1 and all name the same licensor.
- **Decision**: Grow this repository in place as the host and copy committed source
  code into five explicit layers: `engine/` (stdlib-only lifecycle), `adapters/`
  (lattice discovery, ingest, extraction, analysis, synthesis, inquiry, meta and
  snapshots), `studio/` (lattice web, MCP, API and CLI surfaces), `experiments/`
  (N1 models, analysis, importer) and `domains/` (isolated PNN, fluid_universe,
  obezite and atlas packs). Packs use only the public engine API and may not import
  another domain. External data (obezite corpus, PNN outputs, fluid results, Atlas
  media, source databases) stays outside the host and is referenced by path plus
  digest. Every source stays runnable; only committed `HEAD` is copied, pinned in
  `docs/merge/SOURCE-INVENTORY.md`, and every copied file keeps its notice.
- **Consequences**: One lifecycle graph can cite domain evidence without importing
  domain data; the four domain packs remain independently removable. The host keeps
  its standard-library-only core, while a pack's optional scientific dependencies are
  declared and confined to that pack. N1's PyQt GUI is the only deliberately
  unported surface. The source repositories are read-only inputs whose SHAs and
  suites are re-checked after the merge. Rollback is the pre-merge branch point
  `563f27a` on `master`.

### ADR-057: Schema 14 carries portable papers, experiments and pack boundaries
- **Date**: 2026-11-07
- **Status**: Accepted
- **Context**: The merge must absorb lattice paper metadata, N1 experiment
  records and isolated domain packs without forcing source databases into the
  host. Existing graph columns cannot model paper venue/arXiv/tags, repeated
  intervention metrics, or a pack's external data root.
- **Decision**: Raise the host schema to 14. Add `source.arxiv`, `venue`,
  `abstract`, `tags`, `study_type`; add `experiment_intervention`,
  `experiment_metric_definition`, `experiment_metric` and `experiment_event`;
  add `domain_pack` and `migration_run`. Inspect a source database read-only,
  hash the file, then apply rows in one transaction and record
  `(source, source_digest)` once. Source data stays external.
- **Consequences**: A lattice or N1 snapshot imports without modifying its
  origin; a repeated snapshot is refused; packs declare a version, API version,
  data root and manifest digest instead of importing another domain. Migration
  drops lattice edge kinds the host ontology cannot express and reports the
  count, rather than inventing a relation.

### ADR-058: Ported packages keep their source namespaces and external roots
- **Date**: 2026-11-07
- **Status**: Accepted
- **Context**: M2-M4 copied the lattice modules, the PNN pipeline, the
  fluid-universe verification and physics packages, the obezite ledger tools
  and the Atlas pack. Importing them as flat host modules would collide with
  the host's own `models`, `analysis` and `web` names; copying their data would
  freeze six running projects.
- **Decision**: Use `adapters.lattice`, `studio`, `experiments`, `domains.pnn`,
  `domains.fluid_universe`, `domains.obezite` and `domains.atlas`. Rewrite only
  import paths and root resolution. Sources of truth stay external: fluid
  `results/`, PNN `output/`, the obezite ledger/corpus and Atlas uploaded media
  are referenced by path and digest. Each pack carries a `NOTICE.md` naming the
  source SHA, license and modifications. `tests/test_domain_isolation.py`
  fails on a cross-pack, adapter, studio or experiment import.
- **Consequences**: 1,060+ host unittest contracts and 148 Atlas pytest
  contracts run against the copied code. The only unported surface remains
  N1's PyQt GUI; N1 models, analysis, CSV import and database migration are
  ported. Packs remain independently removable.


### ADR-059: Port gauge series and terminal chart primitives
- **Date**: 2026-11-08
- **Status**: Accepted
- **Context**: The 50-project scan found one reusable primitive missing from the
  lifecycle host: gauge's numeric series parsing, summaries, percentiles,
  histograms, box plots and terminal charts. The host has statistical tests but
  no compact display primitives for reports and experiment summaries.
- **Decision**: Copy gauge's series.py and 
ender.py into engine/series.py
  and engine/charts.py, preserving the source contracts and tests. Keep gauge
  active; store its SHA and notice in engine/NOTICE-gauge.md.
- **Consequences**: Reports and experiment summaries can use one stdlib-only
  series vocabulary. No third-party dependency is added. Other scanned projects
  (games, compilers, chains, model harnesses) are not lifted into the core.

### ADR-060: Rust binary is the canonical runtime entry point

- **Date**: 2026-11-23
- **Status**: Accepted
- **Context**: The Rust crate now covers schema-14 storage, the core graph, evidence, reports, cascades, measurements, analysis, AI artifacts, studio surfaces, discovery and several domain packs. The Python CLI remains a compatibility surface, but operators should use one canonical runtime.
- **Decision**: Ship `research-engine` / `research-engine.cmd` launchers that build (when needed) and execute the Rust release binary. Python `-m engine` is retained as a compatibility entry point for the remaining Python-only modules and the contract test suite.
- **Consequences**: The canonical regression gate includes `cd rust && cargo test`; the Python suite verifies compatibility. No Python source is deleted before its Rust replacement has parity evidence.

### ADR-061: retire wholesale imports and their source-only tests

- **Date**: 2026-11-23
- **Status**: Accepted
- **Context**: The merge of six source projects copied their Python trees into `domains/` and `adapters/`. Porting every function one-for-one produced ~50 top-level Rust CLI namespaces and a fragmented runtime. The source audit records 0 host-definition gaps for these projects, and the canonical Rust engine now provides a unified `run` entry point.
- **Decision**: Remove the wholesale copies (`domains/{pnn,fluid_universe,obezite,atlas}`, `adapters/lattice`) and the test directories that exercise only those copies. Retire the 50 per-module Rust CLI namespaces; keep the lifecycle commands plus `run analyze` and `run execute`. No test assertion was weakened: tests for deleted production code were removed with the code.
- **Consequences**: The Python compatibility suite shrinks to the host lifecycle tests. Domain capabilities remain available through the Rust engine and the external data roots via the pack registry. See `docs/CONSOLIDATION.md` for the recovery location.

### ADR-062: retire imported-surface namespaces and the obezite source checkout

- **Date**: 2026-11-23
- **Status**: Accepted
- **Context**: After ADR-061, the CLI still exposed the imported surfaces (`lattice*`, `studio`, `atlas`, `pnn-safety`, `mcp`, `web`, `client`) and `run` carried only three capabilities. The obezite source checkout remained alongside the merged host.
- **Decision**: Retire those 12 CLI namespaces, exposing the retained capabilities as eight `run execute` capabilities in four subsystems (`catalog`, `candidate`, `bridge`, `corpus`). Remove `projects/obezite-mekanizma-projesi` from the workspace; its data remains an external pack root and its Rust capabilities remain behind `run`.
- **Consequences**: The only CLI surfaces are the lifecycle commands and `run`. Recovery copies of removed trees are recorded in `docs/CONSOLIDATION.md`. No test assertion was weakened.

### ADR-063: collapse the domain Rust modules into engine subsystems

- **Date**: 2026-11-24
- **Status**: Accepted
- **Context**: ADR-061/062 retired the imported Python trees and the per-module CLI namespaces, but 52 `rust/src/domains_*.rs` modules remained. Only five were reachable from the cohesive `run` facade; the rest were dead implementation weight from the one-for-one porting effort.
- **Decision**: Delete 47 unreachable `domains_*` modules, remove their dependency tests, and rename the five retained modules to `engine_bridge`, `engine_corpus`, `engine_rules`, `engine_safety` and `engine_screen`. `run execute` is the only entry point for these capabilities, grouped as `bridge.*`, `corpus.*`, `candidate.*` plus `catalog.*` (`lattice.rs`).
- **Consequences**: The crate has five cohesive engine subsystems instead of 52 domain modules. Tests for deleted modules were removed with the code; no assertion in the retained tests was weakened.

### ADR-064: make Rust the complete runtime and remove the Python engine

- **Date**: 2026-11-24
- **Status**: Accepted
- **Context**: ADR-061..063 removed the wholesale imports and collapsed the domain modules, but `engine/`, `studio/` and `experiments/` Python packages and 675 Python tests remained as the compatibility/test surface. Five CLI behaviours (`claim merge/revise`, `hypothesis card/amend`, `analysis plan`) plus `source duplicates` and `analysis stats-all` still lacked Rust equivalents.
- **Decision**: Port all seven remaining behaviours into `rust/src/runtime_*.rs` with cross-implementation parity checks and Rust integration tests. Switch `.aikit/project.json` `test_command` to `cargo test --manifest-path rust/Cargo.toml && python -m unittest tests.test_projects_scan`. Remove the `engine/`, `studio/` and `experiments/` Python packages, the Python test suite and the dev-only parity scripts (recoverable under the approved temp area). `tests/test_projects_scan.py` is retained because it checks documentation, not the removed runtime.
- **Consequences**: The engine is one Rust crate with one CLI and no Python runtime. The gate exercises the Rust suite. Behaviour that was Python-only is now covered by Rust integration tests; no retained assertion was weakened. The Python sources were archived rather than hard-deleted.

### ADR-065: complete the integrity finding vocabulary

- **Date**: 2026-11-24
- **Status**: Accepted
- **Context**: After ADR-064 the Rust `check` command implemented 30 of the 41 finding codes the Python `integrity.check` emitted. Missing: `DUP-001`, `DUP-002`, `EMPTY-001`, `PRE-001`, `SCOPE-001`, `TEST-002`, `EVID-005/006/009/010/011` and `AI-001/002/003`.
- **Decision**: Port all eleven checks into `rust/src/integrity.rs`, reusing the existing `killtest`, `runtime_sources` and `provenance` helpers, and expose `ai::matches_template` for `AI-003`.
- **Consequences**: Rust and Python now emit the same 41-code finding vocabulary. A seeded-graph parity check compares the emitted codes exactly; a Rust integration test locks the new checks in.

### ADR-066: accept bound kill tests and render screening tables correctly

- **Date**: 2026-11-26
- **Status**: Accepted
- **Context**: Building the endogenous-fructose research program exposed three defects. `test add --claim` followed by `claim verdict --status PROVEN` still raised `EVID-001` because integrity read only the denormalized `claim.kill_test` text, not the bound `killtest` row. The generated report emitted an unlabeled PRISMA screening table with a broken separator. `validate_choice` repeated the offending value in its error (`unknown source kind: review: review`).
- **Decision**: `EVID-001` now treats a bound kill test as a named kill test; the report screening table uses the status labels and a separator with one column per header; `validate_choice` names the offending value once. Added regression tests for each fix, including a failing-first check.
- **Consequences**: The documented workflow (bind a test, then promote) no longer needs a hand-written `kill_test` string, reports render valid Markdown tables, and invalid choices produce one value. No research claim or verdict was changed by these fixes.

### ADR-067: judge tests by the current binding and filter report contradictions

- **Date**: 2026-11-26
- **Status**: Accepted
- **Context**: Extending the endogenous-fructose program exposed four coupled defects. The report listed every support x contradict cross-product in a question (16 and 39 pairs for two questions), pairing topically unrelated claims. `research_counts` counted superseded revisions as live claims, so an inventory could say 45 claims while only 44 heads existed. After `claim revise`/program growth invalidated a test's input hash, `EVID-008` and `EVID-009` still read historical run groups, so an amended test with a new control was judged against its pre-amendment group and raised a false `EVID-009` error. The CLI had no way to declare a control on an existing test, forcing a delete-and-recreate workaround.
- **Decision**: Report contradictions now include only live claims (not superseded, `RETRACTED` or `INVALIDATED`) whose assertions share at least two content words, and the report lists the topic-filtered pairs. `research_counts` counts live heads as `claim` and reports superseded revisions as `claim_history`. `EVID-008` and `EVID-009` use `killtest::current_verified_groups`, which matches the current code, input and command binding. Added `test amend --control CMD [--input PATH ...]` with a hash-chained `test.amend` event; old runs stop matching the new binding and must be re-verified. Regression tests cover each behaviour; the integrity binding test reproduces the observed stale-group false error.
- **Consequences**: Reports show relevant tensions instead of a cross-product, inventory numbers match the live graph, integrity no longer judges an amended test by stale runs, and a control can be declared without deleting history. Re-verification remains mandatory after an amendment; no research claim or verdict was weakened.


### ADR-068: rebind test targets and stop flagging revision quotes

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: Correcting a claim quote during the endogenous-fructose program exposed two engine gaps. `claim revise` leaves bound kill tests pointing at the superseded claim, and `REV-002` asks the operator to rebind them, but `test amend` had no `--claim` option, so the only fix was to create a new test. `EVID-010` also counted superseded claims in its quote corpus, so every revision that reused its evidence quote was reported twice as a `duplicate_quote`, even though reusing the same quote is the intended evidence-preserving behavior.
- **Decision**: Add `--claim REF` to `test amend`: it rebinds the target to a live claim in the same program and refuses a superseded or foreign claim, recording a `test.amend` event. Exclude superseded claims from the `EVID-010` quote corpus. Added regression tests for claim rebinding, refusal of a superseded target, and a revision that reuses its quote.
- **Consequences**: The documented fix for `REV-002` is executable without creating throwaway tests, and a legitimate revision no longer raises a false information-poor-quote warning. Rebinding only changes the target; command, control and input identity are untouched, so a previously verified run still counts until the command or inputs change.

### ADR-069: generated evidence-gaps section in reports

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: The endogenous-fructose report listed every claim inside its question, so the program's central finding -- that nine live claims record missing evidence, mostly the absence of a direct human fructose or sorbitol endpoint -- was only visible by reading `scorecard` or scanning verdicts. A reader of the report could not tell which claims are open gaps or why. No engine surface answered "what is missing for this program?" in the report itself.
- **Decision**: `report` now emits an `## Evidence gaps` section between Questions and Hypotheses. It lists every live `UNKNOWN` claim (not superseded, not `RETRACTED` or `INVALIDATED`) with its owning question and the evidence note from its latest `UNKNOWN` verdict, falling back to "reason not recorded". Superseded and retracted claims are excluded. Added a regression test that covers the section, the note, the owning question, and exclusion of proven and retracted claims.
- **Consequences**: The report states its own open gaps and the recorded reason for each, so the missing human-fructose endpoint evidence is explicit in the deliverable instead of requiring a second command. The section is generated from the graph like every other number, so it cannot drift from the verdicts.

### ADR-070: generated bibliography of every registered source

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: The generated report disclosed screening counts but never listed the sources themselves, so the deliverable carried no citations. A reader could not see the DOIs behind the claims, check the year of a study, or learn which sources were screened out and why. For a research engine whose premise is provenance, a report without a bibliography was the largest remaining gap in the deliverable.
- **Decision**: `report` now emits a `## Sources` section between Source screening and Questions. It lists every registered source in year order (undated last, id as tiebreaker) with id, year, title, identifier and screening status including the exclusion reason. The identifier column shows `doi:<doi>`, else the URL, else the literal `no DOI or URL`. Screened-out sources stay in the list so the record remains complete. Added a failing-first regression test covering a DOI source, a URL source, an identifier-less source and an excluded source.
- **Consequences**: The report is now self-contained as a citable deliverable: every claim's source can be looked up in the same document. The bibliography is generated from the registry, so it cannot drift, and the absence of an identifier is disclosed rather than hidden. A migration-era source without DOI or URL is visible instead of silently indistinguishable from a cited one.

### ADR-071: question rows name the source behind each empirical quote

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: After ADR-070 added a bibliography, the citation chain was still broken inside the report: an empirical claim's provenance cell read only `quote at Results`, so two claims quoting different papers at the same locator were indistinguishable, and a reader could not tell which bibliography entry backed a number. The `source_id` was stored on every empirical claim and simply not rendered.
- **Decision**: `provenance_cell` now prefixes the source id for empirical claims (`s_000007 quote at Abstract`) and names it for derived claims, falling back to `quote with no source` when a legacy row has neither. Added a failing-first test with two claims on different sources that share the locator and asserts each row names only its own source.
- **Consequences**: Every empirical row in the report can be traced to the bibliography without a second command. The change is display-only; the stored provenance and every integrity rule are unchanged.

### ADR-072: report discloses stale kill-test runs

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: The report's kill-test table printed the latest run's PASS/FAIL only. A run records the command, code-tree and input fingerprints it was produced under, and the engine already treats a mismatch as stale for `NUMERIC` evidence, but the report rendered a stale run exactly like a current one. After any engine edit all 57 provenance tests in the endogenous-fructose program still showed `PASS (exit 0)` while `test verify` would have produced a different binding. The deliverable therefore overstated its verification state.
- **Decision**: Each row now compares the latest run's `command_sha256`, `code_sha256` and `inputs_sha256` with the test's current binding and appends ` — stale` when any differs or the binding cannot be computed. Added failing-first tests for a stale code binding and a changed command, plus a fresh-run control assertion. Re-verified all 57 program tests afterwards so the regenerated report shows no stale rows.
- **Consequences**: A PASS in the report now means the run matches the current engine, command and inputs; anything else is labelled. The change is display-only and no integrity rule was relaxed. Re-verification remains a deliberate act after a code change.

### ADR-073: warn when a closed question records no answering claim

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: `question close` is the act of concluding a research question, but the engine only flipped `status` to `closed`. `GAP-001` covered open questions with no evidence, while the opposite state -- a closed question with no claim marked `answers` -- had no rule. A program could therefore report its questions as closed while the deliverable never states what was concluded, and the report would show `status: closed` with only supporting or contradicting claims.
- **Decision**: Added `GAP-003` (warning): a closed question with no claim linked as `answers` is reported, with a fix that links the answering claim or reopens the question. Added a failing-first test that closes one answered and one unanswered question and asserts the rule fires only for the unanswered one. README lists the new code.
- **Consequences**: A program can no longer appear concluded without naming its answer, and `check` surfaces the gap before delivery. The rule is a warning so existing closed questions are reported rather than retroactively broken; `answers` was already a supported stance, so no schema change was needed.

### ADR-074: audit question close and add question reopen

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: `close_question` flipped `question.status` to `closed` without recording when or by whom, even though its own error text said "closing twice would hide when the question was actually resolved" and the README claimed material state changes are logged. The question table only has `created_at`, so a close time was unrecoverable. There was also no way to reopen a question, although `GAP-003` advised it.
- **Decision**: `close_question` now writes a `question.close` event with actor and timestamp inside the same transaction, and takes an `--actor` flag (default `agent`). Added `question reopen` (symmetric, writes `question.reopen`, refuses an already-open question) so the gap's fix is executable. Extended the closed-question test to assert both events, the refusal of a double reopen, and that GAP-003 clears after reopening. Narrowed README item 16 to the actions the ledger actually covers instead of claiming every non-verdict action is logged.
- **Consequences**: Closing and reopening are auditable and a question's resolution time survives. The README no longer overstates the ledger's scope. Live check confirmed the loop on `q_000006`: close produced `GAP-003`, reopen cleared it; all 57 kill tests re-verified after the rebuild.

### ADR-075: global flags after subcommands and a human-readable claim show

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: Driving the citizen from a shell exposed two CLI defects. `--json` and `--db` were declared on the root parser only, so the natural invocation `claim show c_000062 --json` failed with exit 2 (`unexpected argument '--json' found`), and only the prefix form worked. Separately, `claim show` printed the raw stable JSON even in text mode, unlike every other `show`/`list` command, so a reader got a JSON blob where a summary was expected; the record carries provenance, links and verdict history that were all invisible without piping through a JSON tool.
- **Decision**: Both root flags gained `global = true`, so they are accepted before or after the subcommand; `--json` still selects machine output and `--db` still selects the database. `claim show` now prints a compact text summary: id, status, confidence, kind, assertion, source and locator, quote, basis, supersession and revision note, every edge, and the latest verdict's status, actor and timestamp. `--json` keeps returning the full record unchanged. Added failing-first tests for both behaviors: one parses the after-subcommand forms and asserts the flags took effect; the other runs `cli::run` and asserts the summary sections while the JSON payload keeps the record id.
- **Consequences**: Scripts and humans can place flags where they expect, and `claim show` is usable without external JSON tooling while `--json` remains the stable machine contract. Output text is not part of the manifest digest, so no artifact or evidence binding changes.

### ADR-076: source show and test show text views

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: After ADR-075 made `claim show` human-readable, `source` and `test` still had no `show` subcommand at all. Inspecting a source required `--json source list` and scanning; inspecting a test's control, inputs, current binding and verification state required `test runs` plus `inventory`. For a program with 31 sources and 67 tests, that meant several commands to answer "what is this source, and is this test currently verified?". The information existed in the graph but had no view.
- **Decision**: Added `source show REF` and `test show REF`. `source show` prints id, status, screening and reason, kind, year, authors, DOI/URL, venue, status note, the bound claims with their statuses, and any sources sharing its DOI or normalized title. `test show` prints target, command, expected exit and timeout, declared control, declared inputs, the current code/command/input binding prefixes, the current verified run groups, and the latest run with a `— stale` marker when it no longer matches the binding. Both keep returning the full record under `--json`. A regression test runs both through `cli::run` and asserts the key lines.
- **Consequences**: Source provenance and test verification state are one command away without JSON tooling, and the duplicate and staleness information that `check` acts on is visible where the record is inspected. Display-only change; no stored data, verdict or binding moved.

### ADR-077: test list reports verification state

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: After every engine rebuild all 71 provenance tests in the endogenous-fructose program silently stopped counting as current evidence, because their runs no longer matched the code binding. The report marked such rows `stale` (ADR-072) and `check` treated the affected numeric claims as stale, but `test list` printed only id, name and command. With 71 tests sharing one command, the only way to learn that nothing was verified was to run `report` or inspect tests one at a time, and the natural workflow (rebuild, then re-verify) gave no signal that re-verification was suddenly required across the board.
- **Decision**: `test list` now prints a `fresh`/`stale`/`never` state per test plus a `verified N of M` header line. State comes from the same `killtest::current_verified_groups` the integrity rules use, so a stored run only counts when it matches the current code, command and input binding; a test with runs that no longer match is `stale`, and one with no runs is `never`. `--json` still returns the raw test records. A failing-first test asserts the header, all three states and the JSON shape, and deliberately expects `verified 1 of 3` when two of the three tests have only outdated runs.
- **Consequences**: The cost of an engine edit is immediately visible: a rebuild flipped the live program from `verified 71 of 71` to `verified 0 of 71`, and re-verification restored it. No rule was relaxed; the state is display-only and derived from the existing binding comparison.

### ADR-078: rank and cap inline contradiction pairs

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: Adding the hereditary-fructose-intolerance counter-evidence to `q_000004` pushed that question to 33 contradiction pairs on a single line. The topic filter from ADR-067 removed unrelated pairs but not the cross-product inside one large question, so the report printed a wall of ids in arbitrary order where the topically closest conflict was indistinguishable from the weakest. That defeats the purpose of showing contradictions at all.
- **Decision**: `contradictions` now scores each pair by the number of shared content words and sorts descending, with ids as a deterministic tiebreak. The report prints at most `MAX_CONTRADICTION_PAIRS` (8) and appends `(N more pair(s) with weaker overlap; see `analysis contradictions`)` when the list is longer. The removed `shares_topic` helper was folded into the scoring loop so there is one definition of relatedness. Two failing-first tests cover ordering (the closer assertion must appear before a weaker one, with creation order deliberately reversed so id order cannot satisfy it) and the cap plus its disclosure.
- **Consequences**: The report leads with the sharpest contradictions and states how many weaker ones remain, so a large question stays readable without discarding evidence. Ordering is derived, not stored, so no verdict or binding changed. Live effect: `q_000004` went from 33 inline pairs to 8 plus `25 more pair(s)`.

### ADR-079: EVID-012 flags promoted claims whose test no longer reproduces

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: `EVID-001` requires a PROVEN or NUMERIC claim to have a bound kill test and an evidence-backed verdict, but never that the test currently verifies. The stale-run machinery (`EVID-005`/`EVID-006`/`EVID-011`) only covered `NUMERIC` claims. Consequently, after any engine rebuild every provenance test stops matching the code binding while `check` still prints "no findings", even though 68 PROVEN claims rested on runs that no longer reproduce. `test list` (ADR-077) and the report (ADR-072) showed the stale state, but the documented verification gate did not, so a reader running only `check` got a false clean bill.
- **Decision**: Added `EVID-012` (warning): a live PROVEN or NUMERIC claim with at least one bound kill test and no test currently verified is flagged. The message distinguishes a test whose runs exist but no longer match the current code/command/input binding from a test that never produced a verified run, because the fixes differ. A passing test alongside a stale one is enough to clear the claim. A failing-first test covers all three states — verified, stale-only and never-run — and asserts the two messages are distinct.
- **Consequences**: `check` now reports the true verification state of every promoted claim. Measured on the live program after a rebuild: `verified 0 of 75` tests produced 68 `EVID-012` warnings where the previous report was empty; after `test verify` for all 75, the warnings returned to 0. The rule is a warning rather than an error so that a routine rebuild does not invalidate the program outright.

### ADR-080: repair the CSV observation import and the template flag

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: `observation import-csv` had never imported a row. `import_csv` opened a transaction and passed it to `observations::add`, which opened its own transaction on the same connection, so every row failed with "cannot start a transaction within a transaction". The command still reported success: exit 0 with `imported: 0` and a skip reason per line, so a bulk import of hundreds of measurements could silently store nothing. `--template` was also unusable: it required `<CLAIM>` and `<PATH>` even though it returns the header immediately and reads neither. The subsystem has zero rows in the live program, which is why no real workload had exposed either defect.
- **Decision**: `add` now inserts directly when the caller already holds a transaction (`conn.is_autocommit()` is false) and opens its own only when it is the entry point, so the bulk importer's atomicity and rollback still work. `claim` and `path` became `Option` with `required_unless_present = "template"`, and the non-template path raises an engine error naming both arguments. Two regression tests: one imports a BOM-prefixed CSV through a dry run and a real run, asserting 2 valid rows, 1 reported skip at line 4, no persistence from the dry run, and the stored values; the other parses `--template` with no positionals and asserts import without them is still refused as `MissingRequiredArgument`.
- **Consequences**: Bulk import works and stays atomic, `--dry-run` is a real validation pass, and the template can be printed without inventing identifiers. Exit codes were checked separately and remain 1 for a missing record and 2 for a usage error.

### ADR-081: refuse duplicate DOIs at registration and stop reporting retracted duplicates

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: Adding the Johnson 2026 Nature Metabolism review succeeded even though the same DOI was already registered as `s_000004`. Only `DUP-002` reported it afterwards, by which time four claims and their tests were attached to the copy, forcing a `claim revise` cascade. Worse, following `DUP-002`'s own advice was impossible: `source retract` retracts *every* source sharing the normalized DOI (correct when a paper is retracted), so retracting the duplicate also retracted the surviving source and every claim on it, and `duplicate_sources` still listed the retracted row, so the warning could never clear. Repairing the data required re-recording five verdicts, rebinding four tests with `test amend --claim`, and restoring `s_000004` with `source status`.
- **Decision**: `add_source` now refuses a second registration whose normalized DOI already exists in the same program, naming the owner and offering to reuse it; the check is case-insensitive and per program. `duplicate_sources` now ignores rows whose status is `retracted`, so a retired duplicate is history rather than a live duplicate and `DUP-002` clears once the duplicate is retracted. Two failing-first tests: duplicate-DOI refusal (including that a refused add inserts no row, and that another program may cite the same DOI) and retracted-duplicate suppression (both the duplicate report and the integrity finding).
- **Consequences**: The duplicate cycle cannot start, and if it does, the documented fix now actually resolves the warning. `source retract` keeps its DOI-wide cascade, which remains correct for a genuinely retracted work. Live program repaired and re-verified: 34 sources, 82 live claims, 80 of 80 tests verified, zero findings.

### ADR-082: the report leads with the answers to closed questions

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: Closing a question is the program's conclusion, but the generated report buried it. A closed question and its answering claim appeared only as one row among dozens in the question tables, with the answer's text truncated by the table's column cap. After four of seven questions in the endogenous-fructose program were answered, the deliverable's most important content -- including its central negative finding that no human study measures medication-driven fructose reduction -- was invisible to a reader skimming the document.
- **Decision**: `report` now emits an `## Answers` section immediately after the inventory and before source screening. Each closed question appears as a subheading with the live (`PROVEN`/`NUMERIC`, not superseded) claim linked to it by an `answers` edge, shown with its id, confidence and full assertion. Programs with nothing closed get no section. Two failing-first tests: one asserts the section names the closed question, reproduces the answer's text, and excludes both an open question and a merely supporting claim; the other asserts the section is absent when no question is closed.
- **Consequences**: The report now states what the program concluded before it shows how. The section is generated from the graph and the `answers` edge, so an answer cannot drift from the verdict that backs it, and a closed question without an answer still raises `GAP-003` rather than silently producing an empty entry.

### ADR-083: verification commands fail the process, not just the report

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: `report --check` and `export --check` existed to prove that a deliverable had not drifted, and they detected drift correctly in their text (`clean: false`, `intact: false`), but both exited 0. Only `check` mapped its findings to an exit code. A CI step or a pre-commit hook running `export --check` therefore passed on a tampered bundle, so the guarantee the flags advertise did not exist for any automated consumer. Confirmed on the real binary: after replacing `"PROVEN"` with `"RETRACTED"` throughout the export, `export --check` printed `intact: false` and exited 0; `report --check` on an edited report printed `drift:` and exited 0.
- **Decision**: Added `cli::exit_code(&Cli, &Output)` as the single place that maps a completed command to a process status: `1` for `check` with error-level findings, for `report --check` with `clean: false`, and for `export --check` with `ok: false`; `0` otherwise. `main` now applies it instead of special-casing `check`. Two tests: one drives report and export through `cli::run` on a temp database, asserts the clean results exit 0, then tampers with each artifact and asserts the result is reported as drifted and exits non-zero; the other asserts a clean graph still exits 0.
- **Consequences**: The three verification commands are now usable as gates. Measured on the real binary after the change: tampered export exit 1, restored exit 0, tampered report exit 1, regenerated exit 0, clean `check` exit 0. No verification rule was relaxed; only the process status now reflects what the command already reported.

### ADR-084: every verification command fails the process on a negative result

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: ADR-083 mapped drift to an exit code for `check`, `report --check` and `export --check`, but two more commands carry a verification contract and were missed. `test verify` is the primary gate on whether a kill test actually reproduces: on a failing test it printed `verified=false` and exited 0. `events --verify` checks the hash chain: on a tampered event it printed `ok: false` with `ev_000001: event_hash mismatch` and exited 0. Both were confirmed on the real binary, so a CI step gating on either would pass while the check it ran had failed -- the most consequential instance being `test verify`, since the entire evidence model depends on it.
- **Decision**: `cli::exit_code` now also maps `Events --verify` to `1` when `ok` is false and `Test verify` to `1` unless `verification_complete` is true (the same field the text output already uses for `verified=`). Two tests: one tampers with an event row and asserts a sound chain exits 0 while the tampered chain exits non-zero; the other runs a passing and a failing kill test through `cli::run`, asserting the passing one completes and exits 0 while the failing one exits non-zero.
- **Consequences**: All five verification surfaces now fail the process on a negative result, so each is usable as an automated gate. Measured on the real binary: failing `test verify` exit 1, tampered chain exit 1, sound chain exit 0, real `test verify` exit 0. A failing kill test now reports exit 1 as well as `verified=false`; that is intentional, because a caller that only checks the status must not read a falsified test as success.

### ADR-085: read and verify commands refuse a missing database

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: `db::open` creates the file and its parent directory, and `cli::run` initialised the schema for every command except `init` and `run`. So a mistyped `--db` path silently produced a brand-new empty database. `check` on `...\kilo\typo.db` printed a clean integrity report and exited 0, `events --verify` exited 0, and `claim list` printed "no claims" -- each reporting success for a graph that had never existed. For a tool whose value is that its green light means something, a passing verification of an absent database is the worst possible failure mode.
- **Decision**: Added `cli::may_create_database`, which allows implicit creation only for authoring commands (`init`, `demo`, `run`, and the `add`/`revise`/`import-csv` actions that create the first records) and refuses it for every read, projection and verification command (`check`, `inventory`, `outline`, `brief`, `export`, `diff`, `search`, `report`, `scorecard`, `events`, `analysis`, `cascade preview`, `db`, and each group's `list`/`show`/`prism`/`runs`/`attempts` actions). `run` now returns a `no database at PATH` error naming the path and the fix before opening anything. One test drives `check`, `events --verify`, `claim list`, `outline` and `scorecard` at a nonexistent path, asserts each is refused and that no file is created, then asserts an authoring command still creates the database and `check` succeeds on it.
- **Consequences**: A typo now fails loudly and leaves the filesystem untouched, while the one-step authoring flow is preserved. Measured on the real binary: `check` and `claim list` on a nonexistent path exit 1 with no file created, `research add` still creates, and all five verification surfaces on the real database still exit 0.

### ADR-086: live-claim obligations exclude superseded rows

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: Closing the last three questions required revising one derived answer whose assertion implied a drug name the abstract never states (the name came from MeSH indexing). Following the documented workflow -- `claim revise`, then `test amend --claim` to rebind the kill test to the new head -- left `check` reporting an `EVID-001` error on the superseded claim, demanding it keep a kill test and a verdict matching its old PROVEN status. `EVID-001`, `EVID-002` and `EVID-007` were the only promotion rules that did not exclude superseded rows, while `EVID-012`, `EVID-010` and `DUP-001` already did. Since `claim revise` explicitly moves obligations to the head, the error made the documented workflow impossible to complete cleanly: the operator could only fix it by breaking the correct state.
- **Decision**: Added a shared `live` predicate (`superseded_by IS NULL OR superseded_by = ''`) to `EVID-001`, `EVID-002` and `EVID-007`, matching the other rules. A failing-first test revises a PROVEN claim, rebinds its test to the head, records the head's verdict, and asserts no error is reported against either the history row or the head. Record-provenance rules (`PROV-001`, `PROV-002`) still apply to every row, because a malformed historical record is still a record defect.
- **Consequences**: The documented revise-then-rebind loop now reaches a clean state, so correcting an overstated claim no longer requires leaving the graph inconsistent. The head still carries every promotion obligation, so nothing is weakened: the same test fails if the head lacks a test or verdict.

### ADR-087: an unestimable effect size is null, not zero

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: `stats::cohens_d` returned `0.0` whenever it could not be computed, and `sample_sd` returned `0.0` for a single value. On a scratch database with one observation per group and a real 2.0-unit difference, `analysis stats` reported `difference: 2.0` alongside `cohens_d: 0.0` and `sd: 0.0`. Read at face value that says "no effect size" and "perfect precision", neither of which the data support: the effect plainly exists, but its standardized size is unmeasurable without pooled variance. For an engine whose premise is that every number means something, a sentinel zero in a statistical field is the same class of defect as a passing gate over an absent database.
- **Decision**: `cohens_d` and `sample_sd` now return `Option<f64>` -- `None` when each group has fewer than two values or the pooled deviation is zero -- and the comparison emits the JSON `null` plus the warning "effect size is not estimable: each group needs at least two values and non-zero spread". The existing zero-variance warning now tests `Some(0.0)` so it still distinguishes "measured zero spread" from "not measurable". The `claim.stats` audit line prints `d=n/a` instead of `d=0.000`, and the experiment path passes the null through unchanged. A failing-first test covers the degenerate case (difference preserved, `cohens_d` and `sd` null, warning present) and then the estimable case (`d` = 4.0), so the fix cannot silently suppress real effect sizes.
- **Consequences**: A reader or downstream tool can no longer mistake an unmeasurable effect for a null one, and the result says why the field is empty. Estimable effect sizes are unchanged. Measured on the binary: the seeded n=1 comparison now reports `sd: null`, `cohens_d: null`, `difference: 2.0` with the warning, while a three-per-group comparison still reports `sd: 0.5` and `d: 4.0`.

### ADR-088: a retracted answer does not close a question

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: Closing all seven questions invited a structural review, which exposed two things. First, the program never asked its own premise as a question -- that endogenous fructose production exists in humans and how large it is -- so the foundations sat scattered across intervention questions. Second, and worse, `GAP-003` only asked whether an `answers` edge existed, not whether the answering claim was still live. Retracting an answer left the question `closed`, `check` reporting "no findings", and the report silently omitting the `## Answers` entry, so a program could present a conclusion with no support and no warning.
- **Decision**: `GAP-003` now requires a live answering claim (`status NOT IN ('RETRACTED','INVALIDATED')` and not superseded), matching the filter the `## Answers` section applies, so the warning agrees with what the reader sees. A failing-first test closes a question on a live answer, verifies no gap, retracts the answer, and asserts the gap fires and no answers section is rendered. Separately, added `q_000008` ("Is endogenous fructose production demonstrated in humans, and is its magnitude quantified?") with the foundational claims linked and a derived PROVEN answer (`c_000103`): human glucose-to-fructose conversion is demonstrated in HFI patients and controls, but no study reports a human production rate, so every intervention effect in the program is measured downstream of an unquantified source.
- **Consequences**: A conclusion can no longer outlive its evidence silently, and the report's answers section and the integrity gate now share one definition of "answered". The program gains the premise question it was missing: 8 questions, all answered, with the unquantified-source limitation stated in the deliverable rather than implied.

### ADR-089: refuse self-contradicting merges and retire GAP-002 on retracted claims

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: Probing `claim merge` with the correct syntax (`merge <KEEP> <DUPLICATES>...`) exposed two defects. First, `repoint_edges` copied a duplicate's edges without checking stance, so merging a claim linked as `contradicts` into one linked as `supports` left the survivor with both edges to the same question; `analysis contradictions` then reported `c_000001 vs c_000001`, a claim contradicting itself, and the report would have printed it. Second, `GAP-002` excluded superseded rows but not retracted ones, so a merged-away claim (retracted by the merge) permanently warned "claim is not linked to any question" with no possible fix -- the same unresolvable-warning class as DUP-002 (ADR-081) and EVID-001 (ADR-086).
- **Decision**: `merge_claims` now pre-checks every duplicate for a stance that conflicts with the survivor on any shared question and refuses with an error naming that question ("opposite stances on one question are different assertions, and a claim cannot contradict itself"), leaving the graph untouched. `GAP-002` now also excludes `RETRACTED` and `INVALIDATED` claims. Two failing-first tests: one attempts the conflicting merge, asserts refusal, asserts the edges are unchanged, and asserts no contradiction pair has equal support and contradict ids; the other retracts a standalone claim and asserts no GAP-002.
- **Consequences**: A merge can no longer manufacture a self-contradiction, and documenting a merge no longer leaves a permanent warning. Verified live: the conflicting merge exits 1 with the question named, and after re-linking the duplicate to the same stance the merge succeeds with `check` clean. Same-stance de-duplication is unchanged.

### ADR-090: the q_000001 answer carries the paired-biopsy trial

- **Date**: 2026-11-27
- **Status**: Accepted (research content decision, no engine change)
- **Context**: The answer to q_000001 was recorded before Takeshita 2026 (s_000036), a 48-week randomized trial with paired human liver biopsies, entered the program. That trial is the most direct human hepatic metabolic study in the corpus and it measured no fructose or sorbitol, while reporting a shift toward gluconeogenesis. Leaving the answer as written would have omitted the strongest available test of the question it answers.
- **Decision**: Revised the answer claim (c_000084 to c_000110) to state that the strongest human hepatic evidence reported gluconeogenic and hypovolemic shifts without measuring fructose or sorbitol, and that increased hepatic glucose production would supply more substrate to the polyol pathway rather than less. Also fixed a missing space in the basis text (c_000110 to c_000111). Each revision moved the `answers` edge to the new head and left the bound test behind, so `REV-002` fired, the test was rebound with `test amend --claim`, re-verified, and the verdict re-recorded on each head.
- **Consequences**: The program's central negative answer now cites the most direct human evidence for and against it, and it records that the newest hepatic data points away from fructose lowering under SGLT2 inhibition. The revise-rebind loop reached a clean state twice, confirming ADR-086's fix works in practice. A typo correction created a revision rather than an in-place edit; that is the engine's design, and the alternative would be mutating history.

### ADR-091: register the hepatic SGLT2 hypothesis and amend h_000002

- **Date**: 2026-11-27
- **Status**: Accepted (research register decision, no engine change)
- **Context**: The paired-biopsy trial (s_000036) was recorded as contradicting q_000001, but the hypothesis register did not reflect it. h_000002 ("SGLT2 inhibition lowers renal endogenous fructose production by reducing proximal-tubule glucose flux") rests on a substrate-reduction premise, and the new trial reports that SGLT2 inhibition increases hepatic glucose production, which contradicts that premise in the liver. There was also no preregistered hypothesis stating the specifically hepatic claim, so a future investigator had no criterion to test.
- **Decision**: Amended h_000002's outcome note to record that the substrate-reduction premise is contradicted in the liver while the hypothesis itself (renal) stays INCONCLUSIVE. Registered h_000015, "SGLT2 inhibition lowers hepatic endogenous fructose production in humans", with an explicit refutation criterion (refuted if paired biopsies show no reduction, or increased gluconeogenic substrate without a fall in fructose/sorbitol; supported only by a measured fall against a comparator arm), and recorded INCONCLUSIVE with the s_000036 note that it measured no fructose and its gluconeogenic shift argues against the claim.
- **Consequences**: The register now states which premise the newest evidence undercuts and exactly what measurement would settle the hepatic question, so the next study has a falsifiable target. No verdict, source or test was changed; `check` stays at zero findings.

### ADR-092: the dementia link is dietary, not endogenous

- **Date**: 2026-11-27
- **Status**: Accepted (research content decision, no engine change)
- **Context**: c_000083 (Johnson 2026) records that "emerging evidence further links fructose to cancer and dementia" and is linked to q_000001 as background. That wording does not distinguish dietary intake from endogenous production, which is exactly the distinction this program exists to make. A 2026 critical review whose title covers "dietary and endogenous fructose metabolism in Alzheimer's disease" (s_000037) provided the test: its abstract frames every finding as excessive intake and sugar-sweetened beverages, calls the data "still limited", and never mentions the endogenous pathway.
- **Decision**: Registered s_000037 and added three claims. c_000112 records the review's own conclusion (limited data, possible association, further research needed). c_000113 records that the reported association is driven by dietary sugar, especially sugar-sweetened beverages. c_000114 is the derived qualification: the dementia evidence base concerns dietary intake, not endogenous production, so the cancer-and-dementia clause in Johnson 2026 is weaker for the pathway this program studies. All three are PROVEN with fixture-verified quotes and bound provenance tests.
- **Consequences**: The program no longer implies that the dementia link applies to endogenous fructose. This is a scope correction rather than a refutation: dietary fructose may still matter for dementia, but nothing in the reviewed evidence shows endogenous production does. The distinction is now recorded in the graph instead of being left to a reader's assumption.

### ADR-093: resolved hypotheses state their refutation in full, with evidence

- **Date**: 2026-11-27
- **Status**: Accepted
- **Context**: The report's hypothesis section truncated every outcome note at 400 characters and never named the evidence behind an outcome. For a falsification-first program this cut the most important content: h_000014 (REFUTED) showed "reducing fructose..." and stopped, hiding the qualifier that the refutation concerns sufficiency only, and did not say which study refuted it. The evidence was stored -- `hypothesis outcome --evidence s_000033` writes a `verdict` row with `subject_kind='hypothesis'` -- but nothing in the report read it.
- **Decision**: The report now prints the outcome note in full for resolved hypotheses (REFUTED or SUPPORTED) and keeps the 400-character cap for open ones, so a large register stays readable while the decisive rationale is never cut. It also emits `- outcome evidence: ...` from the latest hypothesis verdict whenever the evidence field is non-empty, for resolved and unresolved hypotheses alike. Added a failing-first test that records a refutation with a note longer than the cap and an INCONCLUSIVE outcome with evidence, and asserts both the full note and both evidence lines appear.
- **Consequences**: A reader can now see the exact refutation argument and the study behind it without leaving the document, which is the whole point of pre-registering a criterion. Built and verified against the live program: h_000014's note is untruncated and carries `outcome evidence: s_000033`.

### ADR-094: the bibliography discloses a flagged or retracted source

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: `PROV-004` already warns when a live claim cites a source under an expression of concern, and `PROV-003` errors when it cites a retracted one, so the graph knew. The report did not: the `## Sources` bibliography printed only the screening status, so a paper flagged or withdrawn by its journal appeared as `included` next to the claims that rest on it. On a program whose deliverable is a citable report, hiding that a cited work is under an expression of concern is the kind of omission a reader cannot detect. (While probing this I first concluded PROV-004 was broken, but the test claim was `derived` with no source; with an empirical claim bound to the flagged source the rule fired correctly, so only the report needed fixing.)
- **Decision**: The bibliography now appends `; status: <status>` whenever a source's status is not `active`, so `expression_of_concern` and `retracted` are visible beside the citation, and the screening cell cap rose from 60 to 80 characters to fit it. Added a failing-first test with three sources (flagged, retracted, clean) asserting the two flags appear and the clean row stays unlabelled.
- **Consequences**: A reader sees the concern or retraction in the same row as the DOI, and the report agrees with `check`. Verified live: the duplicate source retracted under ADR-081 now renders `included; status: retracted` instead of looking like an ordinary citation.

### ADR-095: GAP-004 flags an answer that predates its counter-evidence

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: `GAP-003` (ADR-088) ensures a closed question has a *live* answering claim, but nothing checked whether that answer was still the right one. A question could be closed, and months of contradicting evidence recorded afterwards, while the report kept presenting the original conclusion and `check` stayed silent. The falsification-first premise makes that the worst staleness: the answer is exactly the statement that later evidence is supposed to be able to overturn. The live program happened to be consistent (the only contradiction to q_000001, c_000108, predates the answer c_000111), so no existing finding was hidden, but nothing would have caught the reverse order.
- **Decision**: Added `GAP-004` (warning): a closed question whose live `answers` claim has at least one live `contradicts` claim on the same question with a later verdict timestamp is flagged, naming the answer claim, with the fix "review the answer against the newer contradiction, then revise it or reopen the question". Retracted, invalidated and superseded contradictions are ignored, and so are non-live answering claims (that case is already `GAP-003`). A failing-first test closes a question, adds a later contradiction, asserts the flag fires, then retracts that contradiction and asserts the flag still reflects the remaining live one; timestamps are set explicitly so clock resolution cannot make the test flaky.
- **Consequences**: A conclusion can no longer silently outlive the evidence against it. The rule is derived from the verdict ledger's own timestamps, so it needs no new state. Measured on the live program: zero findings, confirming every answer currently postdates its counter-evidence.

### ADR-096: normalize the working copy to the declared LF convention

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: The guidelines gate began failing with "README.md has no ```text directory tree after "What's Inside" (R5)" even though the tree was present and the same command passed when run by hand. Root cause: the README had been rewritten with CRLF line endings. `.gitattributes` declares `* text=auto eol=lf`, and the Python checker opens files in text mode so universal newlines hide the difference, but the native Rust checker (`aikit-gates/src/knowledge_ast.rs:1581`) searches for the literal bytes ```text\n, which never match ```text\r\n. So the two implementations of the same gate disagreed, and only the native one runs under `aikit check`. `core.autocrlf=true` plus CRLF-writing tooling had left 47 tracked files with CRLF in the working copy, several of them mixed.
- **Decision**: Normalized `README.md`, `.aikit/decisions.md`, `.aikit/codebase_map.md` and `.aikit/guidelines.md` to LF, the convention `.gitattributes` already declares; `guidelines.md` has no content diff, so only line endings changed. Verified `git ls-files --eol` now reports `w/lf` for all four, and `aikit check research-engine` returns 4/4. This ADR appends with LF deliberately, since `Add-Content` would reintroduce CRLF into a normalized file.
- **Consequences**: The native and Python gates agree again on this project. The underlying inconsistency is a toolkit defect, not a project one: an LF-only byte search in a parser that elsewhere tolerates CRLF. Fixing it belongs in `rust/crates/aikit-gates`, which another session is editing, so it is recorded here rather than changed. Any future CRLF rewrite of a tracked file that a native gate parses byte-wise can reproduce this failure.

### ADR-097: the modern combination trial measures no fructose either

- **Date**: 2026-11-28
- **Status**: Accepted (research content decision, no engine change)
- **Context**: The program reviewed aldose reductase, ketohexokinase and SGLT2 inhibitors, supplements, lifestyle, gut-microbial sorbitol and biomarkers, but mentioned no incretin drug. GLP-1 receptor agonists are now the dominant metabolic therapy, so a review of interventions against endogenous fructose that omits them has a visible hole. A search for GLP-1 agonists with polyol-pathway terms returned no direct evidence, but it surfaced a stronger find: a 52-week randomized open-label trial of luseogliflozin added to semaglutide in 60 adults with biopsy-confirmed MASH and type 2 diabetes, with blinded paired liver biopsies.
- **Decision**: Registered s_000038 (Miyake 2026, Diabetes Obes Metab) and added four empirical PROVEN claims: the trial design (60 patients, semaglutide plus luseogliflozin versus semaglutide alone, blinded paired biopsies at baseline and week 52); numerically better histology with MASH resolution in 34.9% versus 19.4%; the prespecified full-analysis-set endpoints did not significantly improve over monotherapy; and the combination improved body weight, glycemic control, aminotransferases and FibroScan stiffness with no new safety concerns. Added derived PROVEN c_000119: even this biopsy-based trial of an SGLT2 inhibitor plus a GLP-1 receptor agonist measured no fructose or sorbitol and moved glycated haemoglobin alongside the liver endpoints, so the benefit cannot be attributed to fructose lowering or separated from glycemic control. Empirical claims link to q_000001, the derived one to q_000004 where the independence answer sits, all as `supports` so the recorded answers stand.
- **Consequences**: The program now covers the current standard of care and states that a 2026 trial of the current standard of care still provides no human fructose measurement, which strengthens rather than weakens its central negative finding. Note the MeSH index lists "Sorbitol" for this record, but that is luseogliflozin's chemical name (a thioglucitol); the abstract contains neither fructose nor sorbitol, and the claim says so explicitly.

### ADR-098: the codebase-map generator rewrites CRLF on Windows

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: After ADR-096 normalized the working copy to LF, regenerating `.aikit/codebase_map.md` with `update_knowledge_base.py` immediately restored 71 CRLF line endings in that file. The generator writes with the platform default newline, so on Windows it always defeats the `* text=auto eol=lf` convention the repository declares. This is the recurring source of the EOL drift ADR-096 diagnosed, not a one-off bad edit.
- **Decision**: Normalized the regenerated map to LF and recorded the cause here rather than patching the toolkit: `scripts/update_knowledge_base.py` belongs to AIKit, where another session is active. The map's staleness check is content- and digest-based, so the line endings do not affect correctness, only the working-copy diff and any byte-sensitive parser that later reads it.
- **Consequences**: Known and documented. A future fix belongs in the generator (write with `newline="\n"`), after which this note can be superseded. Until then, regenerating the map on Windows will leave a dirty CRLF diff that git normalizes only on commit.

### ADR-099: dual aldose-reductase and sorbitol-dehydrogenase inhibition

- **Date**: 2026-11-28
- **Status**: Accepted (research content decision, no engine change)
- **Context**: The program covered aldose reductase inhibitors, ketohexokinase inhibitors and SGLT2 inhibitors, but never sorbitol dehydrogenase, the second enzyme of the polyol pathway. A search for sorbitol dehydrogenase inhibitors surfaced a 2026 medicinal-chemistry paper describing dual ALR2/SDH inhibitors, which is the first intervention in this program reported to lower a measured fructose value directly rather than inferring it.
- **Decision**: Registered s_000039 (Gamal 2026, Eur J Med Chem) and added three empirical PROVEN claims: blocking both pathway enzymes is proposed as a multi-target strategy against sorbitol accumulation and oxidative stress; the lead compound 6l significantly reduced sorbitol and fructose in diabetic rats at two dose levels while restoring myo-inositol; and acute toxicity testing showed no observable signs to 50 mg/kg. Added derived PROVEN c_000123: dual AR/SDH inhibition is the only intervention here reported to lower measured fructose, which shows pharmacological fructose reduction is feasible in vivo, but the evidence is rodent-only, has no human exposure, and measures tissue sorbitol/fructose content rather than production flux, so it establishes feasibility without answering the human question. The three empirical claims link to q_000001 and q_000005 (toxicity), the derived one to q_000001, all as supports, so the recorded answer stands: its scope is human evidence, and this paper has none.
- **Consequences**: The program now includes the pathway's second enzyme and records the strongest positive fructose-lowering result it holds, while keeping it correctly separated from human evidence. The answer to q_000001 remains accurate for its human scope and is not revised, so no conclusion moves.

### ADR-100: an overstatement audit catches assertions their quotes do not support

- **Date**: 2026-11-28
- **Status**: Accepted (research content decision, no engine change)
- **Context**: The provenance gate checks that a quote appears in its abstract, but not that the assertion stays inside what the quote says. A claim can therefore pass every gate while asserting more than its evidence. Auditing the program for causal wording present in a claim but absent from its own quote found exactly one such case: c_000018 asserted that chronic excess fructose "drives features of metabolic syndrome", while its quote covered only the triglyceride-synthesis and fat-accumulation sentence. That second finding was already recorded separately as c_000081 with its own quote, so the claim was duplicating and overstating.
- **Decision**: Revised c_000018 to c_000124, narrowing it to "Fructose has unique metabolic effects that promote triglyceride synthesis and fat accumulation, distinct from glucose", matching its quote; the metabolic-syndrome finding remains with c_000081. Rebound its test with `test amend --claim`, re-verified, and re-recorded the verdict. The audit is a three-line query over live empirical claims comparing a small set of causal words in the assertion against the quote; re-running it now reports zero of 80. It is a heuristic, not a gate: it only flags assertions whose causal language is entirely absent from the quote, so it under-detects paraphrase and is meant as a periodic self-check rather than a proof of fidelity.
- **Consequences**: The program's claims are now no stronger than their evidence by this measure, and the duplication it exposed is gone. Because the heuristic under-detects, a clean result is not proof; the honest statement is that no claim trips this specific check.

### ADR-101: PROV-005 automates the overstatement audit as a warning

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: ADR-100 found an assertion that claimed more than its quote and diagnosed it with a throwaway SQL query over live empirical claims. Leaving that as a manual step means the same drift returns unnoticed, because the provenance gate only proves the quote exists in the abstract, not that the assertion stays inside it. The failure mode is quiet: every gate passes while a claim says "proves" or "causes" about evidence that only measured an association.
- **Decision**: Added `PROV-005` (warning). For each live empirical claim with a quote it compares a bounded list of causal and inferential words (proves, proven, causes, caused, causing, drives, driving, establishes, demonstrates, confirms, therefore) against the quote and flags any word used in the assertion but never in the quote, naming the words. Matching is whole-token via a `has_word` helper so "causes" cannot match "because". A failing-first test pairs an honest claim that echoes its quote against one asserting "proves ... causes" over a quote that says neither, and asserts only the second is flagged and the warning names the wording.
- **Consequences**: The overstatement check now runs on every `check` instead of on request. It is deliberately a warning and deliberately narrow: it under-detects paraphrase and misses non-causal inflation, so a clean run means no claim trips this specific list, not that every assertion is faithful. The live program reports zero, matching the manual audit that followed ADR-100's fix.

### ADR-102: harness gates unavailable while the host workspace is refactored

- **Date**: 2026-11-28
- **Status**: Accepted (environment note, no engine change)
- **Context**: At the end of this session the AIKit harness gates could not run: `scripts/` was empty and `aikit.py` absent from the host workspace. `git status` there showed 624 changed paths with staged deletions of the `aegean_licensing` Python package, and the recent commits read "native ui & zero python delegates", so this is a concurrent session migrating the toolkit to native Rust, not a fault in the research-engine project. The project is its own git repository, so the churn does not touch its sources.
- **Decision**: Did not restore, revert or otherwise interfere with the host workspace. Verified the project through its own independent gates instead: `research-engine check`, `report --check`, `export --check`, `events --verify`, `db integrity`, the evidence gate with its failing negative control, and the full cargo suite. Every one passed, and 114 of 114 kill tests re-verified after the last rebuild.
- **Consequences**: The project is verified as far as its own tooling can prove, with the four harness gates (hygiene, guidelines, secrets, test wrapper) skipped for want of the host scripts. A later session should re-run `python aikit.py check research-engine` once the host workspace is whole; nothing in this project needs changing for that to pass.

### ADR-103: ARISE-HF gives the class its largest phase III null result

- **Date**: 2026-11-28
- **Status**: Accepted (research content decision, no engine change)
- **Context**: The program's aldose-reductase evidence rested on neuropathy trials of epalrestat and ranirestat, plus preclinical toxicity work on cemtirestat and a pooled meta-analysis showing electrophysiologic gains without clinical benefit. It had no large phase III trial of the class in a cardiac population, which is where a fructose-lowering drug would most plausibly show a functional benefit. A search for randomized aldose-reductase-inhibitor trials with fructose or sorbitol terms surfaced ARISE-HF, a phase III multicentre randomized double-blind trial of AT-001 in diabetic cardiomyopathy.
- **Decision**: Registered s_000040 (Batista 2026, Open Heart) and added three empirical PROVEN claims: 625 participants with diabetic cardiomyopathy were randomized to placebo or AT-001 and followed 15 months; the primary outcome was change in peak oxygen uptake with KCCQ and PASE as secondary outcomes; and AT-001's effect on peak VO2 was not statistically significant, with similar effects across racial and ethnic groups. Added derived PROVEN c_000128: the largest phase III ARI trial in diabetic cardiomyopathy was neutral on its functional primary endpoint, extending the class record from surrogate gains without clinical benefit in neuropathy to a null result on a hard functional endpoint in heart muscle; it measured no fructose or sorbitol, so it cannot separate fructose lowering from the outcome either way. Empirical claims link to q_000001, the derived one to q_000005, all as supports.
- **Consequences**: The class-failure finding in q_000005 is now anchored in a 625-patient phase III randomized trial rather than only smaller neuropathy studies, and the program records that even this trial did not measure the pathway. The central negative answer for q_000001 is unaffected because this trial, like the others, reports no fructose or sorbitol endpoint.

### ADR-104: the native harness replaces the retired Python one

- **Date**: 2026-11-28
- **Status**: Accepted (supersedes ADR-102)
- **Context**: ADR-102 recorded the AIKit harness gates as unavailable because `scripts/` was empty and `aikit.py` was gone. That was a misreading: the host commit "retire python & complete rust repo" makes it deliberate, not a transient refactor. The replacement is `rust/target/release/aikit.exe`, a native CLI exposing the same subcommands (check, update-kb, check-hygiene, check-secrets) that used to be Python scripts.
- **Decision**: Superseded ADR-102. Re-ran the project through the native harness: `aikit.exe check research-engine` reports 4/4 gates passing (hygiene, guidelines, secrets, test), after regenerating the stale codebase map with `aikit.exe update-kb`. Two useful findings: the map was genuinely stale after the PROV-005 code change, so the gate caught real drift rather than failing spuriously; and the native generator writes LF line endings, so the CRLF defect that ADR-096 and ADR-098 had to work around is fixed upstream and the manual normalization step is no longer needed.
- **Consequences**: The project is fully verified again, including the four harness gates that ADR-102 had to skip. Future sessions on this repo should call `rust/target/release/aikit.exe` rather than `python aikit.py`; the `python scripts/...` fix text the native gate prints is a stale string in the binary, not a live instruction.

### ADR-105: GAP-005 names the conclusion that rests on one study

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: The engine computed per-question source diversity for the report's consensus line ("insufficient coverage (6/8 tested, single source)") but `check` never warned about it, and no rule treated an unreplicated conclusion as a finding. Auditing source independence per question showed q_000001 on 17 sources, q_000005 on 11, q_000004 on 9, q_000007 on 7, q_000003 on 5, q_000008 on 4, q_000002 on 3, and q_000006 on exactly 1. The gut-sorbitol answer therefore rested entirely on one paper, which the deliverable disclosed only as a parenthetical in a consensus line.
- **Decision**: Added `GAP-005` (warning): a closed question whose live PROVEN/NUMERIC supporting and answering claims cite exactly one distinct source is flagged, naming that source, with the fix "find an independent replication, or reopen the question and record that the answer is unreplicated". Claims with no source are excluded so the rule measures external evidence, not derived synthesis. A failing-first test closes a question on a single-source answer, asserts the flag fires, then adds a claim from a second source and asserts it clears.
- **Consequences**: The program now states in its own audit that its gut-sorbitol conclusion is unreplicated: `q_000006` carries the one live GAP-005 finding against s_000017. That warning is meant to stay — a targeted search for independent intestinal sorbitol-to-hepatic-fructose work in 2024-2026 found no replication, so the honest state is "one study", not a cleared warning. The rule does not block delivery, since warnings leave the engine's exit code at 0.

### ADR-106: the provenance gate verifies numbers, and the fixture stops gluing headings

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: The provenance gate proved a quote existed in its abstract but said nothing about the numbers in the assertion, so a claim could state "43 patients" or "52 weeks" with no check that the source says so. Auditing all 15 promoted claims carrying quantities showed each number really was in its source's abstract but sometimes outside the quoted fragment, confirming that quotes are fragments while the abstract is the evidence base. Chasing the one apparent mismatch exposed a second defect: `plain_text` stripped HTML tags to nothing, so 17 of 40 abstracts read "BackgroundHereditary ..." with headings fused to the following word. That hid words from exact-quote checks and from word-number scans, and it meant a claim could not quote across a section boundary.
- **Decision**: `check_evidence.py` now extracts quantities from each empirical assertion and requires every one to appear in the source abstract, ignoring publication years and accepting spelled-out numbers ("Sixty" for 60). The negative control proves both rules can fail: it rejects a corrupted quote and an invented quantity, exiting 1 only when both are caught. `fetch_evidence.py` now replaces block tags (h1-h6, p, div, br, li, ul, ol, tr, td, th, table, section, article) with a space while removing inline tags cleanly, so "Background"/"Hereditary" separate but VO<sub>2</sub> stays "VO2" and <i>Ar</i> stays "Ar". The fixture was re-fetched; all 84 empirical quotes still match.
- **Consequences**: A fabricated number in any future empirical claim now fails the evidence gate, and abstracts no longer fuse section headings onto their text, so quotes can span them. The 13 remaining lower-to-upper joins are genuine acronyms. My first attempt at the tag fix inserted a space for every tag and broke four quotes (VO 2, ( Ar ), Ensure ®); the block/inline split is the corrected version, and the gate is what caught the regression.

### ADR-107: the report names the question each hypothesis tests

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: Every hypothesis carries a `question_id`, and the register uses it, but the report's hypothesis entries never printed it. A reader saw fifteen statements with status, confidence, criterion and outcome but no way to tell which of the eight questions each was testing, so a hypothesis could not be read against the conclusion it bears on. This matters most for the twelve INCONCLUSIVE entries, whose whole point is that the question they address is unsettled.
- **Decision**: Each hypothesis entry now prints `- question: q_...`, or `- question: none` when the register genuinely has no owning question, so the field is never silently absent. A failing-first test creates one linked and one unlinked hypothesis, locates each entry, and asserts the linked one names its question and the unlinked one says `none`.
- **Consequences**: A reader can connect each hypothesis to its question and to the answer already recorded there. All fifteen live hypotheses print a question id. Display-only change built on data the register already stored.

### ADR-108: bulk re-verification restores many stale bindings in one pass

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: `test verify` checks one test per invocation with two main runs and two negative-control runs. The provenance gate binds every claim in this program to the same three inputs (`check_evidence.py`, `evidence.json`, and the command string), so ADR-106's change to the gate and the fixture changed the input fingerprint for all 118 bindings at once. `check` reported `EVID-012` on 114 promoted claims, and repairing that state required 118 separate invocations whose failures would only appear one at a time.
- **Decision**: Added `test verify-all [--research REF] [--stale]`, implemented by `killtest::verify_all`: list the tests in scope, skip a test that already has a currently verified group when `--stale` is set, run the existing two-run verification for each remaining test, and return `considered`, `attempted`, `verified`, `failed` and the per-test results. The CLI exits `1` unless every attempted test completes. A failing subject is collected in `failed` and does not stop the batch; an infrastructure error still propagates. A regression test creates one passing and one failing test, asserts both are attempted and only the failing one is reported, then asserts a second `--stale` pass retries only the failing test. The verification standard itself is unchanged: every test still records its own two runs and its own control in its own group.
- **Consequences**: A shared-input change can now be repaired with one command that names each failure. Verified live: after the evidence fixture changed, `test verify-all --research r_000001 --stale` re-verified 118 of 118 tests and exited 0; after adding the review source, claims and tests described in ADR-109 it re-verified 123 of 123 and exited 0. `check` then reported only the intentional `GAP-005` warning on `q_000006`.

### ADR-109: an independent 2026 review corroborates the central human gap

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: The answer to `q_000001` rested on the absence of a direct human fructose-production measurement through 2026-11-27 and on the strongest hepatic trial (`s_000036`), which measured no fructose. A Europe PMC search restricted to 2024-2026 human fructose work surfaced a 2026 review (Qi, *Front Med*) that states plainly that the independent causal contributions of intestinal substrate supply and gut-derived signals "in human MASLD remain unestablished", that "their covariance and temporal order have not been examined within a unified human study", and that the field needs standardized fructose challenges with 31P-MRS and stable-isotope tracing. The same review reports that human fructose-challenge studies support KHK-dependent phosphomonoester and inorganic phosphate responses as pharmacodynamic readouts, while stating that this evidence does not validate those responses as predictors of MASH activity or fibrosis progression. No direct human production-rate or tracer study surfaced, so the negative answer stands.
- **Decision**: Registered `s_000041` and added four empirical claims: `c_000129` (the human causal contributions remain unestablished), `c_000130` (no unified human study has examined covariance and temporal order), `c_000131` (the KHK readout is supported) and `c_000132` (the readout is not validated as a predictor). Added derived `c_000133`: as of late 2026 the central negative reflects the state of the field, not only a gap in this search. Linked the first two and the derived synthesis to `q_000001` and the last two to `q_000007`, all as `supports`. Revised the answer `c_000111` to `c_000134`, advancing the search date to 2026-11-28 and naming the independent review, rebound `t_000080`, and added provenance tests `t_000119` to `t_000123`. Re-verified every test, recorded `PROVEN` verdicts, and regenerated the report and export; the report now leads with the review-corroborated answer.
- **Consequences**: The central conclusion now cites an independent 2026 synthesis instead of resting only on this program's search, and `q_000007` records both the strongest KHK readout and its unresolved validation. The evidence gate passes on 134 claims (87 empirical, 34 derived) and 41 sources. No conclusion moved, and `GAP-005` on `q_000006` still stands because the review is not an independent replication of the zebrafish sorbitol route.

### ADR-110: the report-cap test stops at the next section boundary

- **Date**: 2026-11-28
- **Status**: Accepted
- **Context**: The newly added row-cap test sliced a question section at the next `\n### ` heading. In a fixture with one question the next heading is `## Hypotheses`, so the slice swallowed the whole audit log, and the audit log lists every claim id. The test then found all 20 supporting claims and failed with `hidden=0`, even though the table itself had correctly capped at 10 of 20 and disclosed the omission. The failure was in the test's measurement, not in the report.
- **Decision**: End the slice at the earlier of the next `### ` or `## ` heading, so the test measures exactly the question section. No assertion was changed or weakened: the test still requires at most 15 rows, the recorded answer, the counter-evidence, the word `omitted`, at least one hidden support, and the exact count of hidden supports.
- **Consequences**: The test now observes the cap it was written to prove. The full suite passes 89 of 89 tests (one more than before, from ADR-108's regression test) and the report still caps supporting rows at ten while keeping the answer and counter-evidence.

### ADR-111: staleness names the binding component that changed

- **Date**: 2026-11-29
- **Status**: Accepted
- **Context**: The code binding is program-wide (every `rust/src` file plus `Cargo.toml` and `Cargo.lock`), so each engine edit makes every verified test stale. That happened three times this session and produced 117 identical `EVID-012` warnings whose text offered three possibilities at once, "code, command or input binding", while `test show` printed only `stale`. Telling a routine rebuild apart from changed evidence therefore required reading `test_run` hashes by hand, and the fix advice named only `test verify`.
- **Decision**: Added `killtest::binding_drift`, which compares a test's latest main run with its current binding and returns the changed components with `None` for a test that never ran and an empty list when the latest run still matches. `EVID-012` now names the component (`no longer matches the current engine code ...`) and its fix points at `test verify` or `test verify-all --stale`; `test show` appends the changed component to a stale latest run. A regression test pairs three tests, current, code-only drift and inputs-only drift, and asserts each message names its own component and not the other, that `binding_drift` is empty for a current run and `None` for a never-run test. The phrase "no longer matches" is retained, so the earlier stale-run test still holds.
- **Consequences**: A rebuild is now distinguishable from changed evidence in a single line. Verified live: after the final rebuild all 130 bindings were stale with engine code as the only changed component, `test verify-all --stale` re-verified 130 of 130, and `test show` reports the resulting current run without drift.

### ADR-112: a human 31P-MRS fructose challenge is the program's first in-vivo human readout

- **Date**: 2026-11-29
- **Status**: Accepted (research content decision, no engine change)
- **Context**: The answer to `q_000007` rested on glucoselysine as the leading candidate because nothing in the program measured a human hepatic response to fructose in vivo, and `q_000008` said no human production rate exists. A targeted 2026 search for phosphorus-MRS fructose work surfaced Bril et al., *J Clin Endocrinol Metab* 2026;111(9):2620-2629: thirty-seven overweight or obese patients without diabetes received a 75-gram oral fructose challenge with 31P-MRS before and for 60 minutes after. In patients without MASLD, phosphomonoesters rose from 15.5 to 19.3 within 15 minutes (P = .033), ATP fell from 21.8 to 19.9 (P = .018) and stayed below baseline at 60 minutes (19.1, P = .006); all responses were blunted in MASLD. The study measures the response to an ingested dose, not endogenous production, and reports no production rate.
- **Decision**: Registered `s_000042` and added empirical claims `c_000135` to `c_000139` (challenge design; PME rise; ATP fall; blunting in MASLD; the authors' MASLD pattern) plus derived `c_000140` (a second human candidate readout, not validated against production) and `c_000141` (even this study reports no production rate). Linked `c_000135` through `c_000140` to `q_000007` and `c_000141` to `q_000008`, all as `supports`. Revised the `q_000007` answer `c_000094` to `c_000142`, naming both candidate readouts and dating the search 2026-11-29; rebound `t_000086`; added provenance tests `t_000124` to `t_000130`; re-verified every test; recorded `PROVEN` verdicts; regenerated the report and export.
- **Consequences**: `q_000007` now names two human candidate readouts while still stating that neither is validated against a direct measure of endogenous production, and `q_000008`'s "never quantified" answer is corroborated by a 2026 human challenge study rather than resting only on earlier searches. The evidence gate passes and `check` reports only the intentional `GAP-005` warning on `q_000006`.

### ADR-113: SORD reverse flux is a tumour redox lever, sharpening the safety trade-off

- **Date**: 2026-11-29
- **Status**: Accepted (research content decision)
- **Context**: q_000005 treats impaired sorbitol clearance as a one-directional liability, resting on human SORD deficiency causing axonal neuropathy (c_000072, c_000075). A 2026 search surfaced Feng et al., *Nat Metab* 2025;7(10):2018-2032: in colorectal cancer, a glucose-plus-fructose mix reflecting sugar-sweetened beverage composition enhances motility and metastatic potential versus glucose alone by activating the reverse reaction of sorbitol dehydrogenase, raising the NAD+/NADH ratio, relieving NAD+ limitation, accelerating glycolysis and activating the mevalonate pathway; CRC cells grow poorly in fructose alone. A second 2026 paper, Lopez et al., *Sci Adv* 2026;12(35):eaec0481, reports that inhibiting intestinal fructose catabolism in mice mitigates fructose-induced obesity and insulin resistance through shortened ileal lacteals and a microbiome-dependent loss of lacteal-supporting macrophages, despite the authors' own framing that hepatic fructose breakdown is pathological while intestinal clearance protects the liver.
- **Decision**: Registered `s_000043` and `s_000044`; added empirical `c_000143` to `c_000147` (SORD cancer) and `c_000148` to `c_000151` (intestinal catabolism); added derived `c_000154` (the SORD trade-off is disease-context dependent) and `c_000153` (intestinal catabolism is a lever independent of production lowering). Linked the SORD claims and `c_000154` (`qualifies`) to q_000005, the intestinal claims and `c_000153` to q_000004, and `c_000148` also to q_000001. Revised the q_000005 answer `c_000093` to `c_000157` and the q_000004 answer `c_000095` to `c_000156`, rebound `t_000085` and `t_000087`, added tests `t_000131` to `t_000140`, re-verified everything and recorded verdicts.
- **Consequences**: q_000005 now states that the SORD safety limit is disease-context dependent rather than one-directional, and q_000004 now records a benefit pathway that does not require lowering fructose production. Integrity's `PROV-005` caught `c_000149` claiming "caused" where the abstract says "by"; the assertion was narrowed to `c_000155` and promoted after re-verification. A harder 2023-2026 search for a human replication of the gut-sorbitol route found none, so `GAP-005` on q_000006 stands with fresh evidence behind it.

### ADR-114: claims can be listed by question, and a mis-binding was caught by hand

- **Date**: 2026-11-29
- **Status**: Accepted
- **Context**: Twice this session I needed the claims bearing on one question and had only the report: `claim list` filters by research and status but not by question, and `question` has no `show`. I grepped the generated report instead. While revising the q_000005 answer I then amended `t_000086`, which belonged to q_000007, leaving that answer without a current test until I noticed and restored it; nothing in the amend output said the previous claim had lost its only test.
- **Decision**: Added `claim list --question REF`, implemented by extending `core::list_claims` with a question filter over the `edge` table (`src_kind='claim'`, `dst_kind='question'`); an unknown question reference propagates the lookup error rather than returning every claim, and an empty result reads `no claims linked to <ref>`. A regression test links two claims to a first question, one of them also to a second, leaves one unlinked, and asserts each filter returns only its own claims, that a two-question claim is selectable by both, and that an unknown question errors.
- **Consequences**: A question's evidence set is now one command away, so the report no longer has to be regenerated to answer it. The mis-binding itself is documented but not prevented: `test amend --claim` still moves a test silently, and the only net is `EVID-001`/`EVID-012` on the orphaned claim when `check` next runs.

### ADR-115: the gut-sorbitol route has two parts, and only one is single-source

- **Date**: 2026-11-29
- **Status**: Accepted (research content decision)
- **Context**: `GAP-005` says q_000006's closed conclusion rests on one source (the zebrafish study, s_000017). A search for independent evidence that a host sorbitol pool exists in the mammalian gut and that bacteria compete for it found two papers that establish the premise without touching the endpoint. Yang et al., *Gastroenterology* 2023;164(7):1189-1201: fecal sorbitol is significantly higher in patients with active IBD than in remission or healthy controls; an IBD-associated C. difficile lineage (ST54) carries a sorbitol metabolization locus and metabolizes sorbitol in vitro and in vivo, unlike the predominant ST81; in mice, ST54 pathogenesis depended on intestinal-inflammation-induced conditions and on the presence of sorbitol; the authors propose eliminating dietary sorbitol or suppressing host-derived sorbitol production. Sato et al., *iScience* 2025;28(7):112934: sorbitol exacerbates DSS colitis in mice, raises colonic M1 macrophages, is reversed in IL-1beta-deficient mice and mitigated by antibiotics, and alters microbiota with Prevotellaceae and tryptamine correlated with M1 macrophages. Neither measures hepatic fructose.
- **Decision**: Registered `s_000045` and `s_000046`; added empirical `c_000158` to `c_000161` (human fecal sorbitol, bacterial utilization locus, sorbitol-dependent virulence, elimination proposal) and `c_000162` to `c_000165` (murine colitis exacerbation, M1 macrophages, microbiota correlation, the authors' conclusion); added derived `c_000166` (the route has two parts and only the hepatic consequence is single-source) and `c_000167` (luminal sorbitol is pro-inflammatory, a second liability). Linked all nine to q_000006; linked `c_000162` and `c_000167` to q_000005. Revised the q_000006 answer `c_000101` to `c_000168` to state the two-part structure, and the q_000005 answer `c_000157` to `c_000169` to add the gut-inflammation liability beside the SORD one; rebound `t_000092` and `t_000085`; added tests `t_000141` to `t_000150`; re-verified and promoted everything.
- **Consequences**: `GAP-005` still stands and is now precise: the human-relevant sorbitol pool and bacterial competition are independently supported in patients and mice, while the hepatic-fructose consequence remains s_000017 alone. q_000005 now records liabilities in both directions: loading sorbitol risks gut inflammation, while blocking sorbitol dehydrogenase risks losing a tumour-suppressing reverse flux.

### ADR-116: rebinding a test away from a live claim is refused unless forced

- **Date**: 2026-11-29
- **Status**: Accepted
- **Context**: ADR-114 recorded that `test amend --claim` moves a test silently. I hit this by amending `t_000086` (q_000007's only test) while revising q_000005's answer: the move succeeded, q_000007's promoted answer lost its only check, and nothing in the output said so. `EVID-012` would eventually report it, but only for a claim whose test "never produced a verified run" — a message that reads like an ordinary untested claim. The documented use case, revise-then-rebind, legitimately moves a test off a superseded claim, so a blanket refusal would break the normal flow.
- **Decision**: `amend_test` gained a `force` parameter and a pre-move `orphaning_claim` check. The check is skipped when the test was unbound, when the incoming claim is already the target, when the previous claim is superseded or RETRACTED, or when another test remains bound to the previous claim; otherwise it fails with a What/Why/Fix error naming the claim and offering `--force`. A regression test covers all five paths: allowed while a second test remains, refused for the last test (naming the claim and leaving the test unmoved), allowed with `--force`, and allowed for revise-then-rebind.
- **Consequences**: The silent-orphan failure mode is closed for the flow that produced it, and `--force` keeps an escape hatch for intentional transfers. The guard is advisory in one respect only: `claim invalidate` and `source retract` can still retire a claim's tests by cascade, which is intended.

### ADR-117: food-derived polyol-pathway inhibitors are exposure-limited, not potency-limited

- **Date**: 2026-11-29
- **Status**: Accepted (research content decision)
- **Context**: q_000002 concluded that no food-derived compound has human in-vivo evidence at human-achievable exposures, but only said the positive work was preclinical. That leaves the obvious objection open: perhaps the compounds work and the trials were never done. A 2026 review (Yan et al., *Pharmaceuticals* 2026;19(9):1393) closes it from the pharmacokinetic side. It reports that randomized trials of quercetin, hesperidin, anthocyanins, green-tea catechins, EGCG and soy isoflavones show "at most modest changes in liver fat or biochemical markers" and "do not demonstrate ... MASH resolution or fibrosis regression"; that flavonoid development is constrained by "poor aqueous solubility, extensive intestinal and first-pass metabolism, variable activity of circulating metabolites, and limited information on hepatic exposure"; and that the evidence supports "formulation-dependent investigational candidates rather than established MASLD therapies". A search for the chickpea rat study also surfaced a duplicate: the DOI was already registered as s_000009, and my new claim restated the existing c_000014.
- **Decision**: Registered `s_000047`; added empirical `c_000170` to `c_000173` (trial magnitude, absent MASH/fibrosis effect, the named biopharmaceutic barriers, the formulation-dependent conclusion) and derived `c_000176` (the divergence between rodent potency and human trial effect is an exposure constraint). Linked all five to q_000002 and `c_000172` also to q_000007. Revised the q_000002 answer `c_000102` to `c_000177` so the exposure explanation is part of the answer, rebound `t_000093`, added tests `t_000151` to `t_000155`, re-verified everything and promoted.
- **Consequences**: q_000002 now answers the follow-up objection in the answer itself: the compounds are potent enough in animals and the human shortfall is attributable to exposure, which is exactly the condition the question names. Two process findings are recorded separately in ADR-118: the source DOI dedupe refused the second registration, and integrity's `EVID-010 duplicate_quote` caught the duplicate claim that a broken client-side filter had hidden from me.

### ADR-118: claims can be listed by source; the duplicate was caught by the gate, not by me

- **Date**: 2026-11-29
- **Status**: Accepted
- **Context**: Before adding a claim from the chickpea study I filtered `claim list --json` client-side with PowerShell to see whether any claim already cited `s_000009`. The filter returned nothing, so I added `c_000174` — which restated the existing `c_000014` with the same source and quote. The cause was the client, not the engine: piping a native command's JSON straight into `ConvertFrom-Json` returned one opaque string, and the same misparse made a filtered `check --json` look like it had one unnamed group. Piping through `Out-String` first parses correctly. The engine's own gates both fired: `source add` refused the duplicate DOI with "use s_000009", and `check` reported `EVID-010 duplicate_quote` on c_000014 and c_000174. Merging the duplicate into `c_000014` cleared the warning.
- **Decision**: Added `claim list --source REF`, mirroring `--question`, implemented by extending `core::list_claims` with a source filter; an unknown reference errors rather than returning everything, and an empty result reads `no claims cite <ref>`. A regression test covers two claims on one source, a derived claim with no source, the unfiltered case, and the unknown-reference case. Also corrected the derived claim's basis (`c_000175` to `c_000176`) after the merge retired the id it cited.
- **Consequences**: The pre-add duplicate check is now one reliable command that does not depend on client-side JSON handling. The failure mode that produced this entry — trusting a silent empty filter result — is what the gates exist for, and they worked; the lesson is to distrust a negative client-side result before writing.

### ADR-119: alcohol is a fructose feedback loop, and the human heat trial narrows the kidney axis

- **Date**: 2026-11-29
- **Status**: Accepted (research content decision)
- **Context**: q_000003's answer rested on two alcohol claims (c_000045, c_000046) covering only that ethanol raises fructose via aldose reductase. The source behind them, s_000023, contains much more: a 2025 *Nat Metab* study reporting that global, conditional and tissue-specific ketohexokinase A/C knockout mice show reduced ethanol preference across two-bottle choice, conditioned place preference and operant self-administration, that genetic deletion *and* pharmacologic KHK-A/C inhibition suppress ethanol intake, that intestinal KHK-A/C deletion restores GLP-1, and that global and liver-specific knockout protects from alcohol-associated liver disease with less steatosis, inflammation and fibrosis under pair-matched ethanol. Separately, a 2026 human crossover trial (Tourula et al., *Am J Physiol Regul Integr Comp Physiol* 2026;331(2):R127-R146) put twelve healthy adults through four hours of simulated work-related heat stress with either a 55%-fructose or a 50%-fructose sport drink: AKI biomarkers rose with heat exposure (P < 0.001) but did not differ between drinks (P = 0.677).
- **Decision**: Added empirical `c_000178` to `c_000181` from s_000023 and `c_000182` to `c_000185` from s_000048; added derived `c_000186` (alcohol is now a feedback loop: fructose metabolism sustains intake, so it is a target rather than only a consequence) and `c_000187` (the human trial constrains a fructose-specific kidney effect instead of confirming it). Linked all ten to q_000003 and revised the answer `c_000099` to `c_000188`, rebound `t_000091`, added tests `t_000156` to `t_000165`, re-verified and promoted.
- **Consequences**: q_000003 now records alcohol as the strongest causal chain in the program while stating plainly that it is entirely murine, and records that the human heat/fructose axis has been tested once with a negative result on the fructose fraction. The previously ambiguous "only two exposures have evidence" framing is replaced by a graded account.

### ADR-120: SCREEN-001 covers every screening state, not only screened-out

- **Date**: 2026-11-29
- **Status**: Accepted
- **Context**: While registering sources this turn I checked the PRISMA flow and found eight sources (s_000041 to s_000048) sitting at screening status `identified` while each backed promoted claims with passing tests. `source add` leaves a source at `identified` by design, and I had never run `source screen` on any of them, so the program asserted evidence from sources it had formally never taken in. `check` was silent: `SCREEN-001` only fired for `screened_out` or `excluded`, and no other rule looked at screening state, so a claim on a merely-`identified` source passed every gate. I first wrote a new rule, then found `SCREEN-001` already covered the sibling case and folded the two together rather than shipping overlapping codes.
- **Decision**: Extended `SCREEN-001`'s predicate from `s.screening IN ('screened_out','excluded')` to `s.screening <> 'included'`, with the message distinguishing a screened-out source from one screening never included and a fix that names `source screen REF --status included`. The existing exclusion of `FALSIFIED`, `RETRACTED` and `INVALIDATED` claims is retained, since a falsified claim may legitimately cite the excluded source it refutes. A test creates a source and an empirical claim on it, asserts the finding appears while the source is `identified`, that screening it in clears the finding, and that excluding it re-raises it with the blocking state named. Verified failing-first by short-circuiting the predicate (`AND 1=0`), which made the test panic. Screened all eight live sources to `included`, so the flow now reads 48 included and `check` is back to the single intentional `GAP-005`.
- **Consequences**: A claim can no longer rest on a source the review did not accept, whatever its screening state, so the PRISMA counts and the claim set can no longer disagree silently. The cost is one more warning to clear per newly registered source, which is the intended workflow: register, screen, then claim.

### ADR-121: SCREEN-001 exempts history, and ADR-120 is corrected

- **Date**: 2026-11-29
- **Status**: Accepted
- **Context**: ADR-120 widened SCREEN-001 from two screening states to every non-`included` state but did not add the `superseded_by` filter that every other live-claim rule (`EVID-001`, `EVID-002`, `EVID-007`, `EVID-012`) uses. That left a latent regression: widening the predicate also widened the set of history rows the rule could report, so a superseded claim citing a newly `identified` source would raise a warning even though it no longer asserts anything and its head already carries the obligation. Reviewing the change also found a dangling comment left mid-rule after a first draft was folded away, which described SCREEN-001 at a location where no rule sits.
- **Decision**: SCREEN-001's query now includes `AND {live}`, using the same superseded filter as its siblings, and the explanation moved to the rule itself. The regression test was extended: after excluding the source it revises the claim so the old row is superseded, then asserts the live head is still reported and the superseded row is not. Proven failing-first by removing `AND {live}` again, which made exactly that assertion panic; restoring it made the suite pass. All 165 bindings were re-verified against the rebuilt binary.
- **Consequences**: The rule now matches the contract its siblings follow: history is kept for provenance and no longer generates warnings. ADR-120's description of the rule remains accurate about the predicate and the failing-first proof, but the implementation it describes was incomplete until this correction.

### ADR-122: hypotheses can be reweighed, and a closed question cannot leave one preregistered

- **Date**: 2026-11-29
- **Status**: Accepted
- **Context**: Reviewing the program after five turns of claim work showed two defects in the hypothesis layer. First, `confidence` was written only at registration: `hypothesis add` set it, `hypothesis amend` could change statement and criterion but not confidence, and `hypothesis outcome` set only status and note. After roughly forty new claims the fifteen hypotheses still carried the priors they were registered with on 2026-11-26, so the program had no way to record a posterior at all. Second, `h_000013` sat at PREREGISTERED while its question q_000003 was closed and answered, which no rule reported: the program stated a conclusion while its own falsifiable prediction still read as untested.
- **Decision**: Added `hypothesis weigh REF --confidence X --reason ...`, implemented by `runtime_hypotheses::weigh_hypothesis`: it validates the probability and the reason, refuses a no-op, writes a `confidence` amendment row with the prior and posterior, updates `confidence` and `updated_at`, and records a `hypothesis.weigh` event. Reweighing is refused once the status is SUPPORTED or REFUTED, because a decided hypothesis keeps the confidence it was decided at. Added rule `HYP-002`: a PREREGISTERED hypothesis whose question is closed is a warning whose fix is an outcome, and `INCONCLUSIVE` is documented as the honest outcome when the criterion is unmet. Tests cover the amendment contents, the three refusals, that an INCONCLUSIVE assessment stays revisitable while a decided one freezes, and that closing a question raises HYP-002 and recording an outcome clears it; the rule test was proved failing-first with `AND 1=0`.
  The pre-registration card renders the confidence history (prior, posterior, timestamp and reason) beneath the current estimate, because a card that shows only the latest number reports a posterior as if it were the registered prior; a test asserts the card carries both values and the reason.
- **Consequences**: Hypotheses now have an auditable posterior trajectory. Live, the new rule flagged exactly `h_000013`, which was adjudicated INCONCLUSIVE with the 2026 heat-stress crossover named as testing the exposure but not the analyte. Four posteriors moved with their claims cited: `h_000004` 0.30 to 0.22 (human flavonoid trials show at most modest effects and exposure is the documented constraint), `h_000005` 0.40 to 0.34 (a human heat trial with two fructose fractions found no fructose-attributable kidney signal), `h_000006` 0.55 to 0.62 (KHK deletion and inhibition reduce ethanol intake and protect from alcohol-associated liver disease in mice), `h_000009` 0.20 to 0.26 (an independent human gut sorbitol pool is documented). `check` is back to the single intentional `GAP-005`.

### ADR-123: a claim that produced verified evidence must be adjudicated

- **Date**: 2026-11-29
- **Status**: Accepted
- **Context**: The program outline showed two anomalies that turned out to share one root cause. Ten claims (`c_000158` to `c_000167`, the sorbitol batch from ADR-115) were still UNVERIFIED even though each already had a bound kill test that had been re-verified in the same session. `EVID-001` only inspects claims whose status is `PROVEN` or `NUMERIC`, so nothing reported a claim that had completed the evidence step and skipped the judgment. The downstream damage was visible: q_000006's consensus read `insufficient coverage (6/17 tested)` although the question was closed and answered, because `COVERED` in `synthesis.rs` counts only `PROVEN`, `NUMERIC` and `FALSIFIED`; and `GAP-005` still reported the question as resting on a single source because only the zebrafish claims were promoted.
- **Decision**: Added rule `EVID-013`: a live claim whose status is `UNVERIFIED` while at least one bound test holds a currently verified group is a warning naming those tests, with a fix to record a verdict or drop the test. A claim with no test is deliberately left alone, since a fresh claim is not a defect. A test creates one claim with an unrun test and one claim with no test, asserts neither is flagged, runs the first test to a current verified state, asserts the finding appears and names the test, then records a verdict and asserts it clears; the rule was proved failing-first with a short-circuited predicate.
- **Consequences**: The rule flagged exactly the ten real cases and nothing else across 165 claims. All ten were adjudicated (`PROVEN`), which also restored the programme's own summary: q_000006 now reports `consensus=+1.0000` with 16 of 17 claims covered, and `GAP-005` cleared because the question's promoted claims now rest on three sources (s_000017, s_000045, s_000046) rather than one. The finer caveat survives where it belongs: `c_000166` still states that only the hepatic-fructose endpoint is single-source. `check` now reports zero findings.

### ADR-124: a basis that cites retired evidence is reported, and can be repaired in place

- **Date**: 2026-11-30
- **Status**: Accepted
- **Context**: A basis names its premises by id (`rests on c_000003 and c_000004`). `claim revise` moves a conclusion to a new head and retires the old row, so every basis that named the old id silently begins pointing at history: the prose still reads as if it cites live evidence. Nothing checked this, and this session alone produced eleven revisions, so the risk was not hypothetical. The first check found three real cases in the program: `c_000114` cited `c_000083` (revised to `c_000088`), `c_000133` cited `c_000111` (revised to `c_000134`), and `c_000154` cited `c_000093` (revised through `c_000157` to `c_000169`). Repairing them by revision was disproportionate and would not have terminated cleanly: `c_000154` is cited by `c_000167` and `c_000169`, so superseding it would strand two more bases and force a cascade of five revisions to fix three citations, while changing an assertion, quote and verdict that were never wrong.
- **Decision**: Added rule `EVID-014`: scan each live claim's basis for whole `c_` plus six-digit tokens (a boundary check keeps `c_0000031` from reporting `c_000003`) and report any that names a superseded, retracted or invalidated claim, naming both the retired id and its successor. Added `claim amend-basis REF --basis ... --reason ...`, implemented by `runtime_claims::amend_basis`: it refuses a superseded target, a blank basis, a no-op and a missing reason, writes a `basis` amendment row holding before, after, reason and actor, updates the claim in place and records a `claim.amend-basis` event, so the claim keeps its id, status and verdict. Two tests: the rule's positive and negative cases plus the amendment contents and all four refusals, and a scanner test pinning the token boundary. Both were proved failing-first, the rule by short-circuiting its retired set.
- **Consequences**: All three live citations were repaired in place, `EVID-014` cleared, and the cascade was avoided. The rule also inherits the `live` filter its siblings use, which the first version of the test caught: without it the superseded synthesis kept reporting its own stale basis, the same defect corrected in ADR-121.

### ADR-125: the direct fructose tracer exists only in mice, and the one target-engaged experiment was negative

- **Date**: 2026-11-30
- **Status**: Accepted (research content decision)
- **Context**: q_000008 asks whether endogenous fructose production is demonstrated in humans and whether its magnitude is quantified. A targeted search for human endogenous fructose measurement surfaced two 2026 papers that are already registered (`s_000005`, `s_000024`) but were only partly extracted. Buziau et al. (*Mol Genet Metab* 2026;149:110219) adds two things the program had not recorded: 13C6-glucose is incorporated into hepatic fructose 1-phosphate in both aldolase B-deficient and wild-type mice, which is the only direct isotopic evidence of the conversion in the program and is murine; and HFI patients and Aldob-/- mice accumulate F1P and intrahepatic lipid despite strict fructose restriction, which means the HFI model is not fructose-free even though downstream metabolism is blocked. van Oeteren et al. (*Am J Clin Nutr* 2026;124:101571) shows glucoselysine is substantially a dietary marker: it is lower in fructose-restricted HFI patients than in controls and falls with dietary restriction in a randomized trial, with only the residual attributed to an endogenous pool.
- **Decision**: Added empirical `c_000189` (murine isotopic conversion) and `c_000190` (F1P and IHL accumulation despite restriction), plus derived `c_000192`, which records the closest controlled test of the production-to-steatosis link in the program: an aldose reductase inhibitor lowered hepatic fructose in Aldob-/- mice (P = 0.002) and left intrahepatic lipid unchanged (P = 0.71). The first version of `c_000192` generalised from that one model; revising it narrowed the claim to the experiment actually run. Revised the q_000004 answer `c_000156` to `c_000193` after `GAP-004` reported counter-evidence recorded after the answer was concluded, correcting the claim that HFI has no fructose metabolism at all. Revised the q_000007 answer `c_000142` to `c_000194` to state that direct isotopic evidence exists only in mice and that glucoselysine is substantially dietary. Weighed three posteriors down with their reasons: `h_000012` 0.30 to 0.20 (glucoselysine mainly indexes intake), `h_000007` 0.30 to 0.24 (target engaged, outcome unmoved in one mouse model), `h_000010` 0.25 to 0.22 (no human validation against tissue production).
- **Consequences**: The program now distinguishes demonstration from quantification and from measurement, which is what q_000008 and q_000007 were asking: production from glucose is demonstrated in humans by serum fructose during an OGTT, direct isotopic proof exists only in mice, and no human production rate has been quantified. q_000004's answer now carries its strongest available negative result instead of only the absence of a human trial. The search also confirmed the program was already current on both papers, so the value came from extraction depth rather than new sources.

### ADR-126: an absence claim is dated, and the program now says when it is stale

- **Date**: 2026-11-30
- **Status**: Accepted
- **Context**: Nine `UNKNOWN` claims carry the program's negative findings ("no human study reports X"). `EVID-007` only requires that such a claim record why evidence is missing; nothing compared that abstention against the corpus it described. All nine were recorded on 2026-11-26, before the source count nearly doubled, so each was asserting a search result over a corpus that no longer existed. The search date survived only as prose inside the verdict evidence, which is not a usable signal — the structural comparison available is `source.retrieved_at` against `verdict.at`.
- **Decision**: Added rule `GAP-006`: for each live `UNKNOWN` claim linked to a question, compare its latest `UNKNOWN` verdict with the retrieval time of every source cited by another claim on the same question, and report the claim naming those sources when any arrived later. The question scope matters — a source joining an unrelated question must not make an absence claim stale — and a test covers that negative case, the positive case, the message contents, and the no-later-evidence baseline. Proved failing-first with a short-circuited predicate.
- **Consequences**: The rule flagged all nine absence claims, each predating between one and nineteen later sources. Every one was genuinely rechecked on 2026-11-30 rather than date-bumped: seven were re-recorded `UNKNOWN` with the specific later sources considered and the search performed, and two were revised because the new evidence changed what could honestly be claimed. `c_000032` now states that the human half of the gut-sorbitol premise is documented while only the hepatic link is absent, and `c_000033` restates the speculation around the zebrafish result and the Aeromonas rescue with the human extrapolation explicit. Rebinding their tests and repairing the q_000006 answer basis then triggered `REV-002` and `EVID-014` on my own edits, which were fixed in dependency order — the rules caught work that would otherwise have gone stale silently.

### ADR-127: the zebrafish source was already registered, and its extraction was already complete

- **Date**: 2026-11-30
- **Status**: Accepted (negative research result, recorded deliberately)
- **Context**: While rechecking the absence claims I searched for an independent replication of the gut-sorbitol route and found Jackstadt et al., *Sci Signal* 2025;18(910):eadt3549 — "Intestine-derived sorbitol drives steatotic liver disease in the absence of gut bacteria" — with isotope tracing from dietary glucose to host intestinal sorbitol, an Aeromonas rescue, an epalrestat-sensitive sorbitol-production step, and a high-dose sorbitol phenocopy. I began registering it as a new source. The DOI dedupe refused it: the paper is `s_000017`, the program's original and only zebrafish source, and its five key elements are already captured as `c_000028`, `c_000029`, `c_000096`, `c_000097` and `c_000098`.
- **Decision**: No source or claim was added. The dedupe refusal was accepted as correct rather than forced with a new DOI, and the near-miss is recorded here because the alternative — a duplicate registration under a second id — is exactly the failure `EVID-010` and the DOI guard exist to prevent. `GAP-005`'s single-source finding therefore still stands for the hepatic endpoint: it is true, not an artefact of incomplete searching.
- **Consequences**: The program's central unreplicated link is now known to be genuinely unreplicated after a deliberate search rather than unreplicated because nobody looked. The practical lesson from three near-duplicates this session is that the dedupe guards fire before the duplicate is written, which is the correct order.

### ADR-128: batch source import runs in one process with a resumable checkpoint

- **Date**: 2026-12-11
- **Status**: Accepted
- **Context**: Importing the Obezite corpus (458 works) through one "source add" process per record took roughly 40 minutes of wall time under load and survived only because the import driver was hand-written with per-record JSONL checkpointing in Python. The Dec 5-6 claim port shows the same cost signature (13 incremental DB backups). There was no engine-owned batch path, so every corpus import re-invented resume semantics.
- **Decision**: Added "source import REF --file PATH.jsonl [--checkpoint PATH] [--dry-run]" backed by core::import_sources. Records are JSON objects (title, authors, year, doi, url, kind); the import runs in one process, reuses works already registered by DOI or normalized title+year instead of duplicating them, and appends every completed record to the checkpoint (synced per record) so a killed run resumes by skipping finished keys. Keys completed during the current run count as reused, not skipped. Failed records are reported in the summary (process exit 1) and are not checkpointed, so a fixed file retries exactly those. Dry runs write neither database nor checkpoint. Three contract tests in rust/tests/batch_import.rs cover add/reuse/resume, title reuse, and bad-record reporting; the resume-count semantics were caught failing-first by the adds/reuses/resumes test.
- **Consequences**: Corpus-scale source intake is now minutes of in-process work with resumable semantics the engine owns. Backup guidance added alongside: "db backup" (VACUUM INTO) is the only sanctioned database copy; hand-copying research.db/-wal/-shm files can produce a malformed copy (observed 2026-12-11). The prior Python checkpoint driver for the obezite corpus remains in docs/obezite-integration/ as the worked example this replaces.

### ADR-129: bind kill-test inputs to the registration working directory and embed engine code provenance at build time

- **Date**: 2026-12-15
- **Status**: Accepted
- **Context**: Three external reports surfaced provenance and audit gaps. First (PR #3), `test add` resolved relative `--input` paths against the compile-time crate root (`CARGO_MANIFEST_DIR/..`), while the command ran in the caller's working directory; a missing file hashed to a constant, so editing the file the command read never retired `NUMERIC` evidence. CodeRabbit review of PR #3 additionally noted that (a) running a test later from a different working directory still decoupled the hashed file from the file read by a relative command, (b) `to_string_lossy()` could silently mangle non-UTF-8 Unix paths, and (c) replacing a declared file with a directory caused `inputs_sha256` to abort `check` instead of retiring evidence. Second (Issue #4), `provenance::code_sha256()` walked `rust/src/**/*.rs` on disk at runtime via `CARGO_MANIFEST_DIR`, breaking installed binaries without a source tree and letting uncompiled source edits falsely mark valid evidence stale. Third (Issue #5), `EVID-001` vs bound kill tests on `master` was already resolved on `main` by ADR-067.
- **Decision**: Added `provenance::declare_inputs` and fallible `provenance::display_path`, bumped schema to v15 with additive `killtest.working_dir` so `run_test` executes in the registration directory (empty `working_dir` keeps legacy behavior), updated `inputs_sha256` to hash directories injectively with `KIND_DIR` instead of aborting `check`, and added `rust/build.rs` (using already-declared `sha2`) to embed `BUILD_CODE_SHA256` and `BUILD_CODE_FILES` with the exact same length-prefixed `(name, kind, content)` algorithm at compile time. Updated `README.md`, `docs/ARCHITECTURE.md`, and added regression tests in `rust/tests/parity.rs` covering relative inputs, refusal of missing/dir/glob inputs, file-turned-directory handling, `working_dir` execution, and the Issue #5 `NUMERIC` repro.
- **Consequences**: Kill-test input bindings now match the exact files commands read across working directories, `code_sha256` works in standalone installed binaries with zero runtime source-tree I/O while preserving identical digests for matching sources, and legacy v14 databases migrate cleanly without invalidating existing bindings.

### ADR-130: init and batch import report their real contract after corpus stress tests

- **Date**: 2026-12-16
- **Status**: Accepted
- **Context**: Free-subagent stress tests of the law (`r_000003`), endogenous-fructose (`r_000001`) and obesity (`r_000002`) corpora surfaced three engine-level gaps. First, `init` still printed and returned `schema_version: 14` after schema v15 shipped in ADR-129 because the CLI hardcoded the old number. Second, `source import --dry-run` used a weaker, different validation rule than `source add` and apply, reporting missing titles as "no identifier (dry-run validation)" and accepting records with an unknown kind or implausible year that apply would reject. Third, `test amend` missing-input errors told the operator to run `test add`, and text-mode `source import` printed only a failed count, hiding which records failed and why.
- **Decision**: `init` now derives its text and JSON schema version from `vocab::SCHEMA_VERSION`. `core::validate_source_fields` is shared by `source add`, `source import` apply and `source import --dry-run`, so dry-run and apply report identical per-record validation errors; the ADR-128 partial-commit contract stays intact (a malformed JSON line rejects the whole file before writing, while per-record validation failures leave valid records committed and exit 1). Text-mode `source import` lists each failed record with its index, error and title; `declare_inputs` names both `test add` and `test amend` in its fix text. Added regression tests for CLI init output on fresh and repeated runs, dry-run/apply validation parity, and the amend message, and refreshed stale schema-14 references in the docs.
- **Consequences**: Automation can trust `init --json` schema_version and dry-run validation results, operators see per-record import failures without switching to `--json`, and amend errors point at the command they ran. Findings about missing external law inputs (`../kanun-doktoru`), stale or absent kill-test bindings and the obesity program's pre-engine PROVEN claims remain data-state findings rather than engine defects.

### ADR-131: close audit P1/P2 defects in search, safety gating, ledger verification, statistics and AI integrity

- **Date**: 2026-12-16
- **Status**: Accepted
- **Context**: The four bounded engine audits (`r_000004`..`r_000007`) recorded concrete defects behind passing tests. `search` sliced snippets by byte offsets taken from a lowercased copy and panicked on non-ASCII text; `run analyze` compared safety status against `FAIL`, a value `engine_safety` never emits, so `FAIL_SAFETY` compounds became `CANDIDATE`; `candidate.noael-hed` defaulted human `km` to 3.0 instead of `HUMAN_KM=37.0`; `events --verify` filtered out blank-hash rows so a forged unhashed event passed verification while `record_event` ran read-compute-insert outside a write lock; `run` created a 0-table database; an unsupported species aborted `run analyze`; `welch_t`, `bootstrap_ci`, `pearson`, `linregress` and `compare_groups` emitted sentinel zeros for unestimable inputs; `group_values` turned non-numeric values into 0.0; `AI-001` stopped after the first bad citation and `AI-002` accepted any historical verification instead of a current binding; `license_block` read `LICENSE` through the compile-time source path; and the docs still advertised `events --tree/--path`, eight `run` capabilities and a nonexistent `migrations.rs`.
- **Decision**: Reworked `search::snippet` to map lowercase characters back to original character indices and slice by characters. Fixed `engine::analyze` to reject `FAIL` and `FAIL_SAFETY`, default `candidate.noael-hed` to `engine_safety::HUMAN_KM`, compute `candidate.screen` once, and have `engine_safety::assess` record an uncomputable HED as a caution instead of aborting. `record_event` now opens an immediate transaction when the caller has none; `verify_events` checks every row and flags empty `event_hash`. `run` initializes its database like other authoring commands. Unestimable statistics return JSON `null` (mean/difference too for empty groups), `claim_trend` and discovery propagate the null, and `group_values` returns an actionable error for non-finite or non-numeric values. `AI-001` reports every unresolvable citation; `AI-002` requires a currently verified group using `killtest::current_verified_groups`. `build.rs` embeds the normalized `LICENSE` digest so manifests detect license drift without runtime source-tree access. Refreshed `README.md`, `docs/CONSOLIDATION.md` and `rust/README.md`.
- **Consequences**: Non-ASCII corpora can be searched safely on the shared DB, safety failures are no longer promoted, tampered or unhashed ledger rows are detected, unmeasurable statistics stay visibly missing, and AI-origin claims cannot rest on stale bindings. Added failing-first coverage for each fix; `cargo test` passes 126 tests (8 unit + 5 batch import + 113 parity).

### ADR-132: source retraction marks siblings, respects dependents and reports what it retired

- **Date**: 2026-12-16
- **Status**: Accepted
- **Context**: Closing the behavioral probes recommended by the integrity/cascade audit exposed three defects in `cascade::retract_source` that its documentation already described differently. The `siblings` field was hardcoded to an empty array even when DOI twin rows were retracted; a source with no DOI never had its own status set to `retracted` because the status update loop ran only inside the non-empty-DOI branch; and every entry in the preview's `affected` list was marked `RETRACTED` directly, including transitive dependents that the documented contract says are `INVALIDATED` with `cascade:<claim>` evidence. `cascade::preview` also emitted a shared dependent once per citing claim, which could inflate the bulk-retraction guard and duplicate rows in the preview. Separately, `docs/ARCHITECTURE.md` and `docs/MECHANICS.md` still advertised removed `events --tree/--path` flags and a per-program event sequence, and `docs/merge/PROJECTS-SCAN.md` omitted five current workspace directories.
- **Decision**: Added a `doi_siblings` helper shared by preview and retraction (normalized DOI, excluding already-retracted rows). `preview` now deduplicates affected claim ids by first occurrence. `retract_source` processes only depth-0 claims directly citing the root or a twin source as `RETRACTED`, invalidates their live transitive dependents as `INVALIDATED` with `cascade:<claim>` evidence, updates the root source and every twin row to `retracted`, and returns the actual sibling ids. Added scratch-DB tests for DOI-twin retraction, bare-source retraction and UNKNOWN-dependent invalidation; aligned the event-log and statistics wording with the current implementation and added the missing directories to the project-scan addendum.
- **Consequences**: Retraction output can be audited (`siblings` and `affected` reflect the graph), dependents keep the correct `INVALIDATED` status instead of looking like retracted assertions, and every workspace directory is again listed. `cargo test` passes 128 tests (8 unit + 5 batch import + 115 parity) and the project-scan Python test passes.

### ADR-133: close search-agent findings in command execution, import dedupe, capabilities and JSON contracts

- **Date**: 2026-12-16
- **Status**: Accepted
- **Context**: Four concurrent real-literature stress runs (GLP-1 lean mass, microplastics in placenta, vitamin D respiratory infections, curcumin bioavailability; OpenAlex/Europe PMC/Crossref) surfaced engine defects after verification against the `research-engine` release binary. On Windows, `killtest::run_once` passed the command as a standard quoted argument to `cmd /C`, so `python "C:\path\script.py"` arrived with backslash-escaped quotes and exited 2; `test verify --json` reported only hashes, hiding the failure. `source import` checked only the DOI map for DOI-bearing records and keyed titles by year, so an Europe PMC record without DOI/year and its DOI-bearing MED twin registered twice; it also dropped `abstract`, `venue`, `tags`, `study_type` and `arxiv` from JSONL records, and `add_source` accepted variant DOI forms (`https://doi.org/...`) as distinct works. `run execute` capabilities read one key name and returned empty successes on other fields (`{"doi":...}` for `normalize-doi`, `{"title":...}` for `study-type`, `{"records":[...]}` for `corpus.duplicates`), and `catalog.study-type` did not expose the existing title/abstract classifier. `claim history` returned verdict rows even though docs and the original Python implementation render the revision chain oldest first. Failing `--json` commands printed plain text to stderr with no JSON body; blank-provenance `analysis stats` reasons still claimed "same protocol, instrument and unit".
- **Decision**: On Windows `run_once` now passes `/S /C "<command>"` through `CommandExt::raw_arg`, preserving quoted paths and spaces; each main run record includes `output_tail`, `duration_ms` and the result includes `expected_exit`. `source import` dedupes on `runtime_sources::normalize_doi` / `normalize_title` with a title fallback that respects missing DOI/year without merging two different non-empty DOIs, stores optional metadata columns via `add_source_with_extras` (also exposed as `source add --arxiv/--venue/--abstract/--tags/--study-type`), and enriches missing fields on reused rows without overwriting recorded values; `add_source` refuses normalized duplicate DOIs. Source search scans abstract, venue, tags, study type and arXiv id in addition to title, authors, DOI, URL and kind. `engine::execute` validates required fields with What/Why/Fix errors, accepts field aliases, and uses `infer_study_type` when `study-type` receives `title`/`abstract`. `core::revision_chain` ports the Python revision chain (oldest first, cycle-guarded) and `claim history` emits it in JSON and text. `main.rs` prints `{"ok": false, "error": {"what", "why", "fix"}}` on stdout for `--json` failures and keeps stderr text only for text mode. Unprovenanced or unit-less comparisons report a "comparability is unverified" reason instead of vacuous equality. Documented in `README.md`, `rust/README.md` and `docs/ARCHITECTURE.md`.
- **Consequences**: Long quoted kill-test commands run reliably from any stored working directory and failures are diagnosable from `test verify --json` alone; cross-provider imports collapse to one source per work and retain abstracts for search; capability misuse fails loudly with an actionable fix message; `claim history` matches its documented contract; and automation parsing `--json` always receives JSON. Added regression tests for quoted paths, verify diagnostics, import metadata/title-fallback/dry-run parity, capability validation/aliases, revision-chain history, unprovenanced comparability wording and JSON error output; `cargo test` passes 135 tests (8 unit + 6 batch import + 121 parity).

### ADR-134: claim question links are validated and removable, screening rationales are recorded, and report JSON is structured

- **Date**: 2026-12-16
- **Status**: Accepted
- **Context**: Closing the remaining findings from the four bounded engine audits (`r_000004`..`r_000007`) and the real-literature stress runs (`r_000008`..`r_000015`) after ADR-131..133 left three gaps. First, `claim link-question` passed `--stance` straight to `record_edge` without checking the closed `CLAIM_QUESTION_RELATIONS` vocabulary, so a typo such as `answerss` became an edge no rule, consensus or report could read; and there was no command to remove an erroneous claim-question link, which forced six spurious `contradicts` rows (copied onto revised omega-3 answer claims) to be deleted from `research.db` by direct SQL. Second, `source screen --status included --reason "<rationale>"` validated the rationale against the exclusion-only `SCREENING_REASONS` taxonomy and then cleared it for non-terminal states, so five stress runs could not store inclusion rationales and worked around it with empty reasons. Third, `report --json` emitted only `{"report": "<markdown>"}`, so automation had to scrape integrity codes out of markdown.
- **Decision**: Added `core::link_question`, which lowercases the stance, validates it against `CLAIM_QUESTION_RELATIONS` (`supports`, `contradicts`, `answers`, `mentions`) and records the edge; `claim link-question` now uses it and returns claim, question and stance alongside the edge id. Added `core::unlink_question` and `claim unlink-question CLAIM QUESTION [--stance STANCE] [--reason NOTE] [--actor WHO]`: it deletes one stance or all stances between the pair in one transaction, refuses when nothing matches (listing the recorded stances as the fix), and records a `claim.unlink_question` event. `core::set_screening` now applies the closed exclusion taxonomy only to terminal decisions (`screened_out` and `excluded`, with an empty reason defaulting to `other`); non-terminal states keep a trimmed free-text inclusion rationale in `screening_reason`, which PRISMA counts continue to ignore because they aggregate only terminal reasons. The existing `screening_decision_rules` test was updated (same name, new documented expectation: rationale stored for `screened_in`/`included`, bogus exclusion reason refused) and README/MECHANICS were clarified. Added `synthesis::report_bundle` returning the rendered text plus the research row, counts and scoped findings; `report --json` now emits all four fields and keeps `"report"` as the markdown text.
- **Consequences**: Automation can rely on `report --json` for counts and integrity codes, inclusion rationales are persisted instead of rejected, and wrong stances can be corrected through an audited command rather than raw SQL. Failing-first tests `question_links_validate_stance_and_can_be_unlinked` and `report_json_exposes_structured_counts_and_findings` cover the new contracts; `cargo test` passes 137 tests (8 unit + 6 batch import + 123 parity).

### ADR-135: close the residual report, consensus, screening and duplicate-quote findings

- **Date**: 2026-12-16
- **Status**: Accepted
- **Context**: The audit follow-up report (`reports/RESEARCH-ENGINE-AUDIT-FOLLOWUP-2026-12-16.md`) left six residual findings. Three were display heuristics that misreported the graph: consensus counted `answers` edges as positive support even though an answer states a conclusion (often a null one) and carries no polarity; a resolved hypothesis whose rationale was recorded as verdict evidence without `--note` printed `outcome note: -`; and the report's PRISMA line counted current-state buckets, so `identified` fell to 0 once every source was included, and `source prisma` did not expose a cumulative funnel. A fourth was performance: `EVID-010` recomputed `info_words` for every sibling quote on every claim, so the duplicate-quote check was quadratic on the shared database and `report`/`check` took tens of seconds cold on the 25 MB graph. The analysis audit also questioned the exact Mann-Whitney two-sided p at the distribution mean; review shows the symmetric tail formula `2 * min(P(U <= u1), P(U >= u1))` is exact for `u1 != mean` and clamps to 1.0 at the mean, so the formula is correct and now has an enumeration test.
- **Decision**: `synthesis::consensus` now adds weight only for `supports` (positive) and `contradicts` (negative); `answers` and `mentions` contribute none. The hypothesis report block falls back to the latest non-empty verdict evidence for the outcome-note line when `outcome_note` is empty and omits the duplicate evidence line; a recorded note still takes precedence. Both `context::prisma_flow` and `runtime_screening::prisma_flow` return `counts` (current-state buckets) plus `funnel = {identified: total, screened: total - identified, excluded: screened_out + excluded, included}`, and the report prints `PRISMA flow: identified N -> screened N -> excluded N -> included N (x.xx%)` before the bucket table. `integrity::information_classes` takes a precomputed `duplicate_quote` flag built from an O(n) per-`(research, normalized words)` index that records whether a distinct raw quote shares the normalization, preserving the old raw-equality exclusion in linear time. Added `consensus_does_not_count_answers_as_support`, `report_falls_back_to_outcome_evidence_when_note_is_empty`, `mann_whitney_exact_p_matches_enumeration_and_clamps_at_mean`, and funnel assertions in `runtime_prisma_flow` and `report_screening_table_has_labels_and_counts` (`rust/tests/parity.rs`). Documented the cumulative funnel, answer-neutral consensus and note fallback in `README.md`, `docs/ARCHITECTURE.md` and `docs/MECHANICS.md`.
- **Consequences**: Report consensus no longer rewards null answers, hypothesis rationales are visible without a second pass, PRISMA output is directionally meaningful at every screening state through both the CLI and the report, and `check`/`report` drop the quadratic duplicate-quote scan on large programs. `cargo test` passes 140 tests (8 unit + 6 batch import + 126 parity); the rebuilt engine hash changed, so bound tests across programs were re-verified (`test verify-all --stale`) and report manifests regenerated.

### ADR-136: close old-project integration candidates and remove previous-project data

- **Date**: 2026-12-18 (completed 2026-12-19)
- **Status**: Accepted
- **Context**: The older-project integration review (`reports/combined/old-projects.md`) found five integration candidates for the host and a cleanup request: the engine should retain the useful capabilities of older workspace projects while no longer carrying their docs/data in this repository. The gauge series/chart port had been dropped in the full-Rust rewrite; the article-writer `article-citations/1` seed did not import; litmus forensic numerics and modelduck paired statistics were absent; and `util::atomic_write_text` was a single-rename write weaker than PRINCIPLE-013.
- **Decision**: Added `rust/src/series.rs` (parse_numbers, nearest-rank percentile, summary, histogram, boxplot, sparkline, bar chart, stats table, histogram/box renderers; golden output preserved). Added `rust/src/forensics.rs` (exact-decimal parse with trailing-zero preservation, p-value scientific normalization, context guard, exact GRIM/GRIM percentage/GRIMMER with SE and variance rescue, rounding-aware statcheck with F/chi2/z/r distributions, duplicate numeric-block detector with index/constant/grid/auxiliary-header guards and identical/offset/affine patterns). Extended `rust/src/stats.rs` with gamma/chi-square/F/normal tails plus Wilson, finite-population subset interval, exact McNemar, and exact/seeded sign-flip tests; added `analysis paired` (matched calendar-day contract, exact sign-flip, exact McNemar and Wilson companions for binary outcomes). `source import` now accepts an article-citations/1 seed JSON object alongside JSONL and maps BibTeX `type` to `kind` and `pmid` to a `pmid:<id>` tag. `util::atomic_write_text` now uses a unique temp file, flush + fsync, five retry-and-backoff renames, Unix directory fsync and temp cleanup. `run execute` gained `series.*` and `audit.*` capabilities (six subsystem vocabulary); legacy capability aliases (`pnn-rules`, `fluid-bridge`, `obezite-atiflar`) were removed and the parity test now rejects them. Removed previous-project data and docs: `docs/merge/`, `docs/obezite-integration/`, `docs/CONSOLIDATION.md`, `tests/test_projects_scan.py`, `lattice.db`, old `research.db` backups, the Kanun Doktoru pilot `research/tr-mevzuat-2026`, the legacy `r_000002` (obezite-mekanizma-projesi) and `r_000003` (tr-mevzuat-2026) programs from the shared `research.db` (surviving event chain re-chained so `events --verify` passes), the stale Python test command and deleted-pilot evidence in `.aikit/project.json`, and leftover scratch dumps/checkpoints in the project root; README/rust README/ARCHITECTURE/MECHANICS updated and remaining older-project wording genericized. Deferred photo-harbor evidence attachments and modelduck generation-manifest extension.
- **Consequences**: The host now exposes 154 passing Rust tests (9 unit + 6 batch import + 13 integration_ports + 126 parity; `rust/tests/integration_ports.rs` pins the new ports). The capability vocabulary is 22 names across six subsystems with no legacy aliases. The repository and shared graph no longer carry previous-project docs/data (15 current programs remain: `r_000001` and `r_000004`..`r_000017`); review evidence remains in the AIKit `reports/` inbox (local-only). All 10 current programs (`r_000008`..`r_000017`) are fresh after the rebuild (249 bound kill tests; no stale tests remain), report 0 errors / 0 warnings, and have regenerated strict-clean manifests; `events --verify` passes on 341 events; legacy audit snapshot programs keep stale tests by design.

### ADR-137: close free-model swarm audit findings (bugs, contracts, studio surface)

- **Date**: 2026-12-19
- **Status**: Accepted
- **Context**: A six-agent read-only audit swarm (free models per `knowledge/model_benchmarks.md`) reviewed research-engine for bugs, gaps, missing implementations and functionality across core lifecycle/integrity, stats/forensics/series, CLI/capabilities/reporting, lattice/studio/AI/experiments and cross-cutting reliability. Findings were independently verified against code and runtime probes before any change; rejected items and design-intent items were separated from real defects.
- **Decision**:
  - **Statistics windows**: numbered SQL placeholders are now assigned sequentially in `observations::group_values`, `analysis::group_provenance` and `analysis::paired_statistics`, fixing `--until`-only windows (previously SQLite parameter-count errors and empty pairs).
  - **Forensics**: `normalize_p_value` bounds negative exponents (checked negation, magnitude <= 1000) so `1e-2147483648` can no longer overflow or allocate gigabytes; oversized inputs stay as original text.
  - **Core lifecycle**: `set_source_status` refuses `retracted` while live claims still cite the source and directs to `source retract`; `source.status` and `source.screening` events are recorded as documented; `retract_source` records a `source` invalidation row and `source.status` events; `record_outcome` refuses overwriting a `SUPPORTED`/`REFUTED` hypothesis (an `INCONCLUSIVE` assessment stays revisitable); new integrity rule `REV-003` (error) reports dangling or self-referential `revision_of`/`superseded_by` links; per-program findings (`context::findings_for_research`) now include observation subjects so audit counts match full `check` findings.
  - **AI provenance**: `ingest_claim` validates stance against `CLAIM_QUESTION_RELATIONS`, rejects cross-program question links and commits claim, question edge, artifact update and event in one transaction; `ingest_hypothesis` and `propose_test` are atomic via new `core::add_hypothesis_in` and `killtest::add_test_in` transaction helpers.
  - **Studio web**: URL decoding is UTF-8-safe and decodes `+` to space; `/api/search` honors `stance`, `min_confidence`, `year` and `/api/export-bibtex` honors `q`, `tags`, `study_type`, `year`; added GET `/api/subgraph`, `/api/path`, `/api/prisma` and POST `/api/screen`; the outline drawer matches the backend outline shape; inline handlers use `jsq()` (JSON-encode then HTML-escape) instead of raw single-quoted JS interpolation and `esc()` escapes single quotes, closing stored XSS sinks.
  - **Studio MCP**: `search` filters, `neighbors` kind filter, `subgraph`, `find_path`, `set_question_status`, `screen_paper`, `get_prisma_flow`, `export_snapshot` are dispatched per the advertised schema; `analyze_graph` computes the keystone ranking honoring `limit`. `export_snapshot` accepts `.jsonl`/`.graphml`/`.cyjs`/`.bib` targets via atomic writes.
  - **Lattice**: new `screening.rs` (record/get/list screening decisions, PRISMA 2020 flow counts, Markdown and escaped SVG renderers); `lattice_repo::search_filtered`, `find_path`, `neighbors_filtered`, `subgraph`; `lexical_score` counts matched terms for single-term queries; `parse_arxiv` no longer slices `published` at non-char boundaries; `discover` distinguishes unconfigured live providers from unknown ones; snapshot claim labels read `text` (falling back to `assertion`), GraphML escapes quotes, BibTeX sanitizes braces/newlines with balanced output.
  - **Tests/docs**: new `rust/tests/audit_fixes.rs` pins all fixes; README/MECHANICS/ARCHITECTURE/rust README updated.
  - **Rejected with rationale (not changed)**: `events --verify` strictness on empty hashes (pinned by `events_verify_rejects_unhashed_rows`; ADR-131 removed the bypass), `killtest::authoritative_group` earliest-non-replaceable behaviour (documented: a later completed attempt cannot displace an earlier `subject_failed` attempt), keeping tests/observations on a superseded claim in `revise_claim` (documented history model with `REV-002`), and per-role kill-test transactions (holding a write lock across subprocess execution would starve concurrent writers).
- **Consequences**: `cargo test` passes 167 tests (154 previous + 13 `audit_fixes`); release binary rebuilt; the 10 current literature programs remain fresh with 0 errors / 0 warnings after the rebuild and re-verification, manifests regenerated, and `events --verify` passes. **Deferred (verified open gaps)**: the Studio web UI still advertises routes whose ported adapters are absent (`/api/demo`, `/api/extract`, `/api/ingest-text`, `/api/link-related`, `/api/hypothesize`, `/api/synthesize`), and `tools/list` still advertises MCP tools without dispatchers (`extract_claims`, `related_findings`, `brief`, `review`, `synthesize`, `import_snapshot`, `diff_snapshot`, `propose_hypotheses`) plus the `format:svg` meta option and `prompts/get` stub. These require porting the corresponding Python adapters (extraction, inquiry, synthesis, related findings, snapshot import/diff) and are tracked in `reports/combined/research-engine.md`.


### ADR-138: second swarm batch (paired statistics policy, ledger migrations, reporting contracts)

- **Date**: 2026-12-19
- **Status**: Accepted
- **Context**: The remaining free-model audit agents (stats/forensics/series, CLI/capabilities/reporting, cross-cutting reliability) returned findings. Each was verified against code and tests before change, and findings that described documented design were rejected rather than churned.
- **Decision**:
  - **Paired analysis**: added `analysis::paired_statistics_with_policy` (strict wrapper `paired_statistics` keeps its signature) so paired runs apply the same `group_provenance` + `comparability` gate as `analysis stats`, reject non-finite stored values with `observation ... has no finite numeric value`, carry `comparability` and warnings in the result, and accept `--allow-incomparable` / `--allow-self-reported` on the CLI. Sign-flip Monte Carlo uses fixed seed `0x5EED` (exposed as `sign_flip.monte_carlo_seed`) with `(extreme + 1) / (permutations + 1)` smoothing so estimates are deterministic and never exactly zero; the paired warning names the seed and smoothing.
  - **Forensics**: statcheck no longer adds the bogus `2 * p_up` candidate for chi-square `df=1` (for df=1 `chi2_sf` is already two-sided; a directional one-tailed report halves it when `one_tailed_allowed` is set). `check_grimmer` documents that a GRIM-inconsistent mean yields `None` and callers run `audit.grim` first; README repeats the precondition.
  - **Ledger and migrations**: schema migration now records `db.migrate` through `core::record_event` (hashed, sequenced) instead of a raw unhashed INSERT. `record_event_inner` links to the immediately preceding event in `(seq, id)` order rather than the last non-empty hash, so the first event after grandfathered pre-hash rows restarts the chain with empty `prev_hash`, matching `integrity::check`. ARCHITECTURE's transaction paragraph now describes the real autocommit-aware helper pattern (`*_in` variants, `is_autocommit`) instead of a nonexistent re-entrant `transaction()` helper, and the schema section documents current version 15, additive `MIGRATIONS`, hashed migration events, migrate-on-open, and the strictness split between `integrity::check` (grandfathers pre-hash rows) and `events --verify` (flags every empty hash).
  - **Reporting contracts**: report contradiction pairing pairs only explicit `supports` with `contradicts` (`answers` carries no polarity, matching consensus and README). `export --check` folds `counts_match` into `ok` and reports `digest_match` separately. `run analyze` report lines for safety rows include status and findings instead of only compound ids.
  - **Imports and robustness**: `parse_import_records` rejects non-object JSONL lines and non-object array/`entries` items before any write with a line/record-specific What/Why/Fix error. `calibration::score` no longer unwraps `counts`.
  - **Docs/tests**: README schema version 15; command tree adds `run analyze | execute`, `claim amend-basis`, `hypothesis weigh`, `research list`, search `--limit/--budget/--all`; paired analysis flags documented. 10 new regression tests in `rust/tests/audit_fixes.rs` (23 there, 177 total).
  - **Rejected after verification**: `events --verify` strictness on pre-hash rows (pinned by `events_verify_rejects_unhashed_rows`, ADR-131; only new writes were fixed); single top-level JSON object treated as one record (pinned convenience test); `search --json` omitting rendered text (CLI parity; `omitted` and `budget_omitted` are distinct fields); cumulative overlapping PRISMA funnel (documented contract; residual kill tests pass); diff duplicate buckets (current `diffing.rs` already preserves duplicates as arrays); `lattice::validate_ref/bare_id` `split_once` unwraps (guarded by prior validation); context render's OMITTED note slightly exceeding budget (soft cap; `tokens` reports actual estimate).
  - **Deferred**: `lattice_repo::search_filtered` scans rows in memory (ARCHITECTURE documents the in-memory scan model); ID `next_id` allocation in `record_edge`/`run_test` can leave gaps on failure (low impact, IDs remain unique); read commands migrate older schemas in place on open (now documented in ARCHITECTURE).
- **Consequences**: `cargo test` passes 177 tests (9 unit + 23 audit_fixes + 6 batch_import + 13 integration_ports + 126 parity); release binary rebuilt (SHA-256 `1b384bc1...`); all 249 bound kill tests for `r_000008`..`r_000017` re-verified with 0 stale and 0 failures; all 10 programs report 0 errors / 0 warnings with regenerated strict-clean manifests; `events --verify` passes on 363 events.
