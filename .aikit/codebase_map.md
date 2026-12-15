# Codebase Map & Symbol Catalog 🗺️

> **AUTO-GENERATED & VERIFIED BY `aikit update-kb`**
> This document catalogues source modules, types, and exported functions. See Map Coverage for any stack it does not index.

---

## 📊 Codebase Metrics
- **Total Python Modules**: `9`
- **Total Rust Modules**: `54`
- **Total Python Classes**: `1`
- **Total Python Top-Level Functions**: `46`
- **Total Python Class Methods**: `1`
- **Total Python Source Lines**: `1586`
- **Total Rust Types**: `21`
- **Total Rust Public Functions**: `288`
- **Total Rust Source Lines**: `16716`

## 🧭 Map Coverage
- **Indexed**: python (`9` module(s)), rust (`54` module(s))
- **Not indexed by this map**: rust test sources (`2` file(s) under `tests/`, skipped by design)

---

## 📦 Modules & Exported Symbols

### [`docs/obezite-integration/import_sources.py`](docs/obezite-integration/import_sources.py)
> *Import obezite kayitlar into research-engine as sources. v2 parser.*

**Size**: `203` lines

**Functions:**
- `def field_bold(text, label)`
- `def field_loose(text, label)`
- `def field(text, label)`
- `def clean(s)`
- `def one_record(text, fname, suffix, part)`
- `def parse_file(fname)`
- `def norm_title(t)`
- `def key_of(r)`
- `def main()`

---

### [`docs/obezite-integration/link_questions.py`](docs/obezite-integration/link_questions.py)
> *Link obezite defter claims to questions via Bagli S-codes.*

**Size**: `63` lines

**Functions:**
- `def clean(s)`

---

### [`research/endogenous-fructose/check_evidence.py`](research/endogenous-fructose/check_evidence.py)
> *Offline provenance kill test for the endogenous-fructose program.*

**Size**: `216` lines

**Functions:**
- `def normalize(value)`
- `def is_year(quantity)` - *A four-digit 19xx/20xx token is a publication year, not a measurement.*
- `def quantities_in(text)` - *Numeric tokens in an assertion, with thousands separators removed.*
- `def abstract_quantities(abstract)`
- `def load_fixture(path)`
- `def load_rows(db)`
- `def validate(claims, sources, fixture)`
- `def run_negative_control(claims, sources, fixture)`
- `def main()`

---

### [`research/endogenous-fructose/fetch_evidence.py`](research/endogenous-fructose/fetch_evidence.py)
> *Fetch the evidence fixture for the endogenous-fructose research program.*

**Size**: `158` lines

**Functions:**
- `def plain_text(value)`
- `def request_json(url)`
- `def batch_fetch(dois)`
- `def single_fetch(doi)`
- `def build_entry(record, requested_doi)`
- `def main()`

---

### [`research/tr-mevzuat-2026/check_kanun.py`](research/tr-mevzuat-2026/check_kanun.py)
> *Offline evidence gate for the tr-mevzuat-2026 research program.*

**Size**: `215` lines

**Functions:**
- `def emit(payload)`
- `def mode_tariff(negative)`
- `def mode_thresholds(negative)`
- `def load_cached_laws()`
- `def mode_audit(negative)`
- `def mode_impact(negative)`
- `def main()`

---

### [`research/tr-mevzuat-2026/import_data_rest.py`](research/tr-mevzuat-2026/import_data_rest.py)
> *Import the remaining Kanun Doktoru pilot data into tr-mevzuat-2026.*

**Size**: `293` lines

**Functions:**
- `def exe_path()`
- `def run_re(*args)`
- `def find_id(obj)`
- `def log(step, *detail)`
- `def sha256_of(path)`
- `def main()`

---

### [`research/tr-mevzuat-2026/import_kanun.py`](research/tr-mevzuat-2026/import_kanun.py)
> *Import the Kanun Doktoru pilot into a tr-mevzuat-2026 research program.*

**Size**: `376` lines

**Functions:**
- `def exe_path()`
- `def run_re(*args)`
- `def find_id(obj)`
- `def find_row(obj, key, wanted)`
- `def log(step, detail)`
- `def rel(path)`
- `def main()`

---

### [`tests/__init__.py`](tests/__init__.py)
> *Regression shield for the research engine.*

**Size**: `1` lines

---

### [`tests/test_projects_scan.py`](tests/test_projects_scan.py)
> *Every directory under projects/ is named in the project scan.*

**Size**: `61` lines

