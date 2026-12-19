//! Evidence synthesis: graph-derived consensus and generated reports (G-006).

use std::collections::BTreeSet;

use rusqlite::{params, Connection};
use serde_json::{json, Value};

use crate::core::{get_research, research_counts};
use crate::error::{EngineError, Result};
use crate::markdown::{bullet, code, sanitize};
use crate::runtime_screening::SCREENING_STATUSES;
use crate::util::query_json;

fn cell(text: &str, width: usize) -> String {
    crate::markdown::cell(text, width)
}

fn field(value: &Value, name: &str) -> String {
    value.get(name).and_then(Value::as_str).unwrap_or("").to_string()
}

pub const LIMITS: &[&str] = &[
    "PROVEN records an evidence path and a named kill test; it is not a machine-checked proof.",
    "Consensus is a display heuristic over recorded stances; it never changes a verdict.",
    "Numeric evidence is current only while its verified run matches the engine code, declared inputs and command.",
    "UNKNOWN records that the evidence is missing; it never counts as support.",
    "A numeric test without a negative control has not shown that it can fail.",
    "A kill-test run labelled stale no longer matches the engine code, command or inputs; PROVEN verdicts are not auto-downgraded by that change.",
    "Sources are registered explicitly; the engine performs no literature crawling.",
    "Single-writer SQLite; concurrent authorship is out of scope.",
];

const WEIGHTS: &[(&str, f64)] = &[
    ("PROVEN", 1.0), ("NUMERIC", 0.9), ("UNKNOWN", 0.0), ("UNVERIFIED", 0.4),
    ("FALSIFIED", 0.0), ("RETRACTED", 0.0), ("INVALIDATED", 0.0),
];
const COVERED: &[&str] = &["PROVEN", "NUMERIC", "FALSIFIED"];

pub fn stances(conn: &Connection, question_id: &str) -> Result<Vec<(String, String, Value)>> {
    let rows = query_json(conn,
        "SELECT e.rel AS stance, c.* FROM edge e JOIN claim c ON c.id=e.src_id WHERE e.src_kind='claim' AND e.dst_kind='question' AND e.dst_id=?1 AND e.rel IN ('supports','contradicts','answers','mentions') ORDER BY c.id",
        params![question_id])?;
    Ok(rows.into_iter().map(|row| (field(&row, "id"), field(&row, "stance"), row)).collect())
}

pub fn consensus(conn: &Connection, question_id: &str) -> f64 {
    let mut support = 0.0;
    let mut against = 0.0;
    for (_id, rel, row) in stances(conn, question_id).unwrap_or_default() {
        let status = field(&row, "status");
        let weight = WEIGHTS.iter().find(|(s, _)| *s == status).map(|(_, w)| *w).unwrap_or(0.0)
            * row.get("confidence").and_then(Value::as_f64).unwrap_or(0.0);
        // `answers` states the conclusion but carries no polarity of its own: a
        // null answer ("no significant effect") is common, so only an explicit
        // `supports` stance counts toward positive consensus.
        if rel == "supports" { support += weight; }
        if rel == "contradicts" { against += weight; }
    }
    let total = support + against;
    if total == 0.0 { 0.0 } else { ((support - against) / total * 10000.0).round() / 10000.0 }
}

pub fn coverage(conn: &Connection, question_id: &str) -> Value {
    let list = stances(conn, question_id).unwrap_or_default();
    let total = list.len();
    let covered = list.iter().filter(|(_, _, row)| COVERED.contains(&field(row, "status").as_str())).count();
    let mut sources = std::collections::HashSet::new();
    for (_, _, row) in &list {
        let source = field(row, "source_id");
        if !source.is_empty() { sources.insert(source); }
    }
    let sufficient = total >= 2 && covered as f64 / total as f64 >= 0.5 && sources.len() != 1;
    json!({"total": total, "covered": covered, "distinct_sources": sources.len(), "sufficient": sufficient})
}

