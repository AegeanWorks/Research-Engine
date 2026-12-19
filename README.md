# Research Engine

<!-- aegean:media:start -->
<p align="center"><img src="assets/social-preview.png" alt="Research Engine preview" width="100%"></p>
<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-ASL--1.1-1c7ed6" alt="License"></a> <a href="https://github.com/AegeanWorks/AIKit"><img src="https://img.shields.io/badge/AIKit-integrated-6f42c1" alt="AIKit Integrated"></a></p>
<!-- aegean:media:end -->

A falsification-first research engine for provenance-backed claims, executable kill tests and auditable verdicts.

## ⚡ 30-Second Cold-Start Quick Reference

- **Runtime Prerequisites**: Rust 1.100+. Launch with `research-engine` (or `research-engine.cmd`); both build the release binary on first use. There is no Python runtime.
- **Canonical Regression Shield Gate**:
  ```bash
  cd rust && cargo test
  ```
- **Try it**: `research-engine demo` (synthetic, no scientific claim), then `check` and `report`.
- **Real**: see [Commands](#commands).

### 🛠️ AIKit Commands (run from the AIKit folder)
| Role | Command |
|---|---|
| Status, task and gates | `aikit status research-engine` |
| Phase 4: every gate | `aikit check research-engine` |
| Repair memory and map, then check | `aikit fix research-engine` |
| Resume an interrupted task | `aikit resume research-engine` |

`aikit` is the native CLI (`rust/prebuilt/win32-x64/aikit.exe` on Windows; add it to `PATH` or
call it by path). There is no Python harness.

## Architecture

The engine is a single Rust crate with one CLI. Its capabilities are grouped behind `run` into
six subsystems (`catalog.*`, `candidate.*`, `bridge.primitives`, `corpus.*`, `series.*` and
`audit.*`); see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## How It Works

1. **A program is a boundary.** A research program (`research`) owns its sources, questions,
   claims, hypotheses and tests. Edges may not cross programs.
2. **Sources enter once.** A source needs a title plus a year, DOI or URL; claims cite the
   registered source, never a raw URL.
3. **Empirical claims need provenance.** `kind=empirical` needs a source, exact quote and
   locator; `kind=derived` needs a basis or premises.
4. **Hypotheses are pre-registered.** `hypothesis add` records the statement, confidence and the
   observation that would refute it at the moment of registration. Comparisons cite preregistered
   plans; uncited runs read as exploratory, corrections through amendments. The report prints a
   resolved hypothesis's outcome note in full and always names the evidence recorded with
   `hypothesis outcome --evidence`, so a refutation and the study behind it stay visible.
   The registered confidence is a prior, not a verdict: `hypothesis weigh REF --confidence X
   --reason ...` records a posterior with the claims that moved it as an amendment, so the whole
   trajectory is auditable. Reweighing stays open while a hypothesis is pre-registered or
   inconclusive and freezes once an outcome decides it. A hypothesis left pre-registered after
   its question closes is reported as `HYP-002`, since the program would otherwise state an
   answer while its own falsifiable prediction reads as untested.
5. **Kill tests are executable and bound.** A test binds a command, declared inputs and the
   engine code to a claim or hypothesis; `test verify` requires two agreeing runs. Each run
   records command, code and input hashes, git commit and runtime, so stale evidence is
   detectable. Relative `--input` paths resolve against the registration working directory,
   where the command also executes; a missing file or a directory is refused, so declare each file.
6. **Verdicts are append-only and tied to evidence.** `claim verdict` records `previous -> new`,
   evidence, note, actor, time and — for `NUMERIC` — the authoritative run group it cites. A
   `NUMERIC` promotion is refused unless the claim has a test whose earliest non-replaceable
   attempt passed twice and is bound to the current code, inputs and command; `--group` pins the group.
7. **Collapse is transitive.** `claim invalidate` records the failed root and marks dependents
   `INVALIDATED`, preserving the reason in the invalidation record. `--preview-digest` binds
   the action to a `cascade preview`.
8. **Reports are generated and verifiable.** `report` and `scorecard` compute consensus,
   contradictions, gaps and audit findings. Consensus counts only explicit `supports` and
   `contradicts` stances: `answers` states a conclusion and carries no polarity, so a null answer
   is not scored as positive support. A contradiction pair is listed only for live claims
   whose assertions share a topic (at least two content words), so a support claim is not paired
   with every unrelated contradicting claim in its question. Pairs are ordered by how many content
   words they share and the inline list stops at eight, naming how many weaker pairs remain for
   `analysis contradictions`. An `## Answers` section leads with every closed question and the
   live claim recorded as its answer, so the program's conclusions appear before its detail. An
   `## Evidence gaps` section lists
   every live `UNKNOWN` claim with its owning question and the missing-evidence note recorded in
   the latest `UNKNOWN` verdict. A `## Sources` bibliography lists every registered source in year
   order with its DOI or URL and screening status, including screened-out sources, and says
   `no DOI or URL` rather than leaving a source looking citable. A source whose status is not
   `active` is labelled in the same row (`included; status: retracted`), so an expression of
   concern or a retraction is visible beside the citation. Each question row then names the
   source behind an empirical quote (`s_000010 quote at Results`), so a claim can be traced to the
   bibliography in the same document. The `## Source screening` section prints a cumulative
   PRISMA flow (`identified`, `screened`, `excluded`, `included`) before the current-state bucket
   table, so `identified` stays the total registered corpus once sources move states. A resolved
   hypothesis whose `--note` was left empty shows its latest verdict evidence on the outcome-note
   line instead of a bare `-`. The kill-test table marks a latest run `stale` when its
   command, code or input fingerprint no longer matches the test's current binding, so a PASS is
   never shown for evidence that a code change has invalidated. `report --out` writes a manifest
   with content and record digests;
   `--check` and `--strict` prove it; `export --check` proves a snapshot. Every verification
   command exits `1` when it reports drift or an incomplete check (`check` with error findings,
   `report --check` when unclean, `export --check` when not intact, `events --verify` on a broken
   hash chain, `test verify` unless verification completes) and `0` when clean, so a pipeline can
   gate on it. A read or verification command given a `--db` path that does not exist fails with
   `no database at PATH` instead of creating an empty one, so a mistyped path cannot report a
   clean graph that was never there; authoring commands may still create the database.
   No number is hand-written; verdict-less programs are refused.
9. **Sources can be retired.** `source status` notes concern; `source retract`
   retires every claim citing that work, twins included, and cascades.
10. **Missing evidence is explicit.** `claim verdict --status UNKNOWN` records what is missing,
    carries no weight, never promotes and never cascades.
11. **Budgeted views.** `outline`, `brief` and `claim context` report omitted lines.
    `claim list --question REF` and `claim list --source REF` list exactly the claims linked
    to one question or citing one source, so either relation can be inspected without
    regenerating the report or filtering JSON by hand.
12. **Duplicates merge; refinements revise.** `claim merge` repoints edges and bound tests to
    the survivor and records duplicates as RETRACTED, refusing a merge whose duplicate holds the
    opposite stance on a shared question (a claim cannot contradict itself). `claim revise`
    supersedes the old claim, moves its edges to the new head, and starts untested; old verdicts
    stay visible. Inventory counts live heads only and reports superseded revisions as
    `claim_history`; the live-claim rules (`EVID-001`, `EVID-002`, `EVID-007`, `EVID-012`,
    `GAP-002`, `EVID-014`) ignore superseded and retracted rows, so revise-then-rebind and merge
    both leave a clean graph. A basis names claims by id, so revising a cited claim strands that
    citation: `claim amend-basis REF --basis ... --reason ...` repairs the reasoning text as an
    amendment without superseding the claim, which keeps the assertion, quote and verdict intact
    and avoids cascading revisions through every claim that cites it.
13. **A test must be able to fail.** `test add --control CMD` declares a reproducibly-failing
    negative control. A verified test without a control warns (`EVID-008`); a control that
    never fails errors (`EVID-009`). `test amend --control CMD --input PATH --claim REF`
    declares or replaces the control, rebinds inputs, or moves the target to a revision head;
    a control or input change makes the old runs stale, so re-run `test verify`. Moving the
    target is refused when it would leave the previous claim with no bound test at all,
    unless `--force` is passed; revise-then-rebind stays allowed because the superseded claim
    is expected to lose its test. Integrity
    judges controls against the current binding, not a superseded one, and a revision that
    reuses its evidence quote is not reported as a duplicate quote (`EVID-010`). `test list`
    prefixes each test with `fresh`, `stale` or `never` and a `verified N of M` header, so the
    tests needing re-verification after a code change are visible without reading every run.
    `test show` names which binding component a stale latest run no longer matches (engine
    code, command or declared inputs), and the stale-run warning in `check` names it too, so a
    rebuild is distinguishable from changed evidence without reading the run history.
    When a shared input changes and invalidates many bindings at once, `test verify-all
    [--research REF] [--stale]` re-verifies every affected test in one pass, reports each
    failure and exits `1` unless every attempted test completes. `test verify --json` returns
    `expected_exit` and each run's `exit_code`, `duration_ms`, bounded `output_tail` and hashes,
    so a failing command is diagnosable without opening the database.
14. **Sources are screened.** `source screen` moves a source through the lifecycle;
    `excluded` and `screened_out` require a reason from the closed exclusion taxonomy, while
    other states keep an optional free-text inclusion rationale. `source prisma` returns the
    current-state buckets, a cumulative `funnel` (`identified`, `screened`, `excluded`, `included`),
    exclusion reasons and the included fraction, and citing an excluded source warns (`SCREEN-001`).
15. **Measurements are recorded, not retyped.** `observation add` stores each value in a named
   group with instrument, rater, protocol and unit. Incomparable groups need
   `--allow-incomparable`; `--provenance-class self_reported` quarantines a system number.
   `observation void` retires one with a reason (`OBS-001`..`OBS-004` warn). A statistic that
   cannot be estimated is `null`, never a sentinel zero: `analysis stats` reports `cohens_d`,
   `sd`, Welch, bootstrap and regression results as `null` with a warning when a group has fewer
   than two values, no pooled spread, too few pairs or zero variance, so an unmeasurable result
   cannot read as "no effect" or "no difference". `analysis paired` requires one baseline and one
   treatment observation per matched calendar day (`at` date) and runs an exact sign-flip test on
   the paired differences (fixed-seed Monte Carlo with +1 smoothing above 20 nonzero differences),
   adding exact McNemar and Wilson 95% intervals when every value is 0/1. Like `analysis stats`, it
   refuses incomparable or self-reported groups unless `--allow-incomparable` or
   `--allow-self-reported` is passed, and reports the `comparability` block and warnings.
16. **Material state changes are logged.** Revisions, merges, hypothesis amendments, question
    close/reopen, test amendments, analysis plans, report writes and migrations append to a
    hash-chained log with an actor and timestamp; `events --verify` checks continuity and rejects
    unhashed rows. Registration and screening carry their own timestamps in their rows, and
    verdicts and runs are append-only tables.
17. **Discovery is lexical and bounded.** `search` ranks records by exact phrase then matched
    terms and packs text to `--budget`; source hits cover title, abstract, venue, tags and the
    identifiers. `source duplicates` groups normalized DOI/title matches and `DUP-002` warns on
    a hard duplicate. `source add` refuses a DOI that is already registered in the program
    (case and resolver prefix normalized) and fills missing metadata when a reused row is
    imported with richer fields; a retracted duplicate row stops counting as a live duplicate.
    `claim history` returns the revision chain oldest first; verdicts stay in the append-only
    verdict history via `claim show` and the `verdict` table.
18. **Confidence is scored, not just stored.** `analysis calibration` computes Brier, log loss,
    reliability bins, coverage and a baseline skill score from preregistered confidence and
    recorded outcomes; a small resolved set is labelled descriptive.

## Verdict Vocabulary

| Status | Meaning | Requirements |
|---|---|---|
| `UNVERIFIED` | Recorded, not yet adjudicated | provenance rules for its kind |
| `PROVEN` | An argument establishes it | kill test + evidence-backed verdict |
| `UNKNOWN` | The evidence does not exist | evidence naming what is missing; zero consensus weight |
| `NUMERIC` | A reproducible measurement establishes it | kill test + evidence + a test that passed twice with identical output, bound to the current code, inputs and command; the verdict cites that run group |
| `FALSIFIED` | Evidence contradicts it | evidence-backed verdict |
| `RETRACTED` | The author withdraws it, or its only source was retracted | evidence-backed verdict |
| `INVALIDATED` | A premise collapsed; this claim was not independently re-established | cascade record |

`PROVEN` means "the evidence path is recorded and the kill test is named"; it is not a
machine-checked formal proof. The engine's job is to keep the record honest, not to replace the
researcher's judgment.

## Commands

The canonical and only runtime is the Rust binary (`research-engine`). Every capability below is
implemented in `rust/src`; there is no Python entry point. The command tree is authoritative via
`research-engine --help` and `research-engine <command> --help`.

```text
research-engine [--db PATH] [--json] init | demo | check | inventory | report | scorecard | outline | brief | events | diff | export
research-engine [--db PATH] [--json] search QUERY [--research REF] [--kind KIND]... [--limit N] [--budget N] [--all]
research-engine [--db PATH] research add | list | show
research-engine [--db PATH] question add | list | close | reopen
research-engine [--db PATH] source add | import | list | show | status | screen | retract | prisma | duplicates
research-engine [--db PATH] protocol add | list | amend
research-engine [--db PATH] observation add | list | void | import-csv
research-engine [--db PATH] claim add | list | show | revise | amend-basis | merge | link | link-question | unlink-question | verdict | history | context | invalidate
research-engine [--db PATH] hypothesis add | list | card | amend | weigh | outcome
research-engine [--db PATH] test add | list | show | run | verify | verify-all | amend | runs | attempts
research-engine [--db PATH] cascade preview
research-engine [--db PATH] analysis stats | stats-all | paired | trend | calibration | contradictions | matrix | keystone | expose | correlation | plan
research-engine [--db PATH] run analyze | execute
research-engine [--db PATH] db integrity | backup
research-engine [--db PATH] ai sweep | extract | idea | propose-test | draft | artifacts
research-engine [--db PATH] experiment ...
```

Batch-import sources from a JSONL file (one object per line: title, authors, year, doi, url, kind; optional arxiv, venue, abstract, tags, study_type are stored) with "source import REF --file sources.jsonl --checkpoint import.checkpoint.jsonl". The same command also accepts an article-writer `article-citations/1` seed JSON (`{schema, kind, article, manifest, entries: [...]}`): `type` maps to `kind` (article/inproceedings -> paper, book -> book, thesis/techreport -> report, preprint -> preprint, dataset -> dataset, online -> web) and `pmid` is kept as a `pmid:<id>` tag. The import runs in one process, matches works by normalized DOI or normalized title (falling back to title when only one side carries a DOI or year) so the same paper from two providers is reused rather than duplicated, fills missing metadata on reused rows, and appends every completed record to the checkpoint (synced per record) so a killed run resumes by skipping finished keys; "--dry-run" reports the plan without writing and runs the same field validation as a real import. A malformed JSON line rejects the whole file before any write; records that fail validation are listed in the summary (text and JSON), leave valid records committed, and exit 1. `source add` accepts the same optional `--arxiv`, `--venue`, `--abstract`, `--tags` and `--study-type` flags.

Back up a database only with "db backup PATH" (SQLite VACUUM INTO, WAL-safe). Never copy research.db / -wal / -shm files by hand: a copy missing the WAL can open as a malformed database even though the live database is healthy.
The unified `run` entry point carries the engine's important capabilities:

```text
research-engine run analyze --input FILE
research-engine run execute <capability> --input '{...}'
```

`run execute` capabilities are grouped into six subsystems: `catalog.*` (literature identity),
`candidate.*` (design rules, screening, safety), `bridge.primitives` (Gaussian/fluid primitives),
`corpus.*` (bibliography parsing and duplicate-source detection), `series.*` (numeric summaries,
histograms, box plots and terminal charts) and `audit.*` (exact-decimal GRIM/GRIMMER,
rounding-aware statcheck, context classification and duplicate numeric-block detection; GRIMMER
assumes a GRIM-consistent mean, so run `audit.grim` first). See
[rust/README.md](rust/README.md) for the full capability vocabulary.

## Integrity Gate

`research-engine check` audits:

- empirical claims missing a source, quote or locator (`PROV-001`);
- sources with no year, DOI or URL (`PROV-002`);
- promoted claims without a kill test or evidence-backed verdict (`EVID-001`);
- numeric claims without a two-run agreeing test (`EVID-002`);
- numeric claims whose verified run no longer matches the current engine code, inputs or command (`EVID-005`);
- one missing evidence volume shared by 3 or more stale claims (`EVID-011`);
- numeric claims citing a non-authoritative verdict group (`EVID-006`);
- failed/invalidated claims without verdict evidence (`EVID-003`);
- hypothesis outcomes without verdict evidence (`EVID-004`);
- a hypothesis still pre-registered although its question is closed (`HYP-002`, warning);
- a live claim still UNVERIFIED although a bound test produces current verified evidence
  (`EVID-013`, warning — the evidence step finished and the verdict never followed);
- a basis naming a claim that was superseded, retracted or invalidated (`EVID-014`, warning —
  the reasoning text points at retired evidence);
- an absence claim whose question gained a source after the abstention was recorded
  (`GAP-006`, warning — a dated "no study reports X" needs rechecking when the corpus grows);
- claims citing a retracted source (`PROV-003`) or one under concern (`PROV-004`, warning);
- an assertion whose causal wording (proves, causes, drives, demonstrates, therefore) never
  appears in its own quote (`PROV-005`, warning — a bounded heuristic, not a fidelity proof);
- dependency cycles (`GRAPH-001`), dangling edges (`GRAPH-002`), self edges (`GRAPH-003`),
  support cycles (`GRAPH-004`, warning);
- cross-program edges (`SCOPE-001`);
- dependents left standing after a failed premise (`CASCADE-001`);
- outcome timestamps before registration (`PRE-001`);
- evidence gaps (`GAP-001`, `GAP-002`), a closed question with no live answering claim
  (`GAP-003`, warning: a retracted or superseded answer does not count), an answer that predates
  its counter-evidence (`GAP-004`, warning), a closed conclusion whose promoted evidence all
  comes from one source (`GAP-005`, warning), duplicate claim text (`DUP-001`, live only), empty
  programs (`EMPTY-001`);
- duplicate source identity among non-retracted rows (`DUP-002`, warning);
- a verified test without a negative control (`EVID-008`, warning) or whose control never failed (`EVID-009`, error);
- a promoted claim whose bound test no longer reproduces — all runs stale after a rebuild, or never run (`EVID-012`, warning; the message names the changed binding component);
- a live quote restating a question, duplicating another quote, or empty (`EVID-010`, warning);
- observations with missing or stale statistics (`OBS-001`, warning);
- observations with no instrument, rater or protocol (`OBS-002`, warning);
- observations not classified as independent or self-reported (`OBS-003`, warning), and self-reported observations quarantined from independent comparisons (`OBS-004`, warning);
- a live claim citing a source that screening never included, whether screened out or still only identified (`SCREEN-001`, warning);
- a test bound to a retired (`TEST-001`, warning) or superseded (`REV-002`, warning) claim, or a dependent pointing at a superseded claim (`REV-001`, warning);
- a dangling or self-referential revision link (`revision_of` / `superseded_by`, `REV-003`, error);
- a test created after another test on the same claim failed (`TEST-002`, warning);
- an UNKNOWN claim with no recorded reason (`EVID-007`, warning).
- AI provenance: an unresolvable AI citation (`AI-001`), an AI-origin claim proven without a twice-passing test (`AI-002`), an AI test off its fixed template (`AI-003`).
- a broken event hash chain (`LEDGER-001`);
- a corrupt schema ledger (`SCHEMA-001`).

Warnings are research hygiene; errors block a trustworthy report.

## Data Model

One SQLite file (default `research.db`), schema version 15. Tables: `research`, `source`,
`question`, `claim`, `edge`, `hypothesis`, `killtest`, `test_run`, `test_attempt`, `verdict`,
`invalidation`, `observation`, `protocol`, `ai_artifact`, `event`, `analysis_plan`,
`amendment`, `experiment_intervention`, `experiment_metric_definition`, `experiment_metric`,
`experiment_event`, `domain_pack`, `migration_run`. `source`
adds paper metadata (`arxiv`, `venue`, `abstract`, `tags`, `study_type`); `claim`
carries `revision_of`, `superseded_by`, `revision_reason`; revisions are new rows.
`migration_run` deduplicates a source snapshot by SHA-256.
`observation` carries its instrument, rater and protocol. `event` carries `seq`, `root_id`,
`parent_id`, `prev_hash`, `event_hash`.
Verdicts, runs, events, observations and amendments are append-only. See
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Non-Negotiables

- No empirical claim without a source, exact quote and locator.
- No promotion without a named kill test and an evidence path.
- No NUMERIC verdict without two agreeing runs; a single run is recorded as evidence, not proof.
- The earliest non-replaceable attempt is authoritative; a later pass cannot displace an earlier
  subject failure. A promotion cites a current verified run group and current code, inputs and
  command; stale evidence is an error, not a pass.
- Retracting a source retires its claims across twin rows; a live claim citing one is an error.
- A committed report is only valid alongside its manifest, and `report --check` must stay clean.
- Negative results are kept; corrections are new verdicts.
- A revision starts untested; verdicts are not inherited.
- A failed claim is revived only by a revision.
- A superseded claim accepts no new verdict, measurement, test, edge or premise.
- A comparison across different protocols, instruments or units is refused unless explicitly
  allowed.
- A self-reported measurement is listed separately and needs a caveat to compare.
- A failed premise invalidates its dependents; a report with `CASCADE-001` is not trustworthy.
- Reports and scorecards are generated from the graph.
- The engine has no undeclared inputs and makes no network calls.

## What's Inside

```text
research-engine/
├── .aikit/             <- project memory: ledger, decisions, guidelines
├── .gitattributes      <- LF line endings for tracked text
├── .github/            <- Dependabot dependency configuration
├── .gitignore
├── ASSETS.md           <- data and asset manifest
├── COMMERCIAL.md
├── LICENSE             <- Aegean Science License 1.1 (ASL-1.1)
├── LICENSES/
├── REUSE.toml
├── README.md
├── assets/             <- logo and social preview images
├── docs/               <- architecture and mechanics
├── rust/               <- the complete Rust engine (single crate, single CLI)
├── research-engine     <- canonical Rust runtime launcher (POSIX)
└── research-engine.cmd <- canonical Rust runtime launcher (Windows)
```

## Rust implementation

`rust/` is the canonical implementation of every command: schema and migrations, integrity,
provenance, verdicts, cascade, screening, analysis, statistics, AI artifacts, the lattice catalog
and the six engine subsystems. The Python runtime was removed under
ADR-064; the binary writes the current schema-15 graph and takes the same global `--db`/`--json`
flags, before or after the subcommand (`check --json` works like `--json check`). A failing command
under `--json` prints `{"ok": false, "error": {"what", "why", "fix"}}` on stdout and exits 1. Build with
`cd rust && cargo build`, test with `cargo test`. See
[rust/README.md](rust/README.md).

## Deliberate Limits

- **No literature crawling.** Sources are registered explicitly.
- **Single writer.** One researcher or agent at a time.
- **Consensus is a display heuristic, not a posterior; only explicit supports/contradicts count and UNKNOWN contributes zero.**
- **Search is lexical.** Exact phrase first, then matched terms.
- **Calibration is descriptive.** Small resolved sets read descriptive.
- **Discovery is advisory; only `claim link` records a relation.**
- **Statistics describe recorded numbers; independence is assumed.**
- **Rank tests are exact for untied small samples, tie-corrected otherwise.**
- **`--holm` adds a display-only cross-claim Holm table.**
- **A control proves falsifiability, not correctness.**
- **Screening is local; correctness is not verified.**
- **Views are summaries.** Omitted lines are counted; never an empty view.
- **Judgment stays in the loop.** Tests never auto-promote.
- **Undeclared inputs are invisible.** Only declared `--input` paths are bound.

<!-- aegean:brand-assets:start -->
## 🎨 Brand Assets

> **AI-Generated Brand Artwork.** The banner and logo are **AI-generated brand assets**. They are illustrative and may not literally depict every feature or the full project scope.
<!-- aegean:brand-assets:end -->

## 📜 License

Free for non-commercial research and teaching under the Aegean Science License 1.1 (ASL-1.1); see [LICENSE](LICENSE). It allows publication, reproducibility sharing, text/data mining and non-commercial ML training. Commercial or industry-sponsored use needs the Aegean Commercial License 1.0 (ACL-1.0); see [COMMERCIAL.md](COMMERCIAL.md).
