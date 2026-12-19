//! Command-line surface, mirroring `engine/cli.py` argparse definitions.

use clap::{Parser, Subcommand};
use rusqlite::{params, Connection};
use serde_json::{json, Value};

use crate::core;
use crate::db::{initialize, next_id, open, utc_now};
use crate::error::{EngineError, Result};
use crate::integrity;
use crate::util::{query_json, to_stable_json};
use crate::vocab::{SCHEMA_VERSION, VERSION};

#[derive(Debug, Parser)]
#[command(name = "research-engine", version = VERSION,
    about = "Falsification-first research engine: provenance, pre-registration, kill tests.")]
pub struct Cli {
    #[arg(long, global = true, default_value = "research.db", help = "SQLite database path")]
    pub db: String,
    #[arg(long, global = true, help = "print stable JSON instead of text")]
    pub json: bool,
    #[command(subcommand)]
    pub command: Commands,
}

#[derive(Debug, Subcommand)]
pub enum Commands {
    Run { #[command(subcommand)] action: RunAction },
    Init,
    Demo,
    Check,
    Inventory,
    Outline { reference: String, #[arg(long, default_value_t = 800)] budget: i64 },
    Brief { reference: String, #[arg(long, default_value_t = 800)] budget: i64 },
    Export {
        path: String,
        #[arg(long)] research: Option<String>,
        #[arg(long)] check: bool,
    },
    Diff { old: String, new: String, #[arg(long)] exact: bool },
    Ai { #[command(subcommand)] action: AiAction },
    Experiment { #[command(subcommand)] action: ExperimentAction },
    Search {
        query: String,
        #[arg(long)] research: Option<String>,
        #[arg(long = "kind")] kinds: Vec<String>,
        #[arg(long, default_value_t = 5)] limit: i64,
        #[arg(long, default_value_t = 800)] budget: i64,
        #[arg(long)] all: bool,
    },
    Analysis { #[command(subcommand)] action: AnalysisAction },
    Protocol { #[command(subcommand)] action: ProtocolAction },
    Observation { #[command(subcommand)] action: ObservationAction },
    Report {
        reference: String,
        #[arg(long)] out: Option<String>,
        #[arg(long)] check: Option<String>,
        #[arg(long)] strict: bool,
    },
    Scorecard { reference: String },
    Research { #[command(subcommand)] action: ResearchAction },
    Question { #[command(subcommand)] action: QuestionAction },
    Source { #[command(subcommand)] action: SourceAction },
    Claim { #[command(subcommand)] action: ClaimAction },
    Hypothesis { #[command(subcommand)] action: HypothesisAction },
    Test { #[command(subcommand)] action: TestAction },
    Cascade { #[command(subcommand)] action: CascadeAction },
    Events {
        #[arg(long)] research: Option<String>,
        #[arg(long)] kind: Option<String>,
        #[arg(long, default_value_t = 50)] limit: i64,
        #[arg(long)] verify: bool,
    },
    Db { #[command(subcommand)] action: DbAction },
}

#[derive(Debug, Subcommand)]
pub enum ResearchAction {
    Add {
        title: String,
        #[arg(long, default_value = "")] scope: String,
        #[arg(long)] slug: Option<String>,
    },
    List,
    Show { reference: String },
}

#[derive(Debug, Subcommand)]
pub enum QuestionAction {
    Add { research: String, text: String },
    List { #[arg(long)] research: Option<String> },
    Close { reference: String, #[arg(long, default_value = "agent")] actor: String },
    Reopen { reference: String, #[arg(long, default_value = "agent")] actor: String },
}

#[derive(Debug, Subcommand)]
pub enum SourceAction {
    Add {
        research: String,
        #[arg(long, required = true)] title: String,
        #[arg(long)] year: Option<i64>,
        #[arg(long, default_value = "")] doi: String,
        #[arg(long, default_value = "")] url: String,
        #[arg(long, default_value = "")] authors: String,
        #[arg(long, default_value = "paper")] kind: String,
        #[arg(long, default_value = "")] arxiv: String,
        #[arg(long, default_value = "")] venue: String,
        #[arg(long = "abstract", default_value = "")] abstract_text: String,
        #[arg(long, default_value = "")] tags: String,
        #[arg(long, default_value = "")] study_type: String,
    },
    Import {
        research: String,
        #[arg(long, required = true)] file: String,
        #[arg(long)] checkpoint: Option<String>,
        #[arg(long)] dry_run: bool,
    },
    List { #[arg(long)] research: Option<String> },
    Show { reference: String },
    Prisma { #[arg(long)] research: Option<String> },
    Duplicates {
        #[arg(long)] research: Option<String>,
        #[arg(long, default_value_t = 20)] limit: usize,
    },
    Status {
        reference: String,
        #[arg(long)] status: String,
        #[arg(long, default_value = "")] note: String,
    },
    Screen {
        reference: String,
        #[arg(long)] status: String,
        #[arg(long, default_value = "", help = "closed-taxonomy exclusion reason for excluded/screened_out; free-text inclusion rationale for other statuses")]
        reason: String,
    },
    Retract {
        reference: String,
        #[arg(long, required = true)] reason: String,
        #[arg(long, required = true)] evidence: String,
        #[arg(long, default_value = "agent")] actor: String,
        #[arg(long)] allow_bulk: bool,
        #[arg(long, default_value = "")] preview_digest: String,
    },
}

#[derive(Debug, Subcommand)]
pub enum ClaimAction {
    Add {
        research: String,
        #[arg(long, required = true)] text: String,
        #[arg(long, required = true)] kind: String,
        #[arg(long)] source: Option<String>,
        #[arg(long, default_value = "")] quote: String,
        #[arg(long, default_value = "")] locator: String,
        #[arg(long, default_value_t = 0.5)] confidence: f64,
        #[arg(long, default_value = "")] kill_test: String,
        #[arg(long, default_value = "")] basis: String,
        #[arg(long = "from", name = "from")] prerequisites: Vec<String>,
    },
    List {
        #[arg(long)] research: Option<String>,
        #[arg(long)] status: Option<String>,
        #[arg(long)] question: Option<String>,
        #[arg(long)] source: Option<String>,
        #[arg(long)] history: bool,
    },
    Show { reference: String },
    Revise {
        reference: String,
        #[arg(long, required = true)] text: String,
        #[arg(long, required = true)] reason: String,
        #[arg(long)] source: Option<String>,
        #[arg(long, default_value = "")] quote: String,
        #[arg(long, default_value = "")] locator: String,
        #[arg(long, default_value_t = 0.5)] confidence: f64,
        #[arg(long, default_value = "")] kill_test: String,
        #[arg(long, default_value = "")] basis: String,
        #[arg(long = "from", name = "from")] prerequisites: Vec<String>,
    },
    Merge {
        keep: String,
        #[arg(required = true)] duplicates: Vec<String>,
        #[arg(long, default_value = "")] note: String,
    },
    AmendBasis {
        reference: String,
        #[arg(long, required = true)] basis: String,
        #[arg(long, required = true)] reason: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Link {
        src: String,
        dst: String,
        #[arg(long, required = true)] rel: String,
    },
    LinkQuestion {
        claim: String,
        question: String,
        #[arg(long, required = true)] stance: String,
    },
    UnlinkQuestion {
        claim: String,
        question: String,
        #[arg(long, help = "remove only this stance; omit to remove every stance between the pair")]
        stance: Option<String>,
        #[arg(long, default_value = "", help = "optional note recorded on the claim.unlink_question event")]
        reason: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Verdict {
        reference: String,
        #[arg(long, required = true)] status: String,
        #[arg(long, required = true)] evidence: String,
        #[arg(long, default_value = "")] note: String,
        #[arg(long, default_value = "", help = "verified run group a NUMERIC verdict cites (from `test verify` output)")]
        group: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    History { reference: String },
    Context { reference: String, #[arg(long, default_value_t = 800)] budget: i64 },
    Invalidate {
        reference: String,
        #[arg(long, required = true)] status: String,
        #[arg(long, required = true)] reason: String,
        #[arg(long, required = true)] evidence: String,
        #[arg(long, default_value = "agent")] actor: String,
        #[arg(long)] allow_bulk: bool,
        #[arg(long, default_value = "")] preview_digest: String,
    },
}

#[derive(Debug, Subcommand)]
pub enum HypothesisAction {
    Add {
        research: String,
        #[arg(long, required = true)] statement: String,
        #[arg(long, required = true)] criterion: String,
        #[arg(long, default_value_t = 0.5)] confidence: f64,
        #[arg(long)] question: Option<String>,
    },
    List { #[arg(long)] research: Option<String> },
    Card { reference: String },
    Amend {
        reference: String,
        #[arg(long, required = true)] reason: String,
        #[arg(long)] statement: Option<String>,
        #[arg(long)] criterion: Option<String>,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Weigh {
        reference: String,
        #[arg(long, required = true)] confidence: f64,
        #[arg(long, required = true)] reason: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Outcome {
        reference: String,
        #[arg(long, required = true)] status: String,
        #[arg(long, required = true)] evidence: String,
        #[arg(long, default_value = "")] note: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
}

#[derive(Debug, Subcommand)]
pub enum TestAction {
    Add {
        research: String,
        #[arg(long, required = true)] name: String,
        #[arg(long, required = true)] command: String,
        #[arg(long)] claim: Option<String>,
        #[arg(long)] hypothesis: Option<String>,
        #[arg(long, default_value_t = 0)] expect_exit: i64,
        #[arg(long, default_value_t = 120)] timeout: i64,
        #[arg(long)] input: Vec<String>,
        #[arg(long, default_value = "")] control: String,
    },
    List { #[arg(long)] research: Option<String> },
    Show { reference: String },
    Run { reference: String, #[arg(long, default_value_t = 1)] runs: i64 },
    Verify { reference: String },
    VerifyAll {
        #[arg(long)] research: Option<String>,
        #[arg(long)] stale: bool,
    },
    Amend {
        reference: String,
        #[arg(long)] control: Option<String>,
        #[arg(long)] input: Vec<String>,
        #[arg(long)] claim: Option<String>,
        #[arg(long)] force: bool,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Runs { reference: Option<String>, #[arg(long, default_value_t = 20)] limit: i64 },
    Attempts { reference: Option<String>, #[arg(long, default_value_t = 50)] limit: i64 },
}

#[derive(Debug, Subcommand)]
pub enum AnalysisAction {
    Stats {
        claim: String,
        #[arg(long, required = true)] baseline: String,
        #[arg(long, required = true)] treatment: String,
        #[arg(long, default_value_t = 0)] seed: i64,
        #[arg(long, default_value_t = 2000)] resamples: usize,
        #[arg(long)] allow_incomparable: bool,
        #[arg(long)] allow_self_reported: bool,
        #[arg(long, default_value = "")] plan: String,
        #[arg(long, default_value = "")] since: String,
        #[arg(long, default_value = "")] until: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Trend {
        claim: String,
        #[arg(long, required = true)] group: String,
        #[arg(long, default_value = "")] since: String,
        #[arg(long, default_value = "")] until: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Calibration { reference: String, #[arg(long, default_value_t = 10)] min_n: i64 },
    Contradictions {
        reference: String,
        #[arg(long, default_value_t = 0.0)] min_score: f64,
        #[arg(long)] unlinked: bool,
    },
    Matrix { reference: String },
    Keystone { reference: String, #[arg(long, default_value_t = 10)] limit: i64 },
    Expose { reference: String },
    Correlation {
        claim: String,
        #[arg(long, default_value = "")] groups: String,
        #[arg(long)] allow_incomparable: bool,
        #[arg(long)] allow_self_reported: bool,
        #[arg(long, default_value = "")] since: String,
        #[arg(long, default_value = "")] until: String,
    },
    Plan {
        claim: String,
        #[arg(long, required = true)] baseline: String,
        #[arg(long, required = true)] treatment: String,
        #[arg(long, required = true)] prediction: String,
    },
    StatsAll {
        reference: String,
        #[arg(long, required = true)] baseline: String,
        #[arg(long, required = true)] treatment: String,
        #[arg(long, default_value_t = 0)] seed: i64,
        #[arg(long, default_value_t = 2000)] resamples: usize,
        #[arg(long)] allow_incomparable: bool,
        #[arg(long)] allow_self_reported: bool,
        #[arg(long, default_value = "")] since: String,
        #[arg(long, default_value = "")] until: String,
        #[arg(long)] holm: bool,
    },
  Paired {
  claim: String,
  #[arg(long, required = true)] baseline: String,
  #[arg(long, required = true)] treatment: String,
  #[arg(long)] allow_incomparable: bool,
  #[arg(long)] allow_self_reported: bool,
  #[arg(long, default_value = "")] since: String,
  #[arg(long, default_value = "")] until: String,
  #[arg(long, default_value = "agent")] actor: String,
  },
}

#[derive(Debug, Subcommand)]
pub enum RunAction {
    /// One integrated analysis using the engine's important capabilities.
    Analyze { #[arg(long, required = true)] input: String },
    /// Execute one retained capability through the unified engine entry point.
    Execute { capability: String, #[arg(long, required = true)] input: String },
}




























































#[derive(Debug, Subcommand)]
pub enum AiAction {
    Sweep {
        research: String,
        #[arg(long, default_value = "sweep")] kind: String,
        #[arg(long, required = true)] model: String,
        #[arg(long, required = true)] prompt_file: String,
        #[arg(long, required = true)] output_file: String,
        #[arg(long, default_value = "[]")] cited: String,
    },
    Extract {
        #[arg(long, required = true)] artifact: String,
        #[arg(long, required = true)] text: String,
        #[arg(long, required = true)] kind: String,
        #[arg(long)] source: Option<String>,
        #[arg(long, default_value = "")] quote: String,
        #[arg(long, default_value = "")] locator: String,
        #[arg(long, default_value_t = 0.5)] confidence: f64,
        #[arg(long, default_value = "")] kill_test: String,
        #[arg(long, default_value = "")] basis: String,
        #[arg(long = "from")] prerequisites: Vec<String>,
        #[arg(long)] question: Option<String>,
        #[arg(long, default_value = "supports")] stance: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Idea {
        #[arg(long, required = true)] artifact: String,
        #[arg(long, required = true)] statement: String,
        #[arg(long, required = true)] criterion: String,
        #[arg(long, default_value_t = 0.5)] confidence: f64,
        #[arg(long)] question: Option<String>,
        #[arg(long, default_value = "agent")] actor: String,
    },
    ProposeTest {
        #[arg(long, required = true)] artifact: String,
        #[arg(long, required = true)] template: String,
        #[arg(long, required = true)] name: String,
        #[arg(long)] claim: Option<String>,
        #[arg(long)] hypothesis: Option<String>,
        #[arg(long, default_value = "agent")] actor: String,
    },
    Draft { reference: String, #[arg(long)] out: Option<String> },
    Artifacts { #[arg(long)] research: Option<String> },
}

#[derive(Debug, Subcommand)]
pub enum ExperimentAction {
    InterventionAdd {
        research: String, name: String, start: String,
        #[arg(long, default_value = "")] projected: String,
        #[arg(long, default_value = "")] end: String,
        #[arg(long, default_value = "")] dosage: String,
        #[arg(long, default_value = "")] notes: String,
    },
    MetricDefAdd {
        research: String, name: String,
        #[arg(long, default_value = "")] description: String,
        #[arg(long, default_value = "")] unit: String,
    },
    MetricAdd {
        research: String, metric: String, date: String, value: f64,
        #[arg(long, default_value = "")] intervention: String,
        #[arg(long, default_value = "")] note: String,
    },
    EventAdd {
        research: String, name: String, timestamp: String,
        #[arg(long)] severity: Option<i64>,
        #[arg(long, default_value = "")] notes: String,
        #[arg(long, default_value = "")] intervention: String,
    },
    List { research: String, #[arg(long, default_value = "metric")] kind: String },
    Analyze {
        research: String, metric: String, start: String,
        #[arg(long, default_value_t = 14)] baseline_days: i64,
        #[arg(long, default_value_t = 14)] intervention_days: i64,
    },
    Correlation { research: String, #[arg(long, default_value = "")] metrics: String },
    Multi {
        research: String,
        #[arg(long, required = true)] metrics: String,
        start: String,
        #[arg(long, default_value_t = 14)] baseline_days: i64,
        #[arg(long, default_value_t = 14)] intervention_days: i64,
    },
}

#[derive(Debug, Subcommand)]
pub enum ProtocolAction {
    Add {
        #[arg(long, required = true)] id: String,
        #[arg(long, required = true)] measures: String,
        #[arg(long)] includes_generation: bool,
        #[arg(long)] includes_judge: bool,
        #[arg(long, default_value = "")] doc_digest: String,
        #[arg(long, default_value = "")] doc_path: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    List,
    Amend {
        reference: String,
        #[arg(long, required = true)] measures: String,
        #[arg(long, required = true)] reason: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
}

#[derive(Debug, Subcommand)]
pub enum ObservationAction {
    Add {
        claim: String,
        #[arg(long, required = true)] group: String,
        #[arg(long, required = true)] value: f64,
        #[arg(long, default_value = "")] note: String,
        #[arg(long, default_value = "")] instrument_kind: String,
        #[arg(long, default_value = "")] instrument_id: String,
        #[arg(long, default_value = "")] instrument_digest: String,
        #[arg(long, default_value = "")] rater_kind: String,
        #[arg(long, default_value = "")] rater_id: String,
        #[arg(long, default_value = "")] rater_version: String,
        #[arg(long, default_value = "")] protocol_id: String,
        #[arg(long, default_value_t = 1)] sample_size: i64,
        #[arg(long, default_value = "raw")] aggregation: String,
        #[arg(long, default_value = "")] unit: String,
        #[arg(long, default_value = "unclassified")] provenance_class: String,
        #[arg(long, default_value = "")] producer_path: String,
        #[arg(long, default_value = "")] producer_digest: String,
    },
    List {
        claim: String,
        #[arg(long)] group: Option<String>,
        #[arg(long)] include_voided: bool,
    },
    Void {
        reference: String,
        #[arg(long, required = true)] reason: String,
        #[arg(long, default_value = "agent")] actor: String,
    },
    ImportCsv {
        #[arg(required_unless_present = "template")] claim: Option<String>,
        #[arg(required_unless_present = "template")] path: Option<String>,
        #[arg(long)] template: bool,
        #[arg(long)] dry_run: bool,
    },
}

#[derive(Debug, Subcommand)]
pub enum CascadeAction {
    Preview { reference: String },
}

#[derive(Debug, Subcommand)]
pub enum DbAction {
    Integrity,
    Backup { path: String },
}

pub struct Output {
    pub json: Value,
    pub text: String,
}

/// The process exit code a completed command implies. A verification command
/// that found drift must fail, or no pipeline can depend on it.
pub fn exit_code(cli: &Cli, output: &Output) -> i32 {
    match &cli.command {
        Commands::Check => {
            let items = output.json.as_array().cloned().unwrap_or_default();
            if crate::integrity::has_errors(&items) { 1 } else { 0 }
        }
        Commands::Export { check: true, .. } => {
            if output.json.get("ok").and_then(Value::as_bool) == Some(false) { 1 } else { 0 }
        }
        Commands::Report { check: Some(_), .. } => {
            if output.json.get("clean").and_then(Value::as_bool) == Some(false) { 1 } else { 0 }
        }
        Commands::Events { verify: true, .. } => {
            if output.json.get("ok").and_then(Value::as_bool) == Some(false) { 1 } else { 0 }
        }
        Commands::Test { action: TestAction::Verify { .. } } => {
            if output.json.get("verification_complete").and_then(Value::as_bool) == Some(true) {
                0
            } else { 1 }
        }
        Commands::Source { action: SourceAction::Import { .. } } => {
            if output.json.get("failed").and_then(Value::as_array).is_some_and(|failed| failed.is_empty()) {
                0
            } else {
                1
            }
        }
        Commands::Test { action: TestAction::VerifyAll { .. } } => {
            if output.json.get("failed").and_then(Value::as_array).is_some_and(|failed| failed.is_empty()) {
                0
            } else { 1 }
        }
        _ => 0,
    }
}

fn field(value: &Value, name: &str) -> String {
    value.get(name).and_then(Value::as_str).unwrap_or("").to_string()
}

fn emit(value: Value, text: impl Into<String>) -> Result<Output> {
    Ok(Output { json: value, text: text.into() })
}

fn emit_record(value: Value, line: impl Into<String>) -> Result<Output> {
    emit(value, format!("{}\n", line.into()))
}

fn list_text(rows: &[Value]) -> String {
    rows.iter().map(|row| to_stable_json(row)).collect::<Vec<_>>().join("")
}

fn short(digest: &str) -> String {
    digest.chars().take(12).collect()
}

/// Whether a test's stored runs still match its current code, command and input
/// binding: `fresh` when two agreeing runs are current, `stale` when only
/// outdated runs exist, `never` when it has not run.
fn test_verification_state(conn: &Connection, test: &Value) -> &'static str {
    if let Ok(groups) = crate::killtest::current_verified_groups(conn, test) {
        if !groups.is_empty() { return "fresh"; }
    }
    let runs: i64 = conn.query_row(
        "SELECT COUNT(*) FROM test_run WHERE test_id=?1 AND role='main'",
        params![field(test, "id")], |r| r.get(0)).unwrap_or(0);
    if runs == 0 { "never" } else { "stale" }
}

/// Execute a parsed command against an initialized database.
/// Whether a command is allowed to create a database that does not exist.
/// Authoring commands may, so a new program can be started in one step; read
/// and verification commands may not, because an empty graph would then be
/// reported as a clean one.
fn may_create_database(cli: &Cli) -> bool {
    match &cli.command {
        Commands::Check
        | Commands::Inventory
        | Commands::Outline { .. }
        | Commands::Brief { .. }
        | Commands::Export { .. }
        | Commands::Diff { .. }
        | Commands::Search { .. }
        | Commands::Report { .. }
        | Commands::Scorecard { .. }
        | Commands::Events { .. } => false,
        Commands::Analysis { .. } => false,
        Commands::Cascade { action } => match action {
            CascadeAction::Preview { .. } => false,
        },
        Commands::Db { .. } => false,
        Commands::Research { action } => matches!(action, ResearchAction::Add { .. }),
        Commands::Question { action } => matches!(action, QuestionAction::Add { .. }),
        Commands::Source { action } => matches!(action, SourceAction::Add { .. }),
        Commands::Claim { action } => matches!(action, ClaimAction::Add { .. } | ClaimAction::Revise { .. }),
        Commands::Hypothesis { action } => matches!(action, HypothesisAction::Add { .. }),
        Commands::Test { action } => matches!(action, TestAction::Add { .. }),
        Commands::Protocol { action } => matches!(action, ProtocolAction::Add { .. }),
        Commands::Observation { action } => matches!(action,
            ObservationAction::Add { .. } | ObservationAction::ImportCsv { .. }),
        Commands::Ai { .. } | Commands::Experiment { .. } => true,
        Commands::Run { .. } | Commands::Init | Commands::Demo => true,
    }
}

pub fn run(cli: &Cli) -> Result<Output> {
    // A read or verification command must not conjure an empty database: a typo
    // in --db would otherwise create a blank graph and report it as clean.
    if !may_create_database(cli) && cli.db != ":memory:" && !std::path::Path::new(&cli.db).exists() {
        return Err(EngineError::new(
            format!("no database at {}", cli.db),
            "reading or verifying a missing database would report an empty graph as a clean one.",
            "check the path, or create it first with `init` or an authoring command."));
    }
    let conn = open(&cli.db)?;
    if !matches!(cli.command, Commands::Init) {
        initialize(&conn)?;
    }
    match &cli.command {
        Commands::Run { action } => match action {
            RunAction::Execute { capability, input } => {
                let input: Value = serde_json::from_str(input).map_err(|e| EngineError::new(
                    format!("invalid capability input: {e}"), "input must be a JSON object",
                    "pass an object with capability-specific fields"))?;
                let value = crate::engine::execute(capability, &input)?;
                let stable = to_stable_json(&value);
                emit(value, stable)
            }
            RunAction::Analyze { input } => {
                let input: Value = serde_json::from_str(input).map_err(|e| EngineError::new(
                    format!("invalid analysis input: {e}"), "input must be a JSON object",
                    "pass an object with a compound and optional tox_studies/bridge"))?;
                let analysis = crate::engine::analyze(&input)?;
                let report = crate::engine::render_report(&analysis);
                let value = json!({"analysis": analysis, "report": report});
                let stable = to_stable_json(&value);
                emit(value, stable)
            }
        },
        Commands::Init => {
            let report = initialize(&conn)?;
            let value = json!({"ok": true, "schema_version": SCHEMA_VERSION, "migration": report});
            emit(value, format!("initialized schema {SCHEMA_VERSION} at {}\n", cli.db))
        }
        Commands::Demo => {
            initialize(&conn)?;
            let result = seed_demo(&conn)?;
            emit(result.clone(), format!("demo: {}\n", result))
        }
        Commands::Check => {
            let findings = integrity::check(&conn)?;
            emit(Value::Array(findings.clone()), integrity::render_markdown(&findings))
        }
        Commands::Inventory => {
            let mut counts = serde_json::Map::new();
            for table in ["research", "source", "question", "claim", "hypothesis",
                "killtest", "test_run", "test_attempt", "verdict", "observation",
                "protocol", "event"] {
                let n: i64 = conn.query_row(&format!("SELECT COUNT(*) FROM {table}"), [], |r| r.get(0))?;
                counts.insert(table.to_string(), json!(n));
            }
            let value = json!({
                "counts": Value::Object(counts),
                "provenance": crate::provenance::block(&[])?,
            });
            let text = format!("{}engine code: {}\n",
                value["counts"].as_object().unwrap().iter()
                    .map(|(k, v)| format!("{k}: {}\n", v.as_i64().unwrap_or(0))).collect::<String>(),
                value["provenance"]["code_sha256"].as_str().unwrap_or("").chars().take(16).collect::<String>());
            emit(value, text)
        }
        Commands::Search { query, research, kinds, limit, budget, all } => {
            let result = crate::search::search(&conn, query, research.as_deref(),
                if kinds.is_empty() { None } else { Some(kinds.as_slice()) },
                *limit, *all, *budget)?;
            let text = field(&result, "text");
            let mut payload = result.as_object().cloned().unwrap_or_default();
            payload.remove("text"); // python CLI omits the rendered text from --json
            emit(Value::Object(payload), text)
        }
        Commands::Analysis { action } => match action {
            AnalysisAction::Plan { claim, baseline, treatment, prediction } => {
                let result = crate::runtime_plans::add_plan(&conn, claim, baseline, treatment,
                    prediction, "agent")?;
                emit(result.clone(), to_stable_json(&result))
            }
            AnalysisAction::StatsAll { reference, baseline, treatment, seed, resamples,
                allow_incomparable, allow_self_reported, since, until, holm } => {
                let result = crate::runtime_analysis::batch_statistics(&conn, reference,
                    baseline, treatment, *seed, *resamples, *allow_incomparable,
                    *allow_self_reported, "agent", since, until, *holm)?;
                emit(result.clone(), to_stable_json(&result))
            }
            AnalysisAction::Stats { claim, baseline, treatment, seed, resamples,
                allow_incomparable, allow_self_reported, plan, since, until, actor } => {
                let result = crate::analysis::claim_statistics(&conn, claim, baseline, treatment,
                    *seed, *resamples, *allow_incomparable, *allow_self_reported, actor,
                    plan, since, until)?;
                emit(result.clone(), to_stable_json(&result))
            }
            AnalysisAction::Trend { claim, group, since, until, actor } => {
                let result = crate::analysis::claim_trend(&conn, claim, group, actor, since, until)?;
                emit(result.clone(), to_stable_json(&result))
            }
            AnalysisAction::Paired { claim, baseline, treatment, allow_incomparable, allow_self_reported, since, until, actor } => {
                let result = crate::analysis::paired_statistics_with_policy(&conn, claim, baseline,
                    treatment, since, until, *allow_incomparable, *allow_self_reported, actor)?;
                emit(result.clone(), to_stable_json(&result))
            }
            AnalysisAction::Calibration { reference, min_n } => {
                let result = crate::calibration::score(&conn, reference, *min_n, "agent")?;
                emit(result.clone(), to_stable_json(&result))
            }
            AnalysisAction::Contradictions { reference, min_score, unlinked } => {
                let result = if *unlinked {
                    crate::discovery::unlinked_contradictions(&conn, reference, 0.35)?
                } else {
                    crate::discovery::contradictions(&conn, reference, *min_score)?
                };
                emit(Value::Array(result.clone()), list_text(&result))
            }
            AnalysisAction::Matrix { reference } => {
                let result = crate::discovery::evidence_matrix(&conn, reference)?;
                emit(result.clone(), to_stable_json(&result))
            }
            AnalysisAction::Keystone { reference, limit } => {
                let result = crate::discovery::keystone_claims(&conn, reference, *limit)?;
                emit(Value::Array(result.clone()), list_text(&result))
            }
            AnalysisAction::Expose { reference } => {
                let result = crate::discovery::expose(&conn, reference)?;
                emit(result.clone(), to_stable_json(&result))
            }
            AnalysisAction::Correlation { claim, groups, allow_incomparable, allow_self_reported, since, until } => {
                let wanted: Vec<String> = groups.split(',').map(|g| g.trim().to_string()).filter(|g| !g.is_empty()).collect();
                let result = crate::discovery::group_correlations(&conn, claim,
                    if wanted.is_empty() { None } else { Some(wanted.as_slice()) },
                    *allow_incomparable, *allow_self_reported, since, until)?;
                emit(Value::Array(result.clone()), list_text(&result))
            }
        },
        Commands::Protocol { action } => run_protocol(&conn, action),
        Commands::Observation { action } => run_observation(&conn, action),
        Commands::Outline { reference, budget } => {
            let view = crate::context::outline(&conn, reference, *budget)?;
            emit(view.clone(), field(&view, "text"))
        }
        Commands::Brief { reference, budget } => {
            let view = crate::context::brief(&conn, reference, *budget)?;
            emit(view.clone(), field(&view, "text"))
        }
        Commands::Export { path, research, check } => {
            use crate::bundle;
            if *check {
                let result = bundle::verify_export(std::path::Path::new(path))?;
                let text = format!("intact: {} ({})\n  records: {}\n  digest: {}\n",
                    result.get("ok").and_then(Value::as_bool).unwrap_or(false), path,
                    result.get("records").and_then(Value::as_u64).unwrap_or(0),
                    field(&result, "digest"));
                return emit(result, text);
            }
            let counts = bundle::export_jsonl(&conn, std::path::Path::new(path), research.as_deref())?;
            emit(counts, format!("exported graph to {path}\n"))
        }
        Commands::Diff { old, new, exact } => {
            let result = crate::diffing::diff_files(std::path::Path::new(old),
                std::path::Path::new(new), !*exact)?;
            emit(result.clone(), crate::diffing::render(&result))
        }
        Commands::Ai { action } => run_ai(&conn, action),
        Commands::Experiment { action } => run_experiment(&conn, action),
        Commands::Report { reference, out, check, strict } => {
            use crate::manifest;
            if *strict && check.is_none() {
                return Err(EngineError::new("--strict needs --check",
                    "strictness only changes manifest comparison, not rendering.",
                    "pass --check PATH together with --strict, or drop --strict."));
            }
            if let Some(path) = check {
                let result = manifest::check_report(&conn, reference, std::path::Path::new(path), *strict)?;
                let clean = result.get("clean").and_then(Value::as_bool).unwrap_or(false);
                let mut text = format!("clean: {clean} ({})\n", field(&result, "manifest"));
                for item in result.get("drift").and_then(Value::as_array).into_iter().flatten() {
                    text.push_str(&format!("  drift: {}\n", item.as_str().unwrap_or("")));
                }
                return emit(result, text);
            }
            if let Some(path) = out {
                let result = manifest::write_report(&conn, reference, std::path::Path::new(path))?;
                let text = format!("wrote {}\nwrote {}\ngraph: {}\n", field(&result, "report"),
                    field(&result, "manifest"), field(&result, "graph_sha256"));
                return emit(result, text);
            }
            let bundle = crate::synthesis::report_bundle(&conn, reference)?;
            let value = json!({
                "report": bundle.text,
                "research": bundle.research,
                "counts": bundle.counts,
                "findings": bundle.findings,
            });
            let text = value.get("report").and_then(Value::as_str).unwrap_or("").to_string();
            emit(value, text)
        }
        Commands::Scorecard { reference } => {
            let text = crate::synthesis::scorecard(&conn, reference)?;
            emit(json!({"scorecard": text.clone()}), text)
        }
        Commands::Research { action } => run_research(&conn, action),
        Commands::Question { action } => run_question(&conn, action),
        Commands::Source { action } => run_source(&conn, action),
        Commands::Claim { action } => run_claim(&conn, action),
        Commands::Hypothesis { action } => run_hypothesis(&conn, action),
        Commands::Test { action } => run_test(&conn, action),
        Commands::Cascade { action } => match action {
            CascadeAction::Preview { reference } => {
                let result = crate::cascade::preview(&conn, reference)?;
                let text = format!("{} affected\n", result.get("affected").and_then(Value::as_array).map(|a| a.len()).unwrap_or(0));
                emit(result, text)
            }
        },
        Commands::Events { research, kind, limit, verify } => {
            if *verify {
                let result = core::verify_events(&conn)?;
                return emit(result.clone(), to_stable_json(&result));
            }
            let mut sql = String::from("SELECT * FROM event WHERE 1=1");
            let mut bindings: Vec<Box<dyn rusqlite::ToSql>> = Vec::new();
            if let Some(reference) = research {
                let r = core::get_research(&conn, reference)?;
                sql.push_str(" AND research_id = ?");
                bindings.push(Box::new(field(&r, "id")));
            }
            if let Some(k) = kind {
                sql.push_str(" AND kind = ?");
                bindings.push(Box::new(k.clone()));
            }
            sql.push_str(" ORDER BY id DESC LIMIT ?");
            bindings.push(Box::new(*limit));
            let args: Vec<&dyn rusqlite::ToSql> = bindings.iter().map(|b| b.as_ref()).collect();
            let rows = query_json(&conn, &sql, args.as_slice())?;
            emit(Value::Array(rows.clone()), list_text(&rows))
        }
        Commands::Db { action } => match action {
            DbAction::Integrity => {
                let ok: i64 = conn.query_row("PRAGMA integrity_check", [], |r| {
                    let s: String = r.get(0)?;
                    Ok(if s == "ok" { 1 } else { 0 })
                })?;
                let fk: Vec<Value> = query_json(&conn, "PRAGMA foreign_key_check", [])?;
                let value = json!({"ok": ok == 1 && fk.is_empty(), "foreign_key_violations": fk});
                emit(value.clone(), to_stable_json(&value))
            }
            DbAction::Backup { path } => {
                let value = json!({"path": path, "note": "backup uses SQLite VACUUM INTO"});
                conn.execute("VACUUM INTO ?1", params![path])?;
                emit(value, format!("backup written to {path}\n"))
            }
        },
    }
}

fn run_research(conn: &Connection, action: &ResearchAction) -> Result<Output> {
    match action {
        ResearchAction::Add { title, scope, slug } => {
            let record = core::add_research(conn, title, scope, slug.as_deref())?;
            emit_record(record.clone(), format!("{} {} {}", field(&record, "id"), field(&record, "slug"), field(&record, "title")))
        }
        ResearchAction::List => {
            let rows = core::list_researches(conn)?;
            let text = if rows.is_empty() { "no research programs\n".to_string() } else {
                rows.iter().map(|r| format!("{}  {:<24} {}\n", field(r, "id"), field(r, "slug"), field(r, "text").is_empty().then(|| field(r, "title")).unwrap_or_default())).collect()
            };
            emit(Value::Array(rows), text)
        }
        ResearchAction::Show { reference } => {
            let record = core::get_research(conn, reference)?;
            let counts = core::research_counts(conn, &field(&record, "id"))?;
            let text = format!("{}  {}\n{}\nscope: {}\ncreated: {}\n{}\n",
                field(&record, "id"), field(&record, "slug"), field(&record, "title"),
                if field(&record, "scope").is_empty() { "-".to_string() } else { field(&record, "scope") },
                field(&record, "created_at"),
                counts.as_object().map(|m| m.iter().map(|(k, v)| format!("{k}: {v}\n")).collect::<String>()).unwrap_or_default());
            emit(json!({"research": record, "counts": counts}), text)
        }
    }
}

fn run_question(conn: &Connection, action: &QuestionAction) -> Result<Output> {
    match action {
        QuestionAction::Add { research, text } => {
            let record = core::add_question(conn, research, text)?;
            emit_record(record.clone(), format!("{} {}", field(&record, "id"), field(&record, "text")))
        }
        QuestionAction::List { research } => {
            let rows = core::list_questions(conn, research.as_deref())?;
            let text = if rows.is_empty() { "no questions\n".to_string() } else {
                rows.iter().map(|q| format!("{}  {:<7} {}\n", field(q, "id"), field(q, "status"), field(q, "text"))).collect()
            };
            emit(Value::Array(rows), text)
        }
        QuestionAction::Close { reference, actor } => {
            let record = core::close_question(conn, reference, actor)?;
            emit_record(record, format!("{} closed", reference))
        }
        QuestionAction::Reopen { reference, actor } => {
            let record = core::reopen_question(conn, reference, actor)?;
            emit_record(record, format!("{} reopened", reference))
        }
    }
}

fn run_source(conn: &Connection, action: &SourceAction) -> Result<Output> {
    match action {
        SourceAction::Add { research, title, year, doi, url, authors, kind, arxiv, venue,
            abstract_text, tags, study_type } => {
            let extras = core::SourceExtras {
                arxiv: arxiv.clone(),
                venue: venue.clone(),
                abstract_text: abstract_text.clone(),
                tags: tags.clone(),
                study_type: study_type.clone(),
            };
            let record = core::add_source_with_extras(conn, research, title, *year, doi, url,
                authors, kind, &extras)?;
            emit_record(record.clone(), format!("{} {}", field(&record, "id"), field(&record, "title")))
        }
        SourceAction::Import { research, file, checkpoint, dry_run } => {
            let raw = std::fs::read_to_string(file).map_err(|e| EngineError::new(
                format!("cannot read import file {file}: {e}"),
                "the batch input has to exist before any record is imported.",
                "pass --file <path-to.jsonl> (one JSON object per line) or an article-citations/1 seed JSON."))?;
            let records = core::parse_import_records(&raw)?;
            let ckpt = checkpoint.as_deref().map(std::path::Path::new);
            let result = core::import_sources(conn, research, &records, ckpt, !*dry_run)?;
            let failed = result.get("failed").and_then(Value::as_array).map(|a| a.len()).unwrap_or(0);
            let mut text = format!(
                "import {}: {} added, {} reused, {} skipped via checkpoint, {} failed{}\n",
                field(&result, "research_id"),
                result.get("added").and_then(Value::as_i64).unwrap_or(0),
                result.get("reused").and_then(Value::as_i64).unwrap_or(0),
                result.get("skipped_checkpoint").and_then(Value::as_i64).unwrap_or(0),
                failed,
                if *dry_run { " (dry run)" } else { "" });
            if let Some(failures) = result.get("failed").and_then(Value::as_array) {
                for failure in failures {
                    let index = failure.get("index").and_then(Value::as_u64).unwrap_or(0);
                    let title = field(failure, "title");
                    let suffix = if title.is_empty() { String::new() } else { format!(" ({title})") };
                    text.push_str(&format!("  record {index}: {}{suffix}\n", field(failure, "error")));
                }
            }
            emit(result.clone(), text)
        }        SourceAction::List { research } => {
            let rows = core::list_sources(conn, research.as_deref())?;
            let text = if rows.is_empty() { "no sources\n".to_string() } else {
                rows.iter().map(|s| format!("{}  {:<4}  {:<20} {:<12} {}\n",
                    field(s, "id"),
                    s.get("year").and_then(Value::as_i64).map(|y| y.to_string()).unwrap_or_else(|| "----".to_string()),
                    field(s, "status"), field(s, "screening"), field(s, "title"))).collect()
            };
            emit(Value::Array(rows), text)
        }
        SourceAction::Show { reference } => {
            let record = core::get_source(conn, reference)?;
            let sid = field(&record, "id");
            let claims = query_json(conn,
                "SELECT id, status FROM claim WHERE source_id=?1 ORDER BY id", params![sid])?;
            let dups = query_json(conn,
                "SELECT id FROM source WHERE research_id=?1 AND id<>?2 AND \
                 ((doi<>'' AND lower(doi)=lower(?3)) OR (lower(trim(title))=lower(trim(?4))))",
                params![field(&record, "research_id"), sid, field(&record, "doi"),
                    field(&record, "title")])?;
            let mut text = format!("{sid}  {:<8} {:<12} {}\n", field(&record, "status"),
                field(&record, "screening"), field(&record, "title"));
            text.push_str(&format!("kind: {}  year: {}\n", field(&record, "kind"),
                record.get("year").and_then(Value::as_i64).map(|y| y.to_string())
                    .unwrap_or_else(|| "-".to_string())));
            if !field(&record, "authors").is_empty() {
                text.push_str(&format!("authors: {}\n", field(&record, "authors")));
            }
            let doi = field(&record, "doi");
            let url = field(&record, "url");
            if !doi.is_empty() { text.push_str(&format!("doi: {doi}\n")); }
            if !url.is_empty() { text.push_str(&format!("url: {url}\n")); }
            if !field(&record, "venue").is_empty() {
                text.push_str(&format!("venue: {}\n", field(&record, "venue")));
            }
            let reason = field(&record, "screening_reason");
            if !reason.is_empty() {
                text.push_str(&format!("screening reason: {} ({})\n", reason,
                    field(&record, "screening_at")));
            }
            if !field(&record, "status_note").is_empty() {
                text.push_str(&format!("status note: {}\n", field(&record, "status_note")));
            }
            text.push_str(&format!("claims: {}\n", claims.len()));
            for claim in &claims {
                text.push_str(&format!("  {}  {}\n", field(claim, "id"), field(claim, "status")));
            }
            if dups.is_empty() {
                text.push_str("possible duplicates: none\n");
            } else {
                let ids: Vec<String> = dups.iter().map(|d| field(d, "id")).collect();
                text.push_str(&format!("possible duplicates: {}\n", ids.join(", ")));
            }
            emit(record, text)
        }
        SourceAction::Prisma { research } => {
            let result = crate::runtime_screening::prisma_flow(conn, research.as_deref())?;
            let stable = to_stable_json(&result);
            emit(result, stable)
        }
        SourceAction::Duplicates { research, limit } => {
            let sources = core::list_sources(conn, research.as_deref())?;
            let result = crate::runtime_sources::duplicate_sources(&sources, Some(*limit))?;
            let stable = to_stable_json(&result);
            emit(result, stable)
        }
        SourceAction::Status { reference, status, note } => {
            let record = core::set_source_status(conn, reference, status, note)?;
            emit_record(record, format!("{} -> {}", reference, status))
        }
        SourceAction::Screen { reference, status, reason } => {
            let record = core::set_screening(conn, reference, status, reason)?;
            emit_record(record, format!("{} -> {}{}", reference, status,
                if reason.is_empty() { String::new() } else { format!(" ({reason})") }))
        }
        SourceAction::Retract { reference, reason, evidence, actor, allow_bulk, preview_digest } => {
            let result = crate::cascade::retract_source(conn, reference, reason, evidence,
                actor, *allow_bulk, preview_digest)?;
            emit(result.clone(), to_stable_json(&result))
        }
    }
}

fn run_claim(conn: &Connection, action: &ClaimAction) -> Result<Output> {
    match action {
        ClaimAction::Add { research, text, kind, source, quote, locator, confidence, kill_test, basis, prerequisites } => {
            let record = core::add_claim(conn, research, text, kind, source.as_deref(), quote, locator,
                *confidence, kill_test, basis, prerequisites)?;
            emit_record(record.clone(), format!("{} {}", field(&record, "id"), field(&record, "text")))
        }
        ClaimAction::List { research, status, question, source, history } => {
            let rows = core::list_claims(conn, research.as_deref(), status.as_deref(), *history,
                question.as_deref(), source.as_deref())?;
            let text = if rows.is_empty() {
                if let Some(question) = question {
                    format!("no claims linked to {question}\n")
                } else if let Some(source) = source {
                    format!("no claims cite {source}\n")
                } else { "no claims\n".to_string() }
            } else {
                rows.iter().map(|c| format!("{}  {:<12} {:<11} {}\n",
                    field(c, "id"), field(c, "status"), field(c, "kind"), field(c, "text"))).collect()
            };
            emit(Value::Array(rows), text)
        }
        ClaimAction::Show { reference } => {
            let record = core::get_claim(conn, reference)?;
            let cid = field(&record, "id");
            let verdicts = query_json(conn,
                "SELECT * FROM verdict WHERE subject_kind='claim' AND subject_id=?1 ORDER BY id",
                params![cid])?;
            let links = query_json(conn,
                "SELECT dst_kind, dst_id, rel FROM edge WHERE src_kind='claim' AND src_id=?1 ORDER BY dst_kind, dst_id",
                params![cid])?;
            let mut text = format!("{cid}  {}  {:.2}  {}\n", field(&record, "status"),
                record.get("confidence").and_then(Value::as_f64).unwrap_or(0.0), field(&record, "kind"));
            text.push_str(&format!("assertion: {}\n", field(&record, "text")));
            if !field(&record, "source_id").is_empty() {
                text.push_str(&format!("source: {}  locator: {}\n",
                    field(&record, "source_id"), field(&record, "locator")));
            }
            if !field(&record, "quote").is_empty() {
                text.push_str(&format!("quote: {}\n", field(&record, "quote")));
            }
            if !field(&record, "basis").is_empty() {
                text.push_str(&format!("basis: {}\n", field(&record, "basis")));
            }
            if !field(&record, "superseded_by").is_empty() {
                text.push_str(&format!("superseded by: {}\n", field(&record, "superseded_by")));
            }
            if !field(&record, "revision_of").is_empty() {
                text.push_str(&format!("revises: {} ({})\n",
                    field(&record, "revision_of"), field(&record, "revision_reason")));
            }
            for link in &links {
                text.push_str(&format!("link: {} {} ({})\n",
                    field(link, "dst_kind"), field(link, "dst_id"), field(link, "rel")));
            }
            match verdicts.last() {
                None => text.push_str("latest verdict: none\n"),
                Some(verdict) => text.push_str(&format!("latest verdict: {} by {} at {}\n",
                    field(verdict, "status"), field(verdict, "actor"), field(verdict, "at"))),
            }
            emit(record, text)
        }
        ClaimAction::Revise { reference, text, reason, source, quote, locator, confidence,
            kill_test, basis, prerequisites } => {
            let record = crate::runtime_claims::revise_claim(conn, reference, text, reason,
                source.as_deref(), quote, locator, *confidence, kill_test, basis,
                prerequisites, "agent")?;
            let stable = to_stable_json(&record);
            emit(record, stable)
        }
        ClaimAction::Merge { keep, duplicates, note } => {
            let result = crate::runtime_claims::merge_claims(conn, keep, duplicates, note, "agent")?;
            let stable = to_stable_json(&result);
            emit(result, stable)
        }
        ClaimAction::AmendBasis { reference, basis, reason, actor } => {
            let record = crate::runtime_claims::amend_basis(conn, reference, basis, reason, actor)?;
            emit_record(record, format!("{} basis amended\n", reference))
        }
        ClaimAction::Link { src, dst, rel } => {
            let a = core::get_claim(conn, src)?;
            let b = core::get_claim(conn, dst)?;
            let allowed = ["supports", "contradicts", "replicates", "extends", "uses_method",
                "measures", "related", "derived_from", "depends_on"];
            if !allowed.contains(&rel.as_str()) {
                return Err(EngineError::new(format!("unknown relation: {rel}"),
                    "relations are a closed vocabulary.", "pass one of the listed relations."));
            }
            let id = core::record_edge(conn, "claim", &field(&a, "id"), "claim", &field(&b, "id"), rel)?;
            emit(json!({"id": id, "src": src, "dst": dst, "rel": rel}), format!("{src} -> {dst} ({rel})\n"))
        }
        ClaimAction::LinkQuestion { claim, question, stance } => {
            let stance = stance.trim().to_lowercase();
            let id = core::link_question(conn, claim, question, &stance)?;
            let record = json!({"id": id, "claim": claim, "question": question, "stance": stance});
            emit_record(record, format!("{claim} -> {question} ({stance})"))
        }
        ClaimAction::UnlinkQuestion { claim, question, stance, reason, actor } => {
            let result = core::unlink_question(conn, claim, question, stance.as_deref(), reason, actor)?;
            let removed = result.get("removed").and_then(Value::as_array)
                .map(|rows| rows.iter().filter_map(Value::as_str).collect::<Vec<_>>().join(", "))
                .unwrap_or_default();
            emit_record(result, format!("{claim} -/-> {question} (removed {removed})"))
        }
        ClaimAction::Verdict { reference, status, evidence, note, group, actor } => {
            let record = core::set_verdict(conn, reference, status, evidence, note, group, actor)?;
            emit_record(record, format!("{} -> {}", reference, status))
        }
        ClaimAction::Invalidate { reference, status, reason, evidence, actor, allow_bulk, preview_digest } => {
            let result = crate::cascade::invalidate(conn, reference, status, reason, evidence,
                actor, *allow_bulk, preview_digest)?;
            emit(result.clone(), to_stable_json(&result))
        }
        ClaimAction::Context { reference, budget } => {
            let view = crate::context::claim_context(conn, reference, *budget)?;
            emit(view.clone(), field(&view, "text"))
        }
        ClaimAction::History { reference } => {
            let chain = core::revision_chain(conn, reference)?;
            let text = chain.iter().map(|claim| format!("{}  {:<11} {}  {}\n",
                field(claim, "id"), field(claim, "status"),
                if field(claim, "superseded_by").is_empty() { "head" } else { "superseded" },
                field(claim, "text"))).collect::<String>();
            emit(Value::Array(chain), text)
        }
    }
}

fn run_hypothesis(conn: &Connection, action: &HypothesisAction) -> Result<Output> {
    match action {
        HypothesisAction::Add { research, statement, criterion, confidence, question } => {
            let record = core::add_hypothesis(conn, research, statement, criterion, *confidence, question.as_deref())?;
            emit_record(record.clone(), format!("{} {}", field(&record, "id"), field(&record, "statement")))
        }
        HypothesisAction::Card { reference } => {
            let card = crate::runtime_hypotheses::preregistration_card(conn, reference)?;
            emit(json!({"card": card.clone()}), format!("{card}\n"))
        }
        HypothesisAction::Amend { reference, reason, statement, criterion, actor } => {
            let value = crate::runtime_hypotheses::amend_hypothesis(conn, reference, reason,
                statement.as_deref(), criterion.as_deref(), actor)?;
            let stable = to_stable_json(&value);
            emit(value, stable)
        }
        HypothesisAction::Weigh { reference, confidence, reason, actor } => {
            let value = crate::runtime_hypotheses::weigh_hypothesis(conn, reference, *confidence, reason, actor)?;
            let text = format!("{} confidence {:.2}\n", field(&value, "id"),
                value.get("confidence").and_then(Value::as_f64).unwrap_or(0.0));
            emit(value, text)
        }
        HypothesisAction::List { research } => {
            let rows = core::list_hypotheses(conn, research.as_deref())?;
            let text = if rows.is_empty() { "no hypotheses\n".to_string() } else {
                rows.iter().map(|h| format!("{}  {:<13} {}\n", field(h, "id"), field(h, "status"), field(h, "statement"))).collect()
            };
            emit(Value::Array(rows), text)
        }
        HypothesisAction::Outcome { reference, status, evidence, note, actor } => {
            let record = core::record_outcome(conn, reference, status, evidence, note, actor)?;
            emit_record(record, format!("{} -> {}", reference, status))
        }
    }
}

fn run_ai(conn: &Connection, action: &AiAction) -> Result<Output> {
    use crate::ai;
    match action {
        AiAction::Sweep { research, kind, model, prompt_file, output_file, cited } => {
            let cited: Value = serde_json::from_str(cited).map_err(|e| EngineError::new(
                format!("cited payload is not valid JSON: {e}"), "citations arrive as data, not prose.",
                "pass --cited '[{\"source_id\": \"s_000001\", \"locator\": \"p. 3\"}]'."))?;
            let Some(cited_list) = cited.as_array() else {
                return Err(EngineError::new("cited payload is not a list",
                    "citations arrive as a list of {source_id, locator} objects.",
                    "pass --cited '[{\"source_id\": \"s_000001\", \"locator\": \"p. 3\"}]'."));
            };
            let prompt = std::fs::read_to_string(prompt_file).map_err(|e| EngineError::new(
                format!("cannot read model I/O file: {prompt_file}"),
                "the adapter notarizes exact bytes; a missing file proves nothing.",
                format!("{e}")))?;
            let output = std::fs::read_to_string(output_file).map_err(|e| EngineError::new(
                format!("cannot read model I/O file: {output_file}"),
                "the adapter notarizes exact bytes; a missing file proves nothing.",
                format!("{e}")))?;
            let record = ai::record(conn, research, kind, model, &prompt, &output, cited_list)?;
            emit_record(record.clone(), format!("{} {} {}", field(&record, "id"),
                field(&record, "kind"), field(&record, "model_id")))
        }
        AiAction::Extract { artifact, text, kind, source, quote, locator, confidence, kill_test,
            basis, prerequisites, question, stance, actor } => {
            let claim = ai::ingest_claim(conn, artifact, text, kind, source.as_deref(), quote,
                locator, *confidence, kill_test, basis, prerequisites, question.as_deref(), stance, actor)?;
            emit_record(claim.clone(), format!("{} UNVERIFIED {}", field(&claim, "id"), field(&claim, "text")))
        }
        AiAction::Idea { artifact, statement, criterion, confidence, question, actor } => {
            let hypothesis = ai::ingest_hypothesis(conn, artifact, statement, criterion,
                *confidence, question.as_deref(), actor)?;
            emit_record(hypothesis.clone(), format!("{} {} {}", field(&hypothesis, "id"),
                field(&hypothesis, "status"), field(&hypothesis, "statement")))
        }
        AiAction::ProposeTest { artifact, template, name, claim, hypothesis, actor } => {
            let test = ai::propose_test(conn, artifact, template, name, claim.as_deref(),
                hypothesis.as_deref(), actor)?;
            emit_record(test.clone(), format!("{} {}", field(&test, "id"), field(&test, "name")))
        }
        AiAction::Draft { reference, out } => {
            let text = ai::render_draft(conn, reference)?;
            if let Some(path) = out {
                crate::util::atomic_write_text(std::path::Path::new(path), &text)?;
                return emit(json!({"draft": path}), format!("wrote {path}\n"));
            }
            emit(json!({"draft": text.clone()}), text)
        }
        AiAction::Artifacts { research } => {
            let rows = ai::list_artifacts(conn, research.as_deref())?;
            let text = if rows.is_empty() { "no AI artifacts\n".to_string() } else {
                rows.iter().map(|a| format!("{}  {:<10} {}  prompt={}  output={}\n",
                    field(a, "id"), field(a, "kind"), field(a, "model_id"),
                    field(a, "prompt_sha256").chars().take(12).collect::<String>(),
                    field(a, "output_sha256").chars().take(12).collect::<String>())).collect()
            };
            emit(Value::Array(rows), text)
        }
    }
}

fn run_experiment(conn: &Connection, action: &ExperimentAction) -> Result<Output> {
    use crate::experiments;
    match action {
        ExperimentAction::InterventionAdd { research, name, start, projected, end, dosage, notes } => {
            let row = experiments::add_intervention(conn, research, name, start,
                Some(projected), Some(end), dosage, notes)?;
            emit(row.clone(), to_stable_json(&row))
        }
        ExperimentAction::MetricDefAdd { research, name, description, unit } => {
            let row = experiments::add_metric_definition(conn, research, name, description, unit)?;
            emit(row.clone(), to_stable_json(&row))
        }
        ExperimentAction::MetricAdd { research, metric, date, value, intervention, note } => {
            let row = experiments::add_metric(conn, research, metric, date, *value,
                Some(intervention), note)?;
            emit(row.clone(), to_stable_json(&row))
        }
        ExperimentAction::EventAdd { research, name, timestamp, severity, notes, intervention } => {
            let row = experiments::add_event(conn, research, name, timestamp, *severity, notes,
                Some(intervention))?;
            emit(row.clone(), to_stable_json(&row))
        }
        ExperimentAction::List { research, kind } => {
            let rows = match kind.as_str() {
                "intervention" => experiments::list_rows(conn, "experiment_intervention", Some(research), "start_date, id")?,
                "metricdef" => experiments::list_rows(conn, "experiment_metric_definition", Some(research), "name")?,
                "event" => experiments::list_rows(conn, "experiment_event", Some(research), "timestamp, id")?,
                _ => experiments::list_metrics(conn, Some(research), None)?,
            };
            emit(Value::Array(rows.clone()), list_text(&rows))
        }
        ExperimentAction::Analyze { research, metric, start, baseline_days, intervention_days } => {
            let result = experiments::analyze_baseline_vs_intervention(conn, research, metric,
                start, *baseline_days, *intervention_days)?;
            emit(result.clone(), to_stable_json(&result))
        }
        ExperimentAction::Correlation { research, metrics } => {
            let list: Vec<String> = metrics.split(',').map(|m| m.trim().to_string()).filter(|m| !m.is_empty()).collect();
            let result = experiments::correlation_matrix(conn, research, if list.is_empty() { None } else { Some(list.as_slice()) })?;
            emit(result.clone(), to_stable_json(&result))
        }
        ExperimentAction::Multi { research, metrics, start, baseline_days, intervention_days } => {
            let list: Vec<String> = metrics.split(',').map(|m| m.trim().to_string()).filter(|m| !m.is_empty()).collect();
            let result = experiments::analyze_multiple_metrics(conn, research, &list, start,
                *baseline_days, *intervention_days)?;
            emit(result.clone(), to_stable_json(&result))
        }
    }
}

fn run_protocol(conn: &Connection, action: &ProtocolAction) -> Result<Output> {
    use crate::protocols;
    match action {
        ProtocolAction::Add { id, measures, includes_generation, includes_judge, doc_digest, doc_path, actor } => {
            let record = protocols::register(conn, id, measures, *includes_generation, *includes_judge,
                doc_digest, doc_path, actor)?;
            emit_record(record.clone(), format!("{} {}", field(&record, "id"), field(&record, "measures")))
        }
        ProtocolAction::List => {
            let rows = protocols::list_protocols(conn)?;
            let text = if rows.is_empty() { "no protocols\n".to_string() } else {
                rows.iter().map(|p| format!("{}  generation={} judge={}  {}\n", field(p, "id"),
                    p.get("includes_generation").and_then(Value::as_i64).unwrap_or(0),
                    p.get("includes_judge").and_then(Value::as_i64).unwrap_or(0), field(p, "measures"))).collect()
            };
            emit(Value::Array(rows), text)
        }
        ProtocolAction::Amend { reference, measures, reason, actor } => {
            let record = protocols::amend(conn, reference, measures, reason, actor)?;
            emit_record(record, format!("{} amended {}", reference, measures))
        }
    }
}

fn run_observation(conn: &Connection, action: &ObservationAction) -> Result<Output> {
    use crate::observations;
    match action {
        ObservationAction::Add { claim, group, value, note, instrument_kind, instrument_id,
            instrument_digest, rater_kind, rater_id, rater_version, protocol_id, sample_size,
            aggregation, unit, provenance_class, producer_path, producer_digest } => {
            let record = observations::add(conn, claim, group, *value, note, instrument_kind,
                instrument_id, instrument_digest, rater_kind, rater_id, rater_version, protocol_id,
                *sample_size, aggregation, unit, provenance_class, producer_path, producer_digest)?;
            emit_record(record.clone(), format!("{} {} {:.6}", field(&record, "id"),
                field(&record, "group_label"), record.get("value").and_then(Value::as_f64).unwrap_or(0.0)))
        }
        ObservationAction::List { claim, group, include_voided } => {
            let rows = observations::list_observations(conn, claim, group.as_deref(), *include_voided)?;
            emit(Value::Array(rows.clone()), list_text(&rows))
        }
        ObservationAction::Void { reference, reason, actor } => {
            let record = observations::void_observation(conn, reference, reason, actor)?;
            emit_record(record, format!("{} voided", reference))
        }
        ObservationAction::ImportCsv { claim, path, template, dry_run } => {
            if *template {
                return emit(json!({"header": observations::CSV_TEMPLATE_HEADER}),
                    format!("{}\n", observations::CSV_TEMPLATE_HEADER));
            }
            let (Some(claim), Some(path)) = (claim.as_deref(), path.as_deref()) else {
                return Err(EngineError::new(
                    "import-csv needs a claim and a CSV path",
                    "rows are attached to one claim, and the file has to be named.",
                    "pass `observation import-csv <CLAIM> <PATH>`, or use `--template` to print the header."));
            };
            let result = observations::import_csv(conn, claim, path, *dry_run)?;
            emit(result.clone(), to_stable_json(&result))
        }
    }
}

fn run_test(conn: &Connection, action: &TestAction) -> Result<Output> {
    use crate::killtest;
    match action {
        TestAction::Add { research, name, command, claim, hypothesis, expect_exit, timeout, input, control } => {
            let record = killtest::add_test(conn, research, name, command, claim.as_deref(),
                hypothesis.as_deref(), *expect_exit, *timeout, input, control)?;
            emit_record(record.clone(), format!("{} {}", field(&record, "id"), field(&record, "name")))
        }
        TestAction::List { research } => {
            let rows = killtest::list_tests(conn, research.as_deref())?;
            let text = if rows.is_empty() { "no tests\n".to_string() } else {
                let mut verified = 0usize;
                let mut lines = String::new();
                for test in &rows {
                    let state = test_verification_state(conn, test);
                    if state == "fresh" { verified += 1; }
                    lines.push_str(&format!("{}  {:<8} {:<24} {}\n", field(test, "id"), state,
                        field(test, "name"), field(test, "command")));
                }
                format!("verified {verified} of {}\n{lines}", rows.len())
            };
            emit(Value::Array(rows), text)
        }
        TestAction::Show { reference } => {
            let test = killtest::get_test(conn, reference)?;
            let tid = field(&test, "id");
            let binding = killtest::binding(&test)?;
            let verified = killtest::current_verified_groups(conn, &test)?;
            let latest = query_json(conn,
                "SELECT * FROM test_run WHERE test_id=?1 AND role='main' ORDER BY id DESC LIMIT 1",
                params![tid])?.into_iter().next();
            let mut text = format!("{tid}  {}\n", field(&test, "name"));
            let target = if !field(&test, "claim_id").is_empty() {
                format!("claim {}", field(&test, "claim_id"))
            } else if !field(&test, "hypothesis_id").is_empty() {
                format!("hypothesis {}", field(&test, "hypothesis_id"))
            } else { "unbound".to_string() };
            text.push_str(&format!("target: {target}\n"));
            text.push_str(&format!("command: {}\n", field(&test, "command")));
            text.push_str(&format!("expect exit: {}  timeout: {}s\n",
                test.get("expect_exit").and_then(Value::as_i64).unwrap_or(0),
                test.get("timeout_seconds").and_then(Value::as_i64).unwrap_or(0)));
            if field(&test, "control_command").is_empty() {
                text.push_str("control: none\n");
            } else {
                text.push_str(&format!("control: {}\n", field(&test, "control_command")));
            }
            let inputs: Vec<String> = serde_json::from_str(
                test.get("inputs_json").and_then(Value::as_str).unwrap_or("[]")).unwrap_or_default();
            text.push_str(&format!("inputs: {}\n",
                if inputs.is_empty() { "none".to_string() } else { inputs.join(", ") }));
            text.push_str(&format!("binding: code {} command {} inputs {}\n",
                short(&field(&binding, "code_sha256")),
                short(&field(&binding, "command_sha256")),
                short(&field(&binding, "inputs_sha256"))));
            text.push_str(&format!("verified groups: {}\n",
                if verified.is_empty() { "none".to_string() } else { verified.join(", ") }));
            match latest {
                None => text.push_str("latest run: never run\n"),
                Some(run) => {
                    let matches = field(&run, "command_sha256") == field(&binding, "command_sha256")
                        && field(&run, "code_sha256") == field(&binding, "code_sha256")
                        && field(&run, "inputs_sha256") == field(&binding, "inputs_sha256");
                    let drift = if matches { String::new() } else {
                        match killtest::binding_drift(conn, &test)? {
                            Some(parts) if !parts.is_empty() => format!(" ({} changed)",
                                killtest::drift_phrase(&parts)),
                            Some(_) => " (verification incomplete)".to_string(),
                            None => String::new(),
                        }
                    };
                    text.push_str(&format!("latest run: {} (exit {}) group {} at {}{}{}\n",
                        if run.get("passed").and_then(Value::as_i64) == Some(1) { "PASS" } else { "FAIL" },
                        run.get("exit_code").and_then(Value::as_i64).unwrap_or(0),
                        field(&run, "run_group"), field(&run, "started_at"),
                        if matches { "" } else { " \u{2014} stale" }, drift));
                }
            }
            emit(test, text)
        }
        TestAction::Run { reference, runs } => {
            let result = killtest::run_test(conn, reference, *runs)?;
            let text = format!("{} -> {} ({})\n", reference,
                result.get("attempt").and_then(|a| a.get("outcome")).and_then(Value::as_str).unwrap_or(""),
                field(&result, "run_group"));
            emit(result, text)
        }
        TestAction::Verify { reference } => {
            let result = killtest::run_test(conn, reference, 2)?;
            let text = format!("{} verified={}\n", reference,
                result.get("verification_complete").and_then(Value::as_bool).unwrap_or(false));
            emit(result, text)
        }
        TestAction::VerifyAll { research, stale } => {
            let result = killtest::verify_all(conn, research.as_deref(), *stale)?;
            let attempted = result.get("attempted").and_then(Value::as_u64).unwrap_or(0);
            let verified = result.get("verified").and_then(Value::as_u64).unwrap_or(0);
            let failed = result.get("failed").and_then(Value::as_array).cloned().unwrap_or_default();
            let mut text = format!("verified {verified}/{attempted} test(s)\n");
            for item in &failed {
                text.push_str(&format!("FAILED {} {}\n", field(item, "test"), field(item, "run_group")));
            }
            emit(result, text)
        }
        TestAction::Amend { reference, control, input, claim, force, actor } => {
            let inputs = if input.is_empty() { None } else { Some(input.as_slice()) };
            let record = killtest::amend_test(conn, reference, control.as_deref(), inputs,
                claim.as_deref(), *force, actor)?;
            emit_record(record.clone(), format!("{} amended\n", field(&record, "id")))
        }
        TestAction::Runs { reference, limit } => {
            let rows = killtest::list_runs(conn, reference.as_deref(), *limit)?;
            emit(Value::Array(rows.clone()), list_text(&rows))
        }
        TestAction::Attempts { reference, limit } => {
            let rows = killtest::list_attempts(conn, reference.as_deref(), *limit)?;
            emit(Value::Array(rows.clone()), list_text(&rows))
        }
    }
}

fn seed_demo(conn: &Connection) -> Result<Value> {
    let tx = conn.unchecked_transaction()?;
    if tx.query_row("SELECT COUNT(*) FROM research", [], |r| r.get::<_, i64>(0))? > 0 {
        tx.rollback()?;
        return Err(EngineError::new("demo needs an empty graph",
            "the demo seeds a synthetic program and makes no scientific claim.",
            "use a fresh --db path for the demo."));
    }
    let rid = next_id(&tx, "r")?;
    tx.execute("INSERT INTO research(id,slug,title,scope,created_at) VALUES (?1,'demo','Demo Program','synthetic',?2)",
        params![rid, utc_now()])?;
    let sid = next_id(&tx, "s")?;
    tx.execute("INSERT INTO source(id,research_id,kind,title,year,retrieved_at) VALUES (?1,?2,'paper','Synthetic Source',2024,?3)",
        params![sid, rid, utc_now()])?;
    let qid = next_id(&tx, "q")?;
    tx.execute("INSERT INTO question(id,research_id,text,status,created_at) VALUES (?1,?2,'Does the demo work?','open',?3)",
        params![qid, rid, utc_now()])?;
    let cid = next_id(&tx, "c")?;
    tx.execute(&("INSERT INTO claim(id,research_id,source_id,text,quote,locator,kind,status,confidence,created_at,updated_at)"
        .to_owned() + " VALUES (?1,?2,?3,'The demo graph is coherent','Synthetic Source says so','§1','empirical','UNVERIFIED',0.5,?4,?4)"),
        params![cid, rid, sid, utc_now()])?;
    tx.execute("INSERT INTO edge(id,src_kind,src_id,dst_kind,dst_id,rel,created_at) VALUES (?1,'claim',?2,'question',?3,'answers',?4)",
        params![next_id(&tx, "e")?, cid, qid, utc_now()])?;
    core::record_event(&tx, &rid, "demo.seed", &rid, "synthetic program", "engine")?;
    tx.commit()?;
    Ok(json!({"research": rid, "source": sid, "question": qid, "claim": cid, "scientific_claims": 0}))
}
