//! Cohesive research-engine facade.
//!
//! This module is the single entry point for the capabilities that matter to the
//! host lifecycle: design-rule screening, safety qualification, academic
//! horizon primitives and evidence-grounded reporting. It deliberately does
//! not mirror every function of the imported source projects.

use serde_json::{json, Value};

use crate::engine_bridge as bridge;
use crate::engine_corpus as corpus_helpers;
use crate::engine_rules as rules;
use crate::engine_safety as safety;
use crate::engine_screen as screen;
use crate::error::{EngineError, Result};
use crate::lattice;
use crate::runtime_sources;

fn field(value: &Value, key: &str) -> String {
    value.get(key).and_then(Value::as_str).unwrap_or("").to_string()
}

fn number(value: &Value, key: &str, default: f64) -> f64 {
    value.get(key).and_then(Value::as_f64).unwrap_or(default)
}

/// One integrated analysis of a candidate program.
pub fn analyze(input: &Value) -> Result<Value> {
    let compound = input.get("compound").ok_or_else(|| EngineError::new(
        "input must contain a 'compound' object", "the engine analyzes one candidate at a time",
        "pass a compound object with the core physicochemical fields"))?;
    let design = rules::evaluate(compound);
    let passes = design.iter().filter(|row| row.get("status").and_then(Value::as_str) == Some("PASS")).count();
    let unknowns = design.iter().filter(|row| row.get("status").and_then(Value::as_str) == Some("UNKNOWN")).count();
    let failures = design.len() - passes - unknowns;

    let studies = input.get("tox_studies").and_then(Value::as_array).cloned().unwrap_or_default();
    let pharm = input.get("pharm");
    let tox = if studies.is_empty() { Vec::new() } else {
        safety::assess(&studies, pharm, 10.0, 30.0, 10.0, 50.0, 30.0, 60.0)?
    };

    let bridge_input = input.get("bridge");
    let primitives = match bridge_input {
        Some(config) => json!({
            "diffusivity": bridge::diffusivity(number(config, "hbar", 1.0), number(config, "mass", 1.0))?,
            "horizon": bridge::horizon(number(config, "omega", 1.0))?,
        }),
        None => Value::Null,
    };

    let safety_ok = tox.iter().all(|row| {
        !matches!(row.get("status").and_then(Value::as_str), Some("FAIL") | Some("FAIL_SAFETY"))
    });
    let verdict = if failures > 0 || !safety_ok { "REJECT" }
        else if unknowns > 0 { "UNVERIFIED" }
        else { "CANDIDATE" };

    Ok(json!({
        "program": field(input.get("program").unwrap_or(&Value::Null), "title"),
        "summary": {
            "criteria": design.len(),
            "passes": passes,
            "failures": failures,
            "unknowns": unknowns,
            "safety_findings": tox.len(),
            "verdict": verdict,
        },
        "design": design,
        "safety": tox,
        "bridge": primitives,
    }))
}

/// Capabilities retained by the cohesive engine, grouped into six subsystems.
pub const CAPABILITIES: &[&str] = &[
    "catalog.normalize", "catalog.study-type", "catalog.paper-id",
    "catalog.normalize-doi", "catalog.normalize-title",
    "candidate.rules", "candidate.screen", "candidate.noael-hed",
    "bridge.primitives", "corpus.citations", "corpus.duplicates",
    "series.summary", "series.histogram", "series.boxplot",
    "series.sparkline", "series.bars",
    "audit.grim", "audit.grim-percentage", "audit.grimmer",
    "audit.statcheck", "audit.context", "audit.duplicates",
];

fn input_integer(input: &Value, key: &str, capability: &str) -> Result<i64> {
    input.get(key).and_then(Value::as_i64).ok_or_else(|| EngineError::new(
        format!("{capability} needs an integer `{key}` input"),
        "the sample size or count drives the exact arithmetic.",
        format!("pass --input '{{\"{key}\": 30}}'")))
}

fn input_optional_f64(input: &Value, key: &str) -> Option<f64> {
    input.get(key).and_then(Value::as_f64)
}