**Classes:**
- `class ProjectsScanCoverageTests`
  - Method `.test_every_top_level_and_archived_project_is_listed()`

**Functions:**
- `def projects_dir()`

---

## 🦀 Rust Modules

### `rust/build.rs` (75 lines)
> Embed the engine's source digest at compile time so `provenance::code_sha256()`

### `rust/src/ai.rs` (351 lines)
> AI provenance adapter: notarize model I/O, ingest UNVERIFIED claims, propose template tests.
- **Functions**: `matches_template`, `get_artifact`, `list_artifacts`, `record`, `ingest_claim`, `ingest_hypothesis`, `propose_test`, `render_draft`

### `rust/src/analysis.rs` (299 lines)
> Graph-backed analysis commands: `analysis stats` and `analysis trend`.
- **Functions**: `claim_statistics`, `claim_trend`

### `rust/src/bundle.rs` (242 lines)
> Deterministic JSONL export and the content/record digests used by manifests.
- **Functions**: `export_records`, `evidence_records`, `content_records`, `graph_sha256`, `content_sha256`, `export_digest`, `export_jsonl`, `verify_export`

### `rust/src/calibration.rs` (130 lines)
> Hypothesis calibration scorecard (engine/calibration.py::summary).
- **Functions**: `score`, `summary`

### `rust/src/cascade.rs` (247 lines)
> Transitive invalidation and source retraction: G-004 and G-005.
- **Functions**: `dependents`, `preview`, `invalidate`, `retract_source`

### `rust/src/cli.rs` (1563 lines)
> Command-line surface, mirroring `engine/cli.py` argparse definitions.
- **Types**: `Cli`, `Commands`, `ResearchAction`, `QuestionAction`, `SourceAction`, `ClaimAction`, `HypothesisAction`, `TestAction`, `AnalysisAction`, `RunAction`, `AiAction`, `ExperimentAction`, `ProtocolAction`, `ObservationAction`, `CascadeAction`, `DbAction`, `Output`
- **Functions**: `exit_code`, `run`

### `rust/src/context.rs` (207 lines)
> Token-budgeted graph views, ported from `engine/context.py`.
- **Functions**: `prisma_flow`, `findings_for_research`, `outline`, `brief`, `claim_context`

### `rust/src/core.rs` (827 lines)
> Core lifecycle graph: programs, sources, questions, claims, hypotheses and edges.
- **Functions**: `get_research`, `get_source`, `get_claim`, `get_question`, `get_hypothesis`, `add_research`, `list_researches`, `research_counts`, `add_source`, `import_sources`, `list_sources`, `set_source_status`, `set_screening`, `add_question`, `list_questions`, `close_question`, `reopen_question`, `record_edge`, `add_claim`, `add_claim_in`, `list_claims`, `set_verdict`, `set_verdict_inner`, `add_hypothesis`, `list_hypotheses`, `record_outcome`, `record_event`, `verify_events`

### `rust/src/db.rs` (343 lines)
> SQLite connection, schema versioning and atomic transactions.
- **Types**: `RowExt`
- **Functions**: `utc_now`, `open`, `initialize`, `next_id`

### `rust/src/diffing.rs` (126 lines)
> Snapshot comparison (engine/diffing.py).
- **Functions**: `load_jsonl`, `diff_records`, `diff_files`, `render`

### `rust/src/discovery.rs` (325 lines)
> Discovery and ranking over the graph (engine/analysis.py).
- **Functions**: `contradictions`, `unlinked_contradictions`, `evidence_matrix`, `keystone_claims`, `expose`, `group_correlations`

### `rust/src/engine.rs` (155 lines)
> Cohesive research-engine facade.
- **Functions**: `analyze`, `execute`, `render_report`

### `rust/src/engine_bridge.rs` (63 lines)
> Fluid-universe Gaussian bridge primitives (domains/fluid_universe/theory/gaussian_bridge.py).
- **Functions**: `diffusivity`, `horizon`, `pinney_coeffs`, `pinney_path`

### `rust/src/engine_corpus.rs` (124 lines)
> Obezite domain pack: citation extraction and claim-row de-duplication.
- **Functions**: `atiflar`, `parse_claims`, `find_duplicates`, `deduplicate`

### `rust/src/engine_rules.rs` (158 lines)
> PNN CNS design-property rules (domains/pnn/rules.py).
- **Functions**: `evaluate`, `weight`

### `rust/src/engine_safety.rs` (242 lines)
> PNN IND-enabling safety assessment (domains/pnn/safety.py).
- **Functions**: `noael_hed`, `assess`, `render_report`