pub fn consensus_display(conn: &Connection, question_id: &str) -> String {
    let detail = coverage(conn, question_id);
    let total = detail.get("total").and_then(Value::as_u64).unwrap_or(0);
    if total == 0 { return "insufficient coverage (no linked claims)".to_string(); }
    if detail.get("sufficient").and_then(Value::as_bool) != Some(true) {
        let covered = detail.get("covered").and_then(Value::as_u64).unwrap_or(0);
        let mut note = format!("{covered}/{total} tested");
        if detail.get("distinct_sources").and_then(Value::as_u64) == Some(1) { note.push_str(", single source"); }
        return format!("insufficient coverage ({note})");
    }
    format!("{:+.4}", consensus(conn, question_id))
}

fn verdict_count(conn: &Connection, research_id: &str) -> i64 {
    conn.query_row(
        "SELECT COUNT(*) FROM verdict WHERE (subject_kind='claim' AND subject_id IN (SELECT id FROM claim WHERE research_id=?1)) OR (subject_kind='hypothesis' AND subject_id IN (SELECT id FROM hypothesis WHERE research_id=?1))",
        params![research_id], |r| r.get(0)).unwrap_or(0)
}

/// Python's `:.4g` general format for the numbers rendered into reports.
fn fmt_g(value: f64, precision: usize) -> String {
    if value == 0.0 { return "0".to_string(); }
    let exponent = value.abs().log10().floor() as i32;
    if exponent < -4 || exponent >= precision as i32 {
        let text = format!("{:.*e}", precision - 1, value);
        let (mantissa, exp) = text.split_once('e').unwrap_or((&text, "0"));
        let mantissa = mantissa.trim_end_matches('0').trim_end_matches('.');
        let exp_value: i32 = exp.parse().unwrap_or(0);
        format!("{mantissa}e{exp_value:+03}")
    } else {
        let decimals = (precision as i32 - 1 - exponent).max(0) as usize;
        let text = format!("{:.*}", decimals, value);
        if text.contains('.') { text.trim_end_matches('0').trim_end_matches('.').to_string() } else { text }
    }
}

fn provenance_cell(_conn: &Connection, row: &Value) -> String {
    let source = field(row, "source_id");
    if field(row, "kind") == "empirical" {
        let locator = field(row, "locator");
        match (source.is_empty(), locator.is_empty()) {
            (false, false) => format!("{source} quote at {locator}"),
            (false, true) => format!("{source} quote"),
            (true, false) => format!("quote at {locator}"),
            (true, true) => "quote with no source".to_string(),
        }
    } else if !field(row, "basis").is_empty() {
        field(row, "basis")
    } else if !source.is_empty() {
        format!("source {source}")
    } else { "-".to_string() }
    .chars().collect()
}

const FUNCTION_WORDS: &[&str] = &[
    "the", "and", "for", "with", "that", "this", "these", "those", "from", "into", "than",
    "then", "such", "not", "but", "while", "because", "were", "was", "are", "is", "has",
    "have", "had", "did", "does", "can", "may", "might", "will", "would", "should", "could",
    "more", "most", "less", "least", "also", "their", "there", "they", "which", "who", "whom",
    "what", "when", "where", "how", "its", "our", "his", "her", "she", "he", "all", "any",
    "both", "each", "few", "some", "only", "own", "same", "too", "very", "just", "about",
    "over", "under", "after", "before", "during", "between", "through", "against", "above",
    "below", "been", "being",
];

fn content_words(text: &str) -> BTreeSet<String> {
    text.split(|c: char| !(c.is_alphanumeric() || c == '\'' || c == '-'))
        .map(|word| word.trim_matches(|c: char| c == '\'' || c == '-').to_lowercase())
        .filter(|word| word.chars().count() >= 3 && !FUNCTION_WORDS.contains(&word.as_str()))
        .collect()
}

/// Contradiction pairs ordered by how much the two assertions overlap, so the
/// most direct conflicts come first. The list is capped when rendered.
fn contradictions(_conn: &Connection, _question_id: &str, stances: &[(String, String, Value)]) -> Vec<(String, String)> {
    let live = |row: &Value| {
        let status = field(row, "status");
        field(row, "superseded_by").is_empty() && status != "RETRACTED" && status != "INVALIDATED"
    };
    // `answers` carries no polarity (see consensus): only explicit `supports`
    // claims can form a contradiction pair with a `contradicts` claim.
    let supports: Vec<&(String, String, Value)> = stances.iter()
        .filter(|(_, rel, row)| rel == "supports" && live(row))
        .collect();
    let against: Vec<&(String, String, Value)> = stances.iter()
        .filter(|(_, rel, row)| rel == "contradicts" && live(row))
        .collect();
    let mut scored: Vec<(usize, String, String)> = Vec::new();
    for a in &supports {
        let left = content_words(&field(&a.2, "text"));
        for b in &against {
            let overlap = left.intersection(&content_words(&field(&b.2, "text"))).count();
            if overlap >= 2 {
                scored.push((overlap, a.0.clone(), b.0.clone()));
            }
        }
    }
    scored.sort_by(|left, right| right.0.cmp(&left.0)
        .then_with(|| left.1.cmp(&right.1)).then_with(|| left.2.cmp(&right.2)));
    scored.into_iter().map(|(_, a, b)| (a, b)).collect()
}