fn series_values(input: &Value, capability: &str) -> Result<Vec<f64>> {
    if let Some(items) = input.get("values").and_then(Value::as_array) {
        if items.is_empty() {
            return Err(EngineError::new(format!("{capability} needs at least one value"),
                "an empty series has no summary, bins or chart.",
                "pass --input '{\"values\": [1, 2, 3]}'"));
        }
        let mut values = Vec::with_capacity(items.len());
        for item in items {
            let value = item.as_f64().ok_or_else(|| EngineError::new(
                format!("{capability} `values` entries must be numbers"),
                "a mixed or textual array cannot be summarized as a numeric series.",
                "pass only finite numbers in `values`, or pass text with `text`/`chunks`."))?;
            if !value.is_finite() {
                return Err(EngineError::new(format!("{capability} values must be finite"),
                    "NaN and infinity cannot enter a summary or histogram.",
                    "remove non-finite values from the input."));
            }
            values.push(value);
        }
        return Ok(values);
    }
    let chunks: Vec<String> = if let Some(text) = input.get("text").and_then(Value::as_str) {
        vec![text.to_string()]
    } else if let Some(items) = input.get("chunks").and_then(Value::as_array) {
        let mut chunks = Vec::with_capacity(items.len());
        for item in items {
            chunks.push(item.as_str().ok_or_else(|| EngineError::new(
                format!("{capability} `chunks` entries must be strings"),
                "each chunk is one text block of numbers or lines.",
                "pass --input '{\"text\": \"1 2 3\"}' or an array of strings in `chunks`."))?.to_string());
        }
        chunks
    } else {
        return Err(EngineError::new(
            format!("{capability} needs `values`, `text` or `chunks`"),
            "numeric series capabilities read an array of numbers or text to parse.",
            "pass --input '{\"values\": [1, 2, 3]}' or --input '{\"text\": \"1 2 3\"}'"));
    };
    let field = input.get("field").and_then(Value::as_u64).map(|value| value as usize);
    let delimiter = input.get("delimiter").and_then(Value::as_str);
    crate::series::parse_numbers(&chunks, field, delimiter)
}

fn input_text(input: &Value, capability: &str, keys: &[&str]) -> Result<String> {
    for key in keys {
        if let Some(value) = input.get(*key) {
            if let Some(text) = value.as_str() {
                if !text.trim().is_empty() {
                    return Ok(text.to_string());
                }
            }
        }
    }
    let names = keys.iter().map(|key| format!("`{key}`")).collect::<Vec<_>>().join(" or ");
    Err(EngineError::new(
        format!("{capability} needs a non-empty {names} input"),
        format!("accepted input field(s): {}. An absent or empty field would silently return an empty result.", keys.join(", ")),
        format!("pass --input '{{\"{}\": \"...\"}}'", keys[0])))
}

fn input_array<'a>(input: &'a Value, capability: &str, keys: &[&str]) -> Result<&'a Vec<Value>> {
    for key in keys {
        if let Some(value) = input.get(*key) {
            if let Some(items) = value.as_array() {
                return Ok(items);
            }
        }
    }
    let names = keys.iter().map(|key| format!("`{key}`")).collect::<Vec<_>>().join(" or ");
    Err(EngineError::new(
        format!("{capability} needs an array input named {names}"),
        format!("accepted input field(s): {}. Other field names are ignored.", keys.join(", ")),
        format!("pass --input '{{\"{}\": [...]}}'", keys[0])))
}