### `rust/src/engine_screen.rs` (165 lines)
> Tiering and ranking for the PNN Phase 2 property screen
- **Functions**: `weighted_score`, `tier`, `screen_compounds`, `summarize`, `evaluate_compound`

### `rust/src/error.rs` (68 lines)
> Engine errors carry a What/Why/Fix triad so CLI failures stay actionable.
- **Types**: `EngineError`
- **Functions**: `new`, `not_found`

### `rust/src/experiments.rs` (449 lines)
> N1 experiment records and baseline-vs-intervention analysis.
- **Functions**: `add_intervention`, `add_metric_definition`, `add_metric`, `add_event`, `list_rows`, `list_metrics`, `calculate_trend`, `bootstrap_ci`, `analyze_baseline_vs_intervention`, `correlation_matrix`, `analyze_multiple_metrics`

### `rust/src/integrity.rs` (938 lines)
> Graph integrity checks, ported from `engine/integrity.py`.
- **Functions**: `check`, `cited_claim_ids`, `has_errors`, `render_markdown`

### `rust/src/killtest.rs` (591 lines)
> Executable kill tests: two agreeing runs, bound to code, inputs and command.
- **Functions**: `get_test`, `list_tests`, `add_test`, `amend_test`, `binding`, `capture`, `run_test`, `verify_all`, `current_verified_groups`, `binding_drift`, `drift_phrase`, `authoritative_group`, `claim_groups`, `numeric_gate`, `list_runs`, `list_attempts`, `is_replaceable`

### `rust/src/lattice.rs` (522 lines)
> Lattice adapter value rules and bibliography parsers (pure, no repository state).
- **Functions**: `normalize_text`, `normalize_tags`, `derive_tags`, `normalize_study_type`, `infer_study_type`, `paper_id`, `next_id`, `validate_stance`, `parse_confidence`, `validate_edge_kind`, `validate_locator`, `entity_type`, `validate_ref`, `bare_id`, `estimate_tokens`, `parse_bibtex`, `parse_ris`, `parse_csv`, `parse_csl_json`

### `rust/src/lattice_checks.rs` (130 lines)
> Lattice integrity gate (adapters/lattice/checks.py).
- **Functions**: `run_checks`

### `rust/src/lattice_discovery.rs` (199 lines)
> Lattice literature discovery: offline corpus provider and provider helpers.
- **Functions**: `seed_corpus`, `validate_search_args`, `offline_search`, `dedupe`, `discover`, `format_crossref_authors`, `extract_crossref_year`, `reconstruct_inverted_abstract`, `provider_names`

### `rust/src/lattice_providers.rs` (217 lines)
> Network-backed lattice literature providers: URL construction and response parsing.
- **Functions**: `query_url`, `parse_arxiv`, `parse_crossref`, `parse_openalex`, `parse_europepmc`, `parse`, `as_json`

### `rust/src/lattice_query.rs` (537 lines)
> Lattice contradiction detection and token-budgeted context views.
- **Functions**: `detect_contradictions`, `rank_influential_entities`, `outline`, `compact_search`, `compact_related`, `compact_subgraph`, `build_context_pack`

### `rust/src/lattice_repo.rs` (518 lines)
> Lattice knowledge-graph repository: papers, claims, questions, typed edges.
- **Functions**: `open`, `resolve_ref`, `summary_public`, `add_paper`, `add_claim`, `add_question`, `add_edge`, `search_literature`, `set_question_status`, `get_paper`, `get_claim`, `get_question`, `neighbors`, `get`, `search`, `stats`

### `rust/src/lattice_snapshots.rs` (226 lines)
> Portable lattice graph snapshots: JSONL, BibTeX, GraphML and Cytoscape data.
- **Functions**: `collect_records`, `export_jsonl_string`, `export_snapshot`, `format_bibtex`, `cytoscape_data`, `graphml_string`

### `rust/src/lib.rs` (59 lines)
> Research Engine: provenance-backed claims, pre-registered hypotheses, executable kill tests.

### `rust/src/main.rs` (26 lines)

### `rust/src/manifest.rs` (146 lines)
> Generated-report manifests and drift detection (engine/manifest.py).
- **Functions**: `license_block`, `manifest_path`, `build_manifest`, `write_report`, `check_report`

### `rust/src/markdown.rs` (88 lines)
> Markdown-safe rendering and the shared four-character token estimate.
- **Functions**: `sanitize`, `cell`, `bullet`, `code`, `estimate_tokens`, `pack`

