//! Hypothesis pre-registration card and amendments (engine/hypotheses.py).

use rusqlite::{params, Connection};

use serde_json::Value;

use crate::core;
use crate::db::{next_id, utc_now};
use crate::error::{EngineError, Result};

fn field(value: &Value, key: &str) -> String {
    value.get(key).and_then(Value::as_str).unwrap_or("").to_string()
}

pub fn preregistration_card(conn: &Connection, reference: &str) -> Result<String> {
    let hypothesis = core::get_hypothesis(conn, reference)?;
    let mut card = format!(
        "# K13 Pre-registration: {}\n\n**Registered:** {}\n**Statement:** {}\n\
         **Confidence:** {:.2}\n**Verification criterion:** {}\n\
         **Most likely to be wrong:** {}\n**Status:** {}\n",
        field(&hypothesis, "id"), field(&hypothesis, "registered_at"),
        field(&hypothesis, "statement"),
        hypothesis.get("confidence").and_then(Value::as_f64).unwrap_or(0.0),
        field(&hypothesis, "criterion"), field(&hypothesis, "criterion"),
        field(&hypothesis, "status"),
    );
    // A posterior is only auditable when the card shows that the number moved
    // and why. Without this the card silently reports the latest estimate as if
    // it were the registered prior.
    let history = crate::util::query_json(conn,
        "SELECT before_value, after_value, reason, at FROM amendment \
         WHERE subject_kind='hypothesis' AND subject_id=?1 AND field='confidence' ORDER BY at, id",
        params![field(&hypothesis, "id")])?;
    if !history.is_empty() {
        card.push_str("\n**Confidence history:**\n");
        for entry in &history {
            card.push_str(&format!("- {} to {} ({}) {}\n",
                field(entry, "before_value"), field(entry, "after_value"),
                field(entry, "at"), field(entry, "reason")));
        }
    }
    Ok(card)
}

pub fn weigh_hypothesis(conn: &Connection, reference: &str, confidence: f64, reason: &str,
                        actor: &str) -> Result<Value> {
    let hypothesis = core::get_hypothesis(conn, reference)?;
    let id = field(&hypothesis, "id");
    let status = field(&hypothesis, "status");
    if status == "SUPPORTED" || status == "REFUTED" {
        return Err(EngineError::new(
            format!("hypothesis already has outcome {status}"),
            "a decided hypothesis keeps the confidence it was decided at, so the outcome stays readable",
            "register a new hypothesis, or leave the decided confidence alone"));
    }
    if !(0.0..=1.0).contains(&confidence) {
        return Err(EngineError::new("confidence out of range",
            "confidence is a probability in [0, 1].",
            "pass a value such as --confidence 0.6"));
    }
    let reason = reason.trim();
    if reason.is_empty() {
        return Err(EngineError::new("reweighing has no reason",
            "a posterior that moves without a stated reason cannot be audited against the evidence that moved it",
            "pass --reason naming the claims or findings that changed the estimate"));
    }
    let before = hypothesis.get("confidence").and_then(Value::as_f64).unwrap_or(0.0);
    if (before - confidence).abs() < 1e-12 {
        return Err(EngineError::new("reweighing changes nothing",
            format!("the recorded confidence is already {before:.2}"),
            "pass a different value, or leave the estimate alone"));
    }
    let amendment = next_id(conn, "am")?;
    let stamp = utc_now();
    conn.execute(
        "INSERT INTO amendment(id, subject_kind, subject_id, field, before_value, \
         after_value, reason, actor, at) VALUES (?1,'hypothesis',?2,'confidence',?3,?4,?5,?6,?7)",
        params![amendment, id, format!("{before:.4}"), format!("{confidence:.4}"), reason, actor, stamp],
    )?;
    conn.execute("UPDATE hypothesis SET confidence = ?1, updated_at = ?2 WHERE id = ?3",
        params![confidence, stamp, id])?;
    core::record_event(conn, &field(&hypothesis, "research_id"), "hypothesis.weigh",
        &id, reason, actor)?;
    core::get_hypothesis(conn, &id)
}

pub fn amend_hypothesis(conn: &Connection, reference: &str, reason: &str,
                        statement: Option<&str>, criterion: Option<&str>,
                        actor: &str) -> Result<Value> {
    let hypothesis = core::get_hypothesis(conn, reference)?;
    if field(&hypothesis, "status") != "PREREGISTERED" {
        return Err(EngineError::new(
            format!("hypothesis already has outcome {}", field(&hypothesis, "status")),
            "a closed hypothesis is frozen; correcting it would rewrite history",
            "register a new hypothesis instead of editing a decided one"));
    }
    let reason = reason.trim();
    if reason.is_empty() {
        return Err(EngineError::new("amendment has no reason",
            "a correction without a stated reason cannot be audited",
            "pass --reason naming the error being fixed"));
    }
    let mut updates: Vec<String> = Vec::new();
    let mut values: Vec<String> = Vec::new();
    for (name, supplied) in [("statement", statement), ("criterion", criterion)] {
        let Some(value) = supplied else { continue };
        let cleaned = value.trim();
        if cleaned.is_empty() {
            return Err(EngineError::new(format!("amended {name} is empty"),
                "a correction cannot blank the field it fixes",
                "pass a non-empty value, or omit the field"));
        }
        let before = field(&hypothesis, name);
        if cleaned == before { continue; }
        let id = next_id(conn, "am")?;
        let stamp = utc_now();
        conn.execute(
            "INSERT INTO amendment(id, subject_kind, subject_id, field, before_value, \
             after_value, reason, actor, at) VALUES (?1,'hypothesis',?2,?3,?4,?5,?6,?7,?8)",
            params![id, field(&hypothesis, "id"), name, before, cleaned, reason, actor, stamp],
        )?;
        updates.push(format!("{name} = ?"));
        values.push(cleaned.to_string());
    }
    if updates.is_empty() {
        return Err(EngineError::new("amendment changes nothing",
            "every supplied value already matches the record",
            "pass a different value, or leave the record alone"));
    }
    values.push(utc_now());
    values.push(field(&hypothesis, "id"));
    let mut sql = format!("UPDATE hypothesis SET {}, updated_at = ? WHERE id = ?", updates.join(", "));
    let mut stmt = conn.prepare(&mut sql)?;
    let mut index = 1;
    for value in &values {
        stmt.raw_bind_parameter(index, value)?;
        index += 1;
    }
    stmt.raw_execute()?;
    core::record_event(conn, &field(&hypothesis, "research_id"), "hypothesis.amend",
        &field(&hypothesis, "id"), reason, actor)?;
    core::get_hypothesis(conn, &field(&hypothesis, "id"))
}