/// Execute one retained capability through the single engine entry point.
pub fn execute(capability: &str, input: &Value) -> Result<Value> {
    match capability {
        // catalog — literature identity rules
        "catalog.normalize" => {
            let value = input_text(input, capability, &["text"])?;
            Ok(json!({"value": lattice::normalize_text(&value)}))
        }
        "catalog.study-type" => {
            let explicit = input.get("study_type").and_then(Value::as_str)
                .filter(|value| !value.trim().is_empty())
                .or_else(|| input.get("text").and_then(Value::as_str)
                    .filter(|value| !value.trim().is_empty()));
            let title = field(input, "title");
            let abstract_text = field(input, "abstract");
            let value = if let Some(raw) = explicit {
                lattice::normalize_study_type(raw)
            } else if !title.trim().is_empty() || !abstract_text.trim().is_empty() {
                lattice::infer_study_type(&title, &abstract_text)
            } else {
                return Err(EngineError::new(
                    "catalog.study-type needs a non-empty `study_type`, `text`, `title` or `abstract` input",
                    "normalize a label with `study_type`/`text`, or classify a paper from its `title`/`abstract`.",
                    "pass --input '{\"text\": \"rct\"}' or --input '{\"title\": \"A randomized controlled trial ...\"}'"));
            };
            Ok(json!({"value": value}))
        }
        "catalog.normalize-doi" => {
            let value = input_text(input, capability, &["text", "doi"])?;
            Ok(json!({"value": runtime_sources::normalize_doi(&value)}))
        }
        "catalog.normalize-title" => {
            let value = input_text(input, capability, &["text", "title"])?;
            Ok(json!({"value": runtime_sources::normalize_title(&value)}))
        }
        "catalog.paper-id" => Ok(json!({"value": lattice::paper_id(
            &field(input, "title"), &field(input, "doi"), &field(input, "arxiv"))?})),
        // candidate — design, safety and screen verdicts
        "candidate.rules" => {
            let compound = input.get("compound").unwrap_or(input);
            Ok(Value::Array(rules::evaluate(compound)))
        }
        "candidate.screen" => {
            let compounds = input_array(input, capability, &["compounds", "items"])?;
            let ranked = screen::screen_compounds(compounds);
            let summary = screen::summarize(&ranked);
            Ok(json!({"screen": ranked, "summary": summary}))
        }
        "candidate.noael-hed" => {
            let noael = input.get("noael").and_then(Value::as_f64).ok_or_else(|| EngineError::new(
                "candidate.noael-hed needs a numeric `noael` input",
                "the NOAEL in mg/kg is the basis of the human equivalent dose.",
                "pass --input '{\"noael\": 10, \"species\": \"rat\"}'"))?;
            Ok(json!({"value": safety::noael_hed(
                noael, &field(input, "species"), number(input, "km", safety::HUMAN_KM))?}))
        }
        // bridge — Gaussian/fluid primitives
        "bridge.primitives" => Ok(json!({
            "diffusivity": bridge::diffusivity(number(input, "hbar", 1.0), number(input, "mass", 1.0))?,
            "horizon": bridge::horizon(number(input, "omega", 1.0))?,
        })),
        // corpus — bibliography parsing helpers
        "corpus.citations" => {
            let value = input_text(input, capability, &["text"])?;
            Ok(Value::Array(corpus_helpers::atiflar(&value).into_iter().map(Value::from).collect()))
        }
        "corpus.duplicates" => {
            let sources = input_array(input, capability, &["sources", "records", "items"])?;
            let limit = input.get("limit").and_then(Value::as_u64).map(|v| v as usize);
            Ok(runtime_sources::duplicate_sources(sources, limit)?)
        }
        // series — numeric summaries, histograms, box plots and terminal charts
        "series.summary" => {
            let values = series_values(input, capability)?;
            let percentiles: Option<Vec<f64>> = input.get("percentiles").and_then(Value::as_array)
                .map(|items| items.iter().filter_map(Value::as_f64).collect());
            let summary = crate::series::summarize(&values, percentiles.as_deref())?;
            Ok(json!({"summary": summary.as_dict(), "table": crate::series::stats_table(&summary)}))
        }
        "series.histogram" => {
            let values = series_values(input, capability)?;
            let bins = input.get("bins").and_then(Value::as_u64).unwrap_or(10) as usize;
            let width = input.get("width").and_then(Value::as_u64).unwrap_or(40) as usize;
            let ascii_only = input.get("ascii_only").and_then(Value::as_bool).unwrap_or(false);
            let histogram = crate::series::build_histogram(&values, bins)?;
            let rendered = crate::series::render_histogram(&histogram, width, ascii_only)?;
            Ok(json!({"edges": histogram.edges, "counts": histogram.counts, "rendered": rendered}))
        }
        "series.boxplot" => {
            let values = series_values(input, capability)?;
            let width = input.get("width").and_then(Value::as_u64).unwrap_or(40) as usize;
            let ascii_only = input.get("ascii_only").and_then(Value::as_bool).unwrap_or(false);
            let boxplot = crate::series::build_boxplot(&values)?;
            let rendered = crate::series::render_box(&boxplot, width, ascii_only)?;
            Ok(json!({"minimum": boxplot.minimum, "q1": boxplot.q1, "median": boxplot.median,
                "q3": boxplot.q3, "maximum": boxplot.maximum, "rendered": rendered}))
        }
        "series.sparkline" => {
            let values = series_values(input, capability)?;
            let width = input.get("width").and_then(Value::as_u64).unwrap_or(20) as usize;
            let ascii_only = input.get("ascii_only").and_then(Value::as_bool).unwrap_or(false);
            Ok(json!({"rendered": crate::series::sparkline(&values, width, ascii_only)?}))
        }
        "series.bars" => {
            let values = series_values(input, capability)?;
            let width = input.get("width").and_then(Value::as_u64).unwrap_or(40) as usize;
            let ascii_only = input.get("ascii_only").and_then(Value::as_bool).unwrap_or(false);
            Ok(json!({"rendered": crate::series::bar_chart(&values, width, ascii_only)?}))
        }
        // audit — forensic numerics (GRIM/GRIMMER, statcheck, context guard, duplicate blocks)
        "audit.grim" => {
            let mean = crate::forensics::require_string(input, &["mean", "value"], capability)?;
            let n = input_integer(input, "n", capability)?;
            let granularity = input.get("granularity").and_then(Value::as_i64).unwrap_or(1);
            let location = field(input, "location");
            let n_explicit = input.get("n_explicit").and_then(Value::as_bool).unwrap_or(true);
            let finding = crate::forensics::check_grim(&mean, n, granularity, &location, n_explicit);
            Ok(json!({"finding": finding.map(|f| f.to_json())}))
        }
        "audit.grim-percentage" => {
            let percentage = crate::forensics::require_string(input, &["percentage", "pct", "value"], capability)?;
            let n = input_integer(input, "n", capability)?;
            let location = field(input, "location");
            let n_explicit = input.get("n_explicit").and_then(Value::as_bool).unwrap_or(true);
            let finding = crate::forensics::check_grim_percentage(&percentage, n, &location, n_explicit);
            Ok(json!({"finding": finding.map(|f| f.to_json())}))
        }
        "audit.grimmer" => {
            let mean = crate::forensics::require_string(input, &["mean"], capability)?;
            let sd = crate::forensics::require_string(input, &["sd"], capability)?;
            let n = input_integer(input, "n", capability)?;
            let location = field(input, "location");
            let n_explicit = input.get("n_explicit").and_then(Value::as_bool).unwrap_or(true);
            let finding = crate::forensics::check_grimmer(&mean, &sd, n, &location, n_explicit);
            Ok(json!({"finding": finding.map(|f| f.to_json())}))
        }
        "audit.statcheck" => {
            let stat_type = crate::forensics::require_string(input, &["stat_type", "type"], capability)?;
            let stat = crate::forensics::require_string(input, &["stat", "statistic", "value"], capability)?;
            let p = crate::forensics::require_string(input, &["p", "p_value", "pvalue"], capability)?;
            let df1 = input_optional_f64(input, "df1").unwrap_or(0.0);
            let df2 = input_optional_f64(input, "df2");
            let p_operator = input.get("p_operator").and_then(Value::as_str).unwrap_or("=");
            let one_tailed = input.get("one_tailed_allowed").and_then(Value::as_bool).unwrap_or(false);
            let location = field(input, "location");
            let finding = crate::forensics::check_test_statistic(&stat_type, &stat, &p, df1, df2,
                p_operator, one_tailed, &location);
            Ok(json!({"finding": finding.map(|f| f.to_json())}))
        }
        "audit.context" => {
            let table_caption = field(input, "table_caption");
            let surrounding = field(input, "surrounding_text");
            let paper = field(input, "paper_text");
            if table_caption.trim().is_empty() && surrounding.trim().is_empty() && paper.trim().is_empty() {
                return Err(EngineError::new("audit.context needs caption, surrounding_text or paper_text",
                    "a context guard with no text cannot classify anything.",
                    "pass --input '{\"table_caption\": \"...\", \"surrounding_text\": \"...\"}'"));
            }
            Ok(crate::forensics::assess_table_context(&table_caption, &surrounding, &paper))
        }
        "audit.duplicates" => {
            let tables = input_array(input, capability, &["tables", "items"])?;
            let findings = crate::forensics::detect_duplicate_blocks(tables)?;
            Ok(json!({"findings": findings.iter().map(|f| f.to_json()).collect::<Vec<_>>()}))
        }
        other => Err(EngineError::new(format!("unknown capability: {other}"),
            "capabilities are a closed vocabulary",
            "pass one of catalog.*, candidate.*, bridge.primitives, corpus.*, series.* or audit.*")),
    }
}