### `rust/src/meta.rs` (263 lines)
> Quantitative meta-analysis (adapters/lattice/meta.py).
- **Functions**: `study_from_ci`, `study_from_groups`, `compute_meta_analysis`, `render_forest_ascii`

### `rust/src/observations.rs` (331 lines)
> Recorded observations: finite measurements in named groups (engine/observations.py).
- **Functions**: `add`, `get_observation`, `list_observations`, `void_observation`, `group_values`, `import_csv`

### `rust/src/protocols.rs` (125 lines)
> Immutable measurement protocol registry, ported from `engine/protocols.py`.
- **Functions**: `get_protocol`, `list_protocols`, `register`, `amend`

### `rust/src/provenance.rs` (190 lines)
> Workspace provenance: the exact code and input identity each run is bound to.
- **Types**: `Fingerprint`
- **Functions**: `project_root`, `code_sha256`, `display_path`, `declare_inputs`, `resolve_inputs`, `inputs_sha256`, `fingerprint`, `block`, `git_state`

### `rust/src/runtime_analysis.rs` (89 lines)
> Batch analysis across a research program (engine/analysis.py::batch_statistics).
- **Functions**: `batch_statistics`

### `rust/src/runtime_claims.rs` (249 lines)
> Claim revision and merge: auditable history, one head, every edge repointed.
- **Functions**: `revise_claim`, `amend_basis`, `merge_claims`

### `rust/src/runtime_hypotheses.rs` (143 lines)
> Hypothesis pre-registration card and amendments (engine/hypotheses.py).
- **Functions**: `preregistration_card`, `weigh_hypothesis`, `amend_hypothesis`

### `rust/src/runtime_plans.rs` (77 lines)
> Pre-registered analysis plans (engine/plans.py).
- **Functions**: `add_plan`, `get_plan`, `match_plan`, `as_summary`

### `rust/src/runtime_screening.rs` (76 lines)
> PRISMA flow counts over the shared source table (engine/screening.py).
- **Functions**: `prisma_flow`

### `rust/src/runtime_sources.rs` (129 lines)
> Duplicate-source detection by normalized DOI and title (engine/duplicates.py).
- **Functions**: `normalize_doi`, `normalize_title`, `duplicate_sources`

### `rust/src/search.rs` (192 lines)
> Deterministic lexical graph search, ported from `engine/search.py`.
- **Functions**: `search`

### `rust/src/stats.rs` (439 lines)
> Deterministic statistics for recorded observations (engine/stats.py).
- **Types**: `PyRandom`
- **Functions**: `sample_sd`, `cohens_d`, `t_two_sided_p`, `welch_t`, `mann_whitney`, `holm_adjust`, `new`, `next_u32`, `getrandbits`, `randbelow`, `choice`, `bootstrap_ci`, `pearson`, `linregress`, `compare_groups`

### `rust/src/studio_api.rs` (175 lines)
> Studio public API facade: evidence matrix and per-question evidence views.
- **Functions**: `build_evidence_matrix`, `get_evidence_matrix`, `question_evidence`

### `rust/src/studio_client.rs` (77 lines)
> Studio turnkey client facade (studio/client.py).
- **Functions**: `tool_schemas`, `resource_schemas`, `prompt_schemas`, `call_tool`, `read_resource`

### `rust/src/studio_mcp.rs` (199 lines)
> Studio MCP JSON-RPC dispatcher over the lattice repository.
- **Functions**: `dispatch`, `read_resource`, `handle_message`

### `rust/src/studio_mcp_specs.rs` (663 lines)
> Generated MCP declarations, mirrored from studio/mcp.py.

### `rust/src/studio_web.rs` (214 lines)
> Studio web request dispatcher (studio/web.py routes, without sockets).
- **Functions**: `dispatch_web_request`

### `rust/src/studio_web_html.rs` (1923 lines)
> Generated Studio UI page, mirrored from studio/web.py.

### `rust/src/synthesis.rs` (587 lines)
> Evidence synthesis: graph-derived consensus and generated reports (G-006).
- **Functions**: `stances`, `consensus`, `coverage`, `consensus_display`, `report`, `scorecard`

### `rust/src/util.rs` (169 lines)
> Shared query, hashing and output helpers.
- **Functions**: `is_combining`, `row_json`, `query_json`, `digest`, `sha256_text`, `sha256_bytes`, `event_hash_for`, `to_python_json`, `to_stable_json`, `atomic_write_text`, `slugify`

### `rust/src/vocab.rs` (50 lines)
> Frozen domain vocabularies, mirrored from `engine/models.py`.
- **Functions**: `is_member`
