//! Lattice paper screening decisions and PRISMA 2020 flow summaries
//! (port of `adapters/lattice/screening.py`).

use rusqlite::{params, Connection};
use serde_json::{json, Value};

use crate::error::{EngineError, Result};
use crate::lattice_repo as repo;
use crate::util::query_json;

pub const SCREENING_STATUSES: &[&str] = &[
    "identified", "screened_in", "screened_out", "included", "excluded",
];

fn field(value: &Value, name: &str) -> String {
    value.get(name).and_then(Value::as_str).unwrap_or("").to_string()
}

fn utc_now() -> String {
    chrono::Utc::now().format("%Y-%m-%dT%H:%M:%S+00:00").to_string()
}

fn clean_paper_id(reference: &str) -> String {
    let trimmed = reference.trim();
    trimmed.strip_prefix("paper:").unwrap_or(trimmed).to_string()
}

fn html_escape(text: &str) -> String {
    text.replace('&', "&amp;").replace('<', "&lt;").replace('>', "&gt;")
        .replace('"', "&quot;").replace('\'', "&#39;")
}

/// Record or update a screening decision for a paper in the knowledge graph.
pub fn record_screening_decision(
    conn: &Connection,
    paper_ref: &str,
    status: &str,
    reason: &str,
    notes: &str,
) -> Result<Value> {
    let clean_id = clean_paper_id(paper_ref);
    if clean_id.is_empty() {
        return Err(EngineError::new("screening needs a paper reference",
            "cannot screen a nonexistent paper", "pass an existing paper reference or id"));
    }
    let paper = repo::get_paper(conn, &clean_id)?;
    let paper_id = field(&paper, "id");
    let norm_status = status.trim().to_lowercase();
    if !SCREENING_STATUSES.contains(&norm_status.as_str()) {
        return Err(EngineError::new(format!("unknown screening status '{status}'"),
            format!("status must be one of {}", SCREENING_STATUSES.join(", ")),
            "choose a valid screening status"));
    }
    let mut clean_reason = reason.trim().to_string();
    if (norm_status == "screened_out" || norm_status == "excluded") && clean_reason.is_empty() {
        clean_reason = "other".to_string();
    }
    let now = utc_now();
    let decision = json!({
        "paper_id": paper_id,
        "status": norm_status,
        "reason": clean_reason,
        "notes": notes.trim(),
        "screened_at": now,
    });
    let tx = conn.unchecked_transaction()?;
    tx.execute(
        "INSERT OR REPLACE INTO screening (paper_id, status, reason, notes, screened_at) VALUES (?1,?2,?3,?4,?5)",
        params![paper_id, norm_status, clean_reason, notes.trim(), now],
    )?;
    tx.execute("INSERT INTO events(at, action, payload) VALUES (?1, 'screen_paper', ?2)",
        params![now, serde_json::to_string(&decision)?])?;
    tx.commit()?;
    Ok(decision)
}

/// Retrieve the current screening decision for a paper, if recorded.
pub fn get_screening_decision(conn: &Connection, paper_ref: &str) -> Result<Option<Value>> {
    let clean_id = clean_paper_id(paper_ref);
    Ok(query_json(conn, "SELECT * FROM screening WHERE paper_id=?1", params![clean_id])?
        .into_iter().next())
}

/// List recorded screening decisions, optionally filtered by status.
pub fn list_screening_decisions(conn: &Connection, status: Option<&str>) -> Result<Vec<Value>> {
    match status.map(str::trim).filter(|item| !item.is_empty()) {
        Some(status) => query_json(conn,
            "SELECT * FROM screening WHERE status=?1 ORDER BY screened_at DESC",
            params![status.to_lowercase()]),
        None => query_json(conn, "SELECT * FROM screening ORDER BY screened_at DESC", []),
    }
}

/// Aggregate counts and exclusion reasons adhering to PRISMA 2020.
pub fn compute_prisma_flow(conn: &Connection) -> Result<Value> {
    use std::collections::{BTreeMap, BTreeSet};
    let paper_rows = query_json(conn, "SELECT id FROM papers", [])?;
    let total_identified = paper_rows.len() as i64;
    let decisions = query_json(conn, "SELECT paper_id, status, reason FROM screening", [])?;
    let mut decisions_by_id: BTreeMap<String, Value> = BTreeMap::new();
    for row in &decisions {
        decisions_by_id.insert(field(row, "paper_id"), row.clone());
    }
    let papers_with_claims: BTreeSet<String> = query_json(conn, "SELECT DISTINCT paper_id FROM claims", [])?
        .into_iter().map(|row| field(&row, "paper_id")).collect();
    let mut screened_out_reasons: BTreeMap<String, i64> = BTreeMap::new();
    let mut excluded_reasons: BTreeMap<String, i64> = BTreeMap::new();
    let mut screened_out_count = 0i64;
    let mut excluded_count = 0i64;
    let mut included_count = 0i64;
    for row in &paper_rows {
        let pid = field(row, "id");
        match decisions_by_id.get(&pid) {
            Some(decision) => {
                let status = field(decision, "status");
                let reason = {
                    let value = field(decision, "reason");
                    if value.is_empty() { "other".to_string() } else { value }
                };
                match status.as_str() {
                    "screened_out" => {
                        screened_out_count += 1;
                        *screened_out_reasons.entry(reason).or_insert(0) += 1;
                    }
                    "excluded" => {
                        excluded_count += 1;
                        *excluded_reasons.entry(reason).or_insert(0) += 1;
                    }
                    "included" => included_count += 1,
                    _ => {}
                }
            }
            None => {
                if papers_with_claims.contains(&pid) { included_count += 1; }
            }
        }
    }
    let screened_count = total_identified;
    let assessed_count = (screened_count - screened_out_count).max(0);
    Ok(json!({
        "identified": total_identified,
        "duplicates_removed": 0,
        "screened": screened_count,
        "screened_out": screened_out_count,
        "screened_out_reasons": screened_out_reasons,
        "assessed_for_eligibility": assessed_count,
        "excluded": excluded_count,
        "excluded_reasons": excluded_reasons,
        "included": included_count,
    }))
}