pub fn render_report(analysis: &Value) -> String {
    let summary = analysis.get("summary").unwrap_or(&Value::Null);
    let mut lines = vec![
        "# Research Engine — Integrated Candidate Analysis".to_string(),
        String::new(),
        format!("**Program**: {}", field(analysis, "program")),
        String::new(),
        format!("**Verdict**: {}", field(summary, "verdict")),
        format!("Design criteria: {} PASS, {} FAIL, {} UNKNOWN",
            summary.get("passes").and_then(Value::as_u64).unwrap_or(0),
            summary.get("failures").and_then(Value::as_u64).unwrap_or(0),
            summary.get("unknowns").and_then(Value::as_u64).unwrap_or(0)),
        format!("Safety findings: {}", summary.get("safety_findings").and_then(Value::as_u64).unwrap_or(0)),
        String::new(),
        "## Design verdicts".to_string(),
        String::new(),
    ];
    for row in analysis.get("design").and_then(Value::as_array).into_iter().flatten() {
        lines.push(format!("- {}: {} ({})", field(row, "name"), field(row, "status"), field(row, "detail")));
    }
    if let Some(safety) = analysis.get("safety").and_then(Value::as_array) {
        if !safety.is_empty() {
            lines.extend(vec![String::new(), "## Safety qualifications".to_string(), String::new()]);
            for row in safety {
                let status = field(row, "status");
                let findings = field(row, "findings");
                let qualification = if status.is_empty() {
                    "UNKNOWN".to_string()
                } else if findings.is_empty() {
                    status
                } else {
                    format!("{status} - {findings}")
                };
                lines.push(format!("- {}: {qualification}", field(row, "compound_id")));
            }
        }
    }
    lines.join("\n")
}