/// Number of contradiction pairs printed inline; the rest are summarised.
const MAX_CONTRADICTION_PAIRS: usize = 8;

/// Maximum claim rows per question table. Answers and contradictions are always
/// listed; supporting rows beyond the remaining budget are counted, not shown.
const MAX_QUESTION_ROWS: usize = 12;

/// A rendered report together with the structured fields it was generated from,
/// so `report --json` consumers do not have to parse the markdown.
pub struct ReportBundle {
    pub text: String,
    pub research: Value,
    pub counts: Value,
    pub findings: Vec<Value>,
}

/// Render a reproducible report; every number comes from the graph.
pub fn report(conn: &Connection, research_ref: &str) -> Result<String> {
    Ok(report_bundle(conn, research_ref)?.text)
}

pub fn report_bundle(conn: &Connection, research_ref: &str) -> Result<ReportBundle> {
    let research = get_research(conn, research_ref)?;
    let rid = field(&research, "id");
    let counts = research_counts(conn, &rid)?;
    let count = |key: &str| counts.get(key).and_then(Value::as_i64).unwrap_or(0);
    if count("claim") > 0 && verdict_count(conn, &rid) == 0 {
        return Err(EngineError::new("report has no answered items",
            "the program records claims but no verdict adjudicates any of them.",
            "record verdicts, or read the work-in-progress with `brief`, `outline` or `scorecard`."));
    }
    let findings = crate::context::findings_for_research(conn, &rid)?;
    let errors = findings.iter().filter(|f| f.get("severity").and_then(Value::as_str) == Some("error")).count();
    let warnings = findings.iter().filter(|f| f.get("severity").and_then(Value::as_str) == Some("warning")).count();
    let mut lines = vec![
        format!("# {}", sanitize(&field(&research, "title"), 200)),
        String::new(),
        format!("**Program:** `{}` (`{}`)  ", rid, field(&research, "slug")),
        format!("**Scope:** {}  ", if field(&research, "scope").is_empty() { "not stated".to_string() } else { sanitize(&field(&research, "scope"), 400) }),
        "**Generated from:** the engine database (no hand-written numbers)".to_string(),
        String::new(),
        "## Inventory".to_string(), String::new(),
        format!("- sources: {}", count("source")),
        format!("- questions: {} ({} open)", count("question"), count("open_questions")),
        format!("- claims: {}", count("claim")),
        format!("- hypotheses: {}", count("hypothesis")),
        format!("- kill tests: {}", count("killtest")),
        format!("- integrity: {errors} error(s), {warnings} warning(s)"),
        String::new(),
    ];
    if count("claim_history") > 0 {
        if let Some(position) = lines.iter().position(|line| line.starts_with("- claims: ")) {
            lines.insert(position + 1, format!("- claims superseded: {}", count("claim_history")));
        }
    }
    // A closed question is the program's conclusion; state it before the detail.
    // Any live answer is shown, including an UNKNOWN one, so a recorded
    // "not established" is visible instead of vanishing from the report.
    let answered = query_json(conn, "SELECT q.id AS question_id, q.text AS question_text, \
        c.id AS claim_id, c.text AS claim_text, c.status AS claim_status, c.confidence AS confidence \
        FROM question q \
        JOIN claim c ON c.research_id = q.research_id \
        AND c.status NOT IN ('RETRACTED','INVALIDATED') \
        AND (c.superseded_by IS NULL OR c.superseded_by = '') \
        JOIN edge e ON e.src_kind='claim' AND e.src_id=c.id \
        AND e.dst_kind='question' AND e.dst_id=q.id AND e.rel='answers' \
        WHERE q.research_id=?1 AND q.status='closed' ORDER BY q.id, c.id", params![rid])?;
    if !answered.is_empty() {
        lines.extend([
            "## Answers".to_string(),
            String::new(),
            "Each closed question with the live claim recorded as its answer.".to_string(),
            String::new(),
        ]);
        for row in &answered {
            lines.push(format!("### {}: {}", field(row, "question_id"),
                cell(&field(row, "question_text"), 160)));
            lines.push(String::new());
            lines.push(format!("- **answer** `{}` [{}] (confidence {:.2}): {}", field(row, "claim_id"),
                field(row, "claim_status"),
                row.get("confidence").and_then(Value::as_f64).unwrap_or(0.0),
                field(row, "claim_text")));
            lines.push(String::new());
        }
    }
    let flow = crate::context::prisma_flow(conn, Some(&rid))?;
    if flow.get("total").and_then(Value::as_i64).unwrap_or(0) > 0 {
        lines.extend(["## Source screening".to_string(), String::new()]);
        // PRISMA counts are cumulative: `identified` is every registered source,
        // not just those still sitting in the identified bucket.
        let funnel = flow.get("funnel").cloned().unwrap_or(Value::Null);
        let funnel_count = |key: &str| funnel.get(key).and_then(Value::as_i64).unwrap_or(0);
        lines.push(format!(
            "PRISMA flow: identified {} -> screened {} -> excluded {} -> included {} ({:.2}%).",
            funnel_count("identified"), funnel_count("screened"), funnel_count("excluded"),
            funnel_count("included"),
            flow.get("included_fraction").and_then(Value::as_f64).unwrap_or(0.0) * 100.0));
        lines.push(String::new());
        let counts = flow.get("counts").and_then(Value::as_object).cloned().unwrap_or_default();
        let headers: Vec<&str> = SCREENING_STATUSES.to_vec();
        lines.push(format!("| {} | included fraction |", headers.join(" | ")));
        lines.push(format!("| {} |", vec!["---"; headers.len() + 1].join(" | ")));
        let values: Vec<String> = headers.iter()
            .map(|status| counts.get(*status).and_then(Value::as_i64).unwrap_or(0).to_string())
            .collect();
        lines.push(format!("| {} | {:.2}% |", values.join(" | "),
            flow.get("included_fraction").and_then(Value::as_f64).unwrap_or(0.0) * 100.0));
        lines.push(String::new());
        let reasons = flow.get("reasons").and_then(Value::as_object).cloned().unwrap_or_default();
        if !reasons.is_empty() {
            let parts: Vec<String> = reasons.iter().map(|(name, value)|
                format!("{} ({})", cell(name, 160), value.as_i64().unwrap_or(0))).collect();
            lines.push(format!("Exclusions: {}", parts.join(", ")));
            lines.push(String::new());
        }
    }
    let sources = query_json(conn, "SELECT * FROM source WHERE research_id=?1 \
        ORDER BY COALESCE(year, 9999), id", params![rid])?;
    if !sources.is_empty() {
        lines.extend([
            "## Sources".to_string(),
            String::new(),
            "Every registered source, including screened-out ones, so the bibliography keeps the full record.".to_string(),
            String::new(),
            "| Id | Year | Title | Identifier | Screening |".to_string(),
            "|---|---|---|---|---|".to_string(),
        ]);
        for row in &sources {
            let year = row.get("year").and_then(Value::as_i64)
                .map(|year| year.to_string()).unwrap_or_else(|| "-".to_string());
            let doi = field(row, "doi");
            let url = field(row, "url");
            let identifier = if !doi.is_empty() {
                format!("doi:{}", cell(&doi, 120))
            } else if !url.is_empty() {
                cell(&url, 120)
            } else {
                "no DOI or URL".to_string()
            };
            let screening = field(row, "screening");
            let reason = field(row, "screening_reason");
            let mut screening = if reason.is_empty() { screening } else { format!("{screening} ({reason})") };
            // A flagged or retracted work must be visible next to the citation,
            // not only in `check`; the screening column alone hides it.
            let status = field(row, "status");
            if !status.is_empty() && status != "active" {
                screening.push_str(&format!("; status: {status}"));
            }
            lines.push(format!("| {} | {} | {} | {} | {} |", field(row, "id"), year,
                cell(&field(row, "title"), 140), identifier, cell(&screening, 80)));
        }
        lines.push(String::new());
    }
    lines.extend(["## Questions".to_string(), String::new()]);
    let questions = query_json(conn, "SELECT * FROM question WHERE research_id=?1 ORDER BY id", params![rid])?;
    if questions.is_empty() { lines.push("_No questions recorded._".to_string()); }
    for question in &questions {
        let qid = field(question, "id");
        let stance_rows = stances(conn, &qid)?;
        lines.extend([
            format!("### {qid}: {}", bullet(&field(question, "text"), 160)),
            String::new(),
            format!("- status: {}", field(question, "status")),
            format!("- consensus: {} (support vs contradiction, weighted)", consensus_display(conn, &qid)),
            format!("- evidence: {} claim(s)", stance_rows.len()),
            String::new(),
        ]);
        if stance_rows.is_empty() {
            lines.push("_No claim is linked to this question._".to_string());
        } else {
            lines.extend([
                "| Claim | Stance | Status | Confidence | Assertion | Provenance |".to_string(),
                "|---|---|---|---|---|---|".to_string(),
            ]);
            // The report is a synthesis, not a dump: answers and counter-evidence
            // are always listed, while supporting rows are capped and the withheld
            // count disclosed, so growth stays readable without hiding a conclusion
            // or a falsification.
            let must_show = |rel: &str| rel == "answers" || rel == "contradicts";
            let support_count = stance_rows.iter().filter(|(_, rel, _)| !must_show(rel)).count();
            let support_budget = MAX_QUESTION_ROWS.saturating_sub(
                stance_rows.iter().filter(|(_, rel, _)| must_show(rel)).count());
            let mut supports_shown = 0usize;
            let mut omitted = 0usize;
            for (claim_id, rel, row) in &stance_rows {
                if !must_show(rel) {
                    if supports_shown >= support_budget {
                        omitted += 1;
                        continue;
                    }
                    supports_shown += 1;
                }
                lines.push(format!("| {} | {} | {} | {:.2} | {} | {} |", claim_id, rel,
                    field(row, "status"), row.get("confidence").and_then(Value::as_f64).unwrap_or(0.0),
                    cell(&field(row, "text"), 160), cell(&provenance_cell(conn, row), 160)));
            }
            if omitted > 0 {
                lines.push(String::new());
                lines.push(format!("_{omitted} of {support_count} supporting claim(s) omitted from this table \
for length; every claim is listed by `outline {rid}` and `claim list --research {rid}`._"));
            }
            lines.push(String::new());
        }
        let pairs = contradictions(conn, &qid, &stance_rows);
        if !pairs.is_empty() {
            let shown = pairs.len().min(MAX_CONTRADICTION_PAIRS);
            let names: Vec<String> = pairs.iter().take(shown)
                .map(|(a, b)| format!("{a} vs {b}")).collect();
            let mut line = format!("**Contradictions:** {}", names.join(", "));
            if pairs.len() > shown {
                line.push_str(&format!(" ({} more pair(s) with weaker overlap; see `analysis contradictions`)",
                    pairs.len() - shown));
            }
            lines.push(line);
            lines.push(String::new());
        }
    }
    let gap_rows = query_json(conn, "SELECT * FROM claim WHERE research_id=?1 AND status='UNKNOWN' \
        AND (superseded_by IS NULL OR superseded_by='') ORDER BY id", params![rid])?;
    if !gap_rows.is_empty() {
        lines.extend([
            "## Evidence gaps".to_string(),
            String::new(),
            format!("{} live claim(s) record what evidence is missing.", gap_rows.len()),
            String::new(),
            "| Claim | Question | Assertion | What is missing |".to_string(),
            "|---|---|---|---|".to_string(),
        ]);
        for row in &gap_rows {
            let cid = field(row, "id");
            let owner = query_json(conn, "SELECT q.id, q.text FROM edge e JOIN question q \
                ON q.id=e.dst_id WHERE e.src_kind='claim' AND e.src_id=?1 \
                AND e.dst_kind='question' ORDER BY q.id LIMIT 1", params![cid])?;
            let question = owner.first()
                .map(|q| format!("{}: {}", field(q, "id"), cell(&field(q, "text"), 80)))
                .unwrap_or_else(|| "-".to_string());
            let notes = query_json(conn, "SELECT evidence FROM verdict WHERE subject_kind='claim' \
                AND subject_id=?1 AND status='UNKNOWN' ORDER BY at DESC, id DESC LIMIT 1",
                params![cid])?;
            let missing = notes.first().map(|v| field(v, "evidence"))
                .filter(|evidence| !evidence.trim().is_empty())
                .unwrap_or_else(|| "reason not recorded".to_string());
            lines.push(format!("| {} | {} | {} | {} |", cid, question,
                cell(&field(row, "text"), 120), cell(&missing, 200)));
        }
        lines.push(String::new());
    }
    lines.extend(["## Hypotheses".to_string(), String::new()]);
    let hypotheses = query_json(conn, "SELECT * FROM hypothesis WHERE research_id=?1 ORDER BY id", params![rid])?;
    if hypotheses.is_empty() { lines.push("_No hypotheses pre-registered._".to_string()); }
    for row in &hypotheses {
        let hid = field(row, "id");
        let resolved = matches!(field(row, "status").as_str(), "REFUTED" | "SUPPORTED");
        // A resolved hypothesis states its decisive rationale in full; an open one
        // is capped so the report stays readable while the register is large.
        let recorded_note = if resolved {
            field(row, "outcome_note")
        } else {
            bullet(&field(row, "outcome_note"), 400)
        };
        let evidence = query_json(conn,
            "SELECT evidence FROM verdict WHERE subject_kind='hypothesis' AND subject_id=?1 \
             AND trim(evidence)<>'' ORDER BY id DESC LIMIT 1", params![hid])?
            .into_iter().next().map(|row| field(&row, "evidence"))
            .unwrap_or_default();
        // Agents often record the rationale as verdict evidence without --note.
        // Show that evidence on the note line instead of a bare "-" and avoid
        // printing the same text twice.
        let evidence_is_note = recorded_note.is_empty() && !evidence.is_empty();
        let note = if evidence_is_note { cell(&evidence, 400) } else { recorded_note };
        lines.extend([
            format!("### {}: {}", hid, bullet(&field(row, "statement"), 160)),
            String::new(),
            format!("- status: {}", field(row, "status")),
            format!("- question: {}", {
                let owner = field(row, "question_id");
                if owner.is_empty() { "none".to_string() } else { owner }
            }),
            format!("- confidence: {:.2}", row.get("confidence").and_then(Value::as_f64).unwrap_or(0.0)),
            format!("- registered: {}", field(row, "registered_at")),
            format!("- verification criterion: {}", bullet(&field(row, "criterion"), 400)),
            format!("- outcome note: {}", if note.is_empty() { "-".to_string() } else { note }),
        ]);
        if !evidence.is_empty() && !evidence_is_note {
            lines.push(format!("- outcome evidence: {}", cell(&evidence, 400)));
        }
        lines.push(String::new());
    }
    let calibration = crate::calibration::summary(conn, &rid, 10)?;
    if calibration.get("counts").and_then(|c| c.get("resolved")).and_then(Value::as_i64).unwrap_or(0) > 0 {
        lines.extend(["### Hypothesis calibration".to_string(), String::new()]);
        let counts_obj = calibration.get("counts").unwrap();
        lines.push(format!("- resolved: {} of {} (coverage {:.0}%)",
            counts_obj.get("resolved").and_then(Value::as_i64).unwrap_or(0),
            counts_obj.get("total").and_then(Value::as_i64).unwrap_or(0),
            calibration.get("coverage").and_then(Value::as_f64).unwrap_or(0.0) * 100.0));
        let skill = match calibration.get("skill") {
            Some(Value::Null) | None => "n/a".to_string(),
            Some(value) => format!("{:+.4}", value.as_f64().unwrap_or(0.0)),
        };
        for key in ["brier", "log_loss", "brier_baseline"] {
            let _ = key;
        }
        lines.push(format!("- Brier: {:.4}; log loss: {:.4}; baseline Brier: {:.4}; skill: {}",
            calibration.get("brier").and_then(Value::as_f64).unwrap_or(0.0),
            calibration.get("log_loss").and_then(Value::as_f64).unwrap_or(0.0),
            calibration.get("brier_baseline").and_then(Value::as_f64).unwrap_or(0.0), skill));
        for bin in calibration.get("bins").and_then(Value::as_array).into_iter().flatten() {
            if bin.get("n").and_then(Value::as_i64).unwrap_or(0) == 0 { continue; }
            lines.push(format!("- bin {:.1}-{:.1}: n={}, predicted {:.2}, observed {:.2}, gap {:+.2}",
                bin.get("low").and_then(Value::as_f64).unwrap_or(0.0),
                bin.get("high").and_then(Value::as_f64).unwrap_or(0.0),
                bin.get("n").and_then(Value::as_i64).unwrap_or(0),
                bin.get("mean_confidence").and_then(Value::as_f64).unwrap_or(0.0),
                bin.get("observed").and_then(Value::as_f64).unwrap_or(0.0),
                bin.get("gap").and_then(Value::as_f64).unwrap_or(0.0)));
        }
        for warning in calibration.get("warnings").and_then(Value::as_array).into_iter().flatten() {
            lines.push(format!("- warning: {}", warning.as_str().unwrap_or("")));
        }
        lines.push(String::new());
    }
    lines.extend(["## Kill tests".to_string(), String::new()]);
    let tests = query_json(conn, "SELECT * FROM killtest WHERE research_id=?1 ORDER BY id", params![rid])?;
    if tests.is_empty() {
        lines.push("_No executable kill tests._".to_string());
    } else {
        lines.extend(["| Test | Target | Command | Control | Latest run |".to_string(), "|---|---|---|---|---|".to_string()]);
        for row in &tests {
            let latest = query_json(conn,
                "SELECT * FROM test_run WHERE test_id=?1 AND role='main' ORDER BY id DESC LIMIT 1",
                params![field(row, "id")])?.into_iter().next();
            let binding = crate::killtest::binding(row).ok();
            let outcome = match latest {
                None => "never run".to_string(),
                Some(run) => {
                    let matches_binding = binding.as_ref().map(|binding|
                        field(binding, "command_sha256") == field(&run, "command_sha256")
                            && field(binding, "code_sha256") == field(&run, "code_sha256")
                            && field(binding, "inputs_sha256") == field(&run, "inputs_sha256")
                    ).unwrap_or(false);
                    let suffix = if matches_binding { "" } else { " — stale" };
                    format!("{} (exit {}){}",
                        if run.get("passed").and_then(Value::as_i64) == Some(1) { "PASS" } else { "FAIL" },
                        run.get("exit_code").and_then(Value::as_i64).unwrap_or(0), suffix)
                }
            };
            let target = if !field(row, "claim_id").is_empty() { field(row, "claim_id") } else { field(row, "hypothesis_id") };
            let control = if field(row, "control_command").is_empty() { "none" } else { "declared" };
            lines.push(format!("| {} | {} | `{}` | {} | {} |", field(row, "id"), target,
                code(&field(row, "command"), 160), control, outcome));
        }
        lines.push(String::new());
    }
    lines.extend(["## Measurements".to_string(), String::new()]);
    let measured = query_json(conn, &(
        "SELECT claim_id, group_label, COUNT(*) AS n, AVG(value) AS mean, MIN(value) AS low, MAX(value) AS high,"
        .to_owned() + " GROUP_CONCAT(DISTINCT protocol_id) AS protocols, GROUP_CONCAT(DISTINCT unit) AS units,"
        + " GROUP_CONCAT(DISTINCT instrument_id) AS instruments, GROUP_CONCAT(DISTINCT provenance_class) AS classes"
        + " FROM observation WHERE research_id=?1 AND voided=0 GROUP BY claim_id, group_label ORDER BY claim_id, group_label"),
        params![rid])?;
    let main_rows: Vec<&Value> = measured.iter().filter(|r| !field(r, "classes").contains("self_reported")).collect();
    let self_rows: Vec<&Value> = measured.iter().filter(|r| field(r, "classes").contains("self_reported")).collect();
    if measured.is_empty() {
        lines.push("_No observations recorded._".to_string());
    } else {
        let header = [
            "| Claim | Group | n | min | mean | max | Protocol | Unit | Instrument | Class |".to_string(),
            "|---|---|---|---|---|---|---|---|---|---|".to_string(),
        ];
        if !main_rows.is_empty() {
            lines.extend(header.iter().cloned());
            for row in &main_rows { lines.push(measurement_row(row, false)); }
        }
        if !self_rows.is_empty() {
            lines.extend(["".to_string(), "### Self-reported measurements".to_string(), String::new()]);
            lines.extend(header.iter().cloned());
            for row in &self_rows { lines.push(measurement_row(row, true)); }
        }
        let events = query_json(conn,
            "SELECT subject, kind, at, detail FROM event WHERE research_id=?1 AND kind IN ('claim.stats','claim.trend') ORDER BY id",
            params![rid])?;
        let mut seen: Vec<(String, Value)> = Vec::new();
        for row in events {
            let subject = field(&row, "subject");
            if let Some(entry) = seen.iter_mut().find(|(id, _)| *id == subject) { entry.1 = row; }
            else { seen.push((subject, row)); }
        }
        seen.sort_by(|a, b| a.0.cmp(&b.0));
        for (claim_id, row) in &seen {
            lines.push(format!("- {} last {} at {}: {}", claim_id, field(row, "kind"), field(row, "at"),
                bullet(&field(row, "detail"), 200)));
        }
        lines.push(String::new());
    }
    lines.extend(["## Audit".to_string(), String::new()]);
    if findings.is_empty() { lines.push("_No integrity findings._".to_string()); }
    for finding in &findings {
        lines.push(format!("- **{} {}** `{}`: {}", field(finding, "severity").to_uppercase(),
            field(finding, "code"), field(finding, "subject"), sanitize(&field(finding, "message"), 400)));
    }
    lines.extend(["".to_string(), "## Limits".to_string(), String::new()]);
    for limit in LIMITS { lines.push(format!("- {limit}")); }
    Ok(ReportBundle { text: lines.join("\n") + "\n", research, counts, findings })
}