fn reason_entries(reasons: &Value) -> Vec<(String, i64)> {
    reasons.as_object().map(|map| {
        map.iter().map(|(key, value)| (key.clone(), value.as_i64().unwrap_or(0))).collect()
    }).unwrap_or_default()
}

fn format_reasons(reasons: &Value) -> String {
    let entries = reason_entries(reasons);
    if entries.is_empty() {
        return "No specific reasons recorded".to_string();
    }
    let joined = entries.iter().take(3).map(|(key, count)| format!("{key}: {count}"))
        .collect::<Vec<_>>().join(", ");
    if entries.len() > 3 { format!("{joined}...") } else { joined }
}

/// Format PRISMA 2020 metrics as a structured Markdown flow report.
pub fn render_prisma_markdown(flow: &Value) -> String {
    let number = |key: &str| flow.get(key).and_then(Value::as_i64).unwrap_or(0);
    let reasons = |key: &str| -> String {
        let entries = reason_entries(flow.get(key).unwrap_or(&Value::Null));
        if entries.is_empty() {
            "    *(none)*".to_string()
        } else {
            entries.iter().map(|(reason, count)| format!("    - {reason}: {count}"))
                .collect::<Vec<_>>().join("\n")
        }
    };
    format!("# PRISMA 2020 Flow Diagram\n\n## 1. Identification\n- **Records identified through database search / ingestion:** {}\n- **Duplicate records removed:** {}\n\n## 2. Screening\n- **Records screened (title / abstract):** {}\n- **Records excluded:** {}\n{}\n\n## 3. Eligibility\n- **Reports assessed for eligibility (full-text):** {}\n- **Reports excluded:** {}\n{}\n\n## 4. Included\n- **New studies included in review:** {}\n",
        number("identified"), number("duplicates_removed"), number("screened"), number("screened_out"),
        reasons("screened_out_reasons"), number("assessed_for_eligibility"), number("excluded"),
        reasons("excluded_reasons"), number("included"))
}

/// Generate a compact PRISMA 2020 flow diagram as SVG. Every dynamic value is HTML-escaped.
pub fn render_prisma_svg(flow: &Value) -> String {
    let number = |key: &str| flow.get(key).and_then(Value::as_i64).unwrap_or(0);
    let mut boxes = String::new();
    let rows: [(&str, String, &str); 5] = [
        ("1. IDENTIFICATION", format!("Records identified: {}", number("identified")), "#38bdf8"),
        ("2. SCREENING", format!("Records screened: {} | Excluded: {}", number("screened"), number("screened_out")), "#38bdf8"),
        ("2. SCREENING", format!("Screened-out reasons: {}", format_reasons(flow.get("screened_out_reasons").unwrap_or(&Value::Null))), "#94a3b8"),
        ("3. ELIGIBILITY", format!("Assessed: {} | Excluded: {}", number("assessed_for_eligibility"), number("excluded")), "#38bdf8"),
        ("4. INCLUDED", format!("Studies included: {}", number("included")), "#22c55e"),
    ];
    for (index, (title, body, color)) in rows.iter().enumerate() {
        let y = 70 + index as i64 * 90;
        let ty = y + 26;
        let by = y + 50;
        boxes.push_str(&format!(
            "<g><rect x=\"40\" y=\"{y}\" width=\"700\" height=\"70\" rx=\"8\" fill=\"#1e293b\" stroke=\"{color}\" stroke-width=\"2\"/>\
             <text x=\"390\" y=\"{ty}\" fill=\"{color}\" font-size=\"11\" font-weight=\"700\" text-anchor=\"middle\">{}</text>\
             <text x=\"390\" y=\"{by}\" fill=\"#f8fafc\" font-size=\"13\" text-anchor=\"middle\">{}</text></g>",
            html_escape(title), html_escape(body)));
    }
    format!("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 780 540\" width=\"100%\" height=\"540\" style=\"background:#090e1a;font-family:sans-serif;\"><text x=\"390\" y=\"36\" fill=\"#f8fafc\" font-size=\"16\" font-weight=\"700\" text-anchor=\"middle\">PRISMA 2020 Flow Diagram</text>{boxes}</svg>")
}
