# Research Engine — Rust implementation

This crate is the complete Research Engine. The Python runtime and its parity scripts were
removed under ADR-064; every command and capability is implemented here. The engine writes a
schema-15 SQLite graph and exposes one CLI.

## Build and test

The crate pins the GNU toolchain because this workspace has no MSVC linker:

```bash
cd rust
cargo build
cargo test
```

`rust-toolchain.toml` and `.cargo/config.toml` select `stable-x86_64-pc-windows-gnu` and `gcc`;
`Cargo.lock` pins every dependency. Declared dependencies: `rusqlite` (bundled SQLite), `clap`,
`chrono`, `libm`, `serde_json`, `regex`, `sha1`, `sha2`, `unicode-normalization` (NFKD title folding).

Run the binary through the project launchers (`research-engine` / `research-engine.cmd`) or
directly:

```bash
target/x86_64-pc-windows-gnu/debug/research-engine.exe --db research.db init
target/x86_64-pc-windows-gnu/debug/research-engine.exe --db research.db demo
target/x86_64-pc-windows-gnu/debug/research-engine.exe --db research.db check
```

`--json` is a global flag and works before or after the subcommand. When a command fails, `--json`
prints `{"ok": false, "error": {"what", "why", "fix"}}` on stdout and exits 1 instead of writing
plain text to stderr.

## Command surface

The lifecycle is one CLI: `research`, `question`, `source` (including `prisma` and `duplicates`),
`protocol`, `observation`, `claim` (including `revise` and `merge`), `hypothesis` (including `card`
and `amend`), `test`, `cascade`, `analysis` (including `plan`, `paired` and `stats-all`), `db`, `events`,
`diff`, `scorecard`, `ai`, `experiment`, `search`, `report`, `outline`, `brief`, `export`, `init`,
`demo`, `check` and `inventory`.

`run` is the unified capability surface:

```bash
research-engine run analyze --input graph.json
research-engine run execute <capability> --input '{"text": "..."}'
```

### `run execute` capabilities

`CAPABILITIES` in `src/engine.rs` is the closed vocabulary:

| Subsystem | Capabilities | Source |
|---|---|---|
| `catalog` | `catalog.normalize`, `catalog.study-type`, `catalog.paper-id`, `catalog.normalize-doi`, `catalog.normalize-title` | `lattice.rs`, `runtime_sources.rs` |
| `candidate` | `candidate.rules`, `candidate.screen`, `candidate.noael-hed` | `engine_rules.rs`, `engine_screen.rs`, `engine_safety.rs` |
| `bridge` | `bridge.primitives` | `engine_bridge.rs` |
| `corpus` | `corpus.citations`, `corpus.duplicates` | `engine_corpus.rs`, `runtime_sources.rs` |
| `series` | `series.summary`, `series.histogram`, `series.boxplot`, `series.sparkline`, `series.bars` | `series.rs` |
| `audit` | `audit.grim`, `audit.grim-percentage`, `audit.grimmer`, `audit.statcheck`, `audit.context`, `audit.duplicates` | `forensics.rs` |

Inputs are validated. `catalog.normalize`, `catalog.normalize-doi` (accepts `text` or `doi`),
`catalog.normalize-title` (accepts `text` or `title`) and `corpus.citations` require a non-empty
text input; `catalog.study-type` normalizes `study_type`/`text` and classifies a paper from
`title`/`abstract` when no label is given; `corpus.duplicates` accepts `sources`, `records` or
`items`; `candidate.screen` requires a `compounds` array; `candidate.noael-hed` requires numeric
`noael`. `series.*` accepts `values` (number array), `text` (numbers/lines, optional `field`
1-indexed and `delimiter`) or `chunks` (string array); `series.summary` takes optional
`percentiles`, `series.histogram` takes `bins`, `width`, `ascii_only`, and the chart capabilities
take `width`/`ascii_only`. `audit.grim` takes `mean`, `n`, optional `granularity`/`n_explicit`;
`audit.grim-percentage` takes `percentage`; `audit.grimmer` takes `mean`, `sd`, `n`;
`audit.statcheck` takes `stat_type`, `stat`, `p`, `df1`, optional `df2`/`p_operator`/
`one_tailed_allowed`; `audit.context` takes `table_caption`, `surrounding_text`, optional
`paper_text`; `audit.duplicates` takes a `tables` array of `{table_id, source_file, headers, rows}`.
Missing or empty fields return a What/Why/Fix error instead of an empty success.

## Subsystem layout

- `core.rs`, `db.rs` — schema, migrations, transactions and the shared graph.
- `integrity.rs` — the `check` audit and its finding codes.
- `analysis.rs`, `stats.rs`, `calibration.rs`, `cascade.rs`, `discovery.rs`, `search.rs`,
  `synthesis.rs`, `killtest.rs` — the research mechanics.
- `runtime_claims.rs`, `runtime_hypotheses.rs`, `runtime_plans.rs`, `runtime_screening.rs`,
  `runtime_sources.rs`, `runtime_analysis.rs` — the consolidated runtime behaviours formerly in
  `engine/`.
- `lattice*.rs`, `screening.rs` — the literature catalog, parsers, discovery providers and
  PRISMA screening flow.
- `engine_*.rs`, `series.rs`, `forensics.rs` — the six capability subsystems behind `run`.
- `ai.rs`, `experiments.rs`, `studio_*.rs` — AI provenance, N1 experiments and studio adapters.

## Verification

`cargo test` builds fresh graphs and checks provenance refusal, append-only verdicts, a verifiable
event ledger, integrity findings and cross-subsystem behaviour. The integration suites in
`tests/parity.rs`, `tests/batch_import.rs`, `tests/integration_ports.rs` and `tests/audit_fixes.rs`
also pin the event hash, the schema version, the article-citations seed import, the series/chart
golden output, forensic numeric detectors, paired statistics, windowed analysis bindings, AI ingest
atomicity, the Studio web/MCP walk and screening routes, and snapshot escaping. The gate runs
`cd rust && cargo test`.