fn measurement_row(row: &Value, self_reported: bool) -> String {
    let class = field(row, "classes");
    let class_cell = if self_reported { class } else if class.is_empty() { "-".to_string() } else { class };
    let protocols = { let v = field(row, "protocols"); if v.is_empty() { "-".to_string() } else { v } };
    let units = { let v = field(row, "units"); if v.is_empty() { "-".to_string() } else { v } };
    let instruments = { let v = field(row, "instruments"); if v.is_empty() { "-".to_string() } else { v } };
    format!("| {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |",
        field(row, "claim_id"), cell(&field(row, "group_label"), 40),
        row.get("n").and_then(Value::as_i64).unwrap_or(0),
        fmt_g(row.get("low").and_then(Value::as_f64).unwrap_or(0.0), 4),
        fmt_g(row.get("mean").and_then(Value::as_f64).unwrap_or(0.0), 4),
        fmt_g(row.get("high").and_then(Value::as_f64).unwrap_or(0.0), 4),
        cell(&protocols, 40), cell(&units, 20), cell(&instruments, 40), class_cell)
}

pub fn scorecard(conn: &Connection, research_ref: &str) -> Result<String> {
    let research = get_research(conn, research_ref)?;
    let order = ["FALSIFIED", "INVALIDATED", "RETRACTED", "UNVERIFIED", "UNKNOWN", "NUMERIC", "PROVEN"];
    let mut rows = query_json(conn,
        "SELECT * FROM claim WHERE research_id=?1 AND (superseded_by IS NULL OR superseded_by='') ORDER BY id",
        params![field(&research, "id")])?;
    rows.sort_by_key(|row| {
        let status = field(row, "status");
        let rank = order.iter().position(|s| *s == status).unwrap_or(99);
        (rank, field(row, "id"))
    });
    let mut lines = vec![format!("# Scorecard: {}", field(&research, "title")), String::new(),
        "| Claim | Status | Confidence | Assertion |".to_string(), "|---|---|---|---|".to_string()];
    if rows.is_empty() {
        lines.push("| - | - | - | no claims |".to_string());
    }
    for row in rows {
        lines.push(format!("| {} | {} | {:.2} | {} |", field(&row, "id"), field(&row, "status"),
            row.get("confidence").and_then(Value::as_f64).unwrap_or(0.0), cell(&field(&row, "text"), 160)));
    }
    Ok(lines.join("\n") + "\n")
}
