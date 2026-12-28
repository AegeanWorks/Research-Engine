//! Shared query, hashing and output helpers.

use rusqlite::{types::ValueRef, Connection, Params};
use serde_json::{Map, Value};
use sha2::{Digest, Sha256};

use crate::error::Result;

/// Whether a codepoint is a combining mark (Unicode canonical combining class).
/// The standard combining blocks cover every diacritic produced by NFKD folding.
pub fn is_combining(c: char) -> bool {
    let n = c as u32;
    (0x0300..=0x036F).contains(&n)
        || (0x1AB0..=0x1AFF).contains(&n)
        || (0x1DC0..=0x1DFF).contains(&n)
        || (0x20D0..=0x20FF).contains(&n)
        || (0xFE20..=0xFE2F).contains(&n)
}

/// Convert one SQLite row into a JSON object keyed by column name.
pub fn row_json(row: &rusqlite::Row<'_>) -> Result<Value> {
    let mut object = Map::new();
    for (index, column) in row.as_ref().column_names().into_iter().enumerate() {
        let value = match row.get_ref(index)? {
            ValueRef::Null => Value::Null,
            ValueRef::Integer(i) => Value::from(i),
            ValueRef::Real(f) => Value::from(f),
            ValueRef::Text(bytes) => Value::from(String::from_utf8_lossy(bytes).as_ref()),
            ValueRef::Blob(bytes) => Value::from(bytes.to_vec()),
        };
        object.insert(column.to_string(), value);
    }
    Ok(Value::Object(object))
}

/// Query rows into JSON records; the workhorse behind `--json` output.
pub fn query_json(conn: &Connection, sql: &str, params: impl Params) -> Result<Vec<Value>> {
    let mut statement = conn.prepare(sql)?;
    let columns = statement.column_names();
    let names: Vec<String> = columns.into_iter().map(|c| c.to_string()).collect();
    let mut rows = statement.query(params)?;
    let mut out = Vec::new();
    while let Some(row) = rows.next()? {
        let mut object = Map::new();
        for (index, name) in names.iter().enumerate() {
            let value = match row.get_ref(index)? {
                ValueRef::Null => Value::Null,
                ValueRef::Integer(i) => Value::from(i),
                ValueRef::Real(f) => Value::from(f),
                ValueRef::Text(bytes) => Value::from(String::from_utf8_lossy(bytes).as_ref()),
                ValueRef::Blob(bytes) => Value::from(bytes.to_vec()),
            };
            object.insert(name.clone(), value);
        }
        out.push(Value::Object(object));
    }
    Ok(out)
}

/// Domain-separated digest: `sha256(kind + "\n" + payload)`.
pub fn digest(kind: &str, payload: impl AsRef<[u8]>) -> String {
    let mut hasher = Sha256::new();
    hasher.update(kind.as_bytes());
    hasher.update(b"\n");
    hasher.update(payload.as_ref());
    format!("{:x}", hasher.finalize())
}

pub fn sha256_text(value: &str) -> String {
    let mut hasher = Sha256::new();
    hasher.update(value.as_bytes());
    format!("{:x}", hasher.finalize())
}

pub fn sha256_bytes(value: &[u8]) -> String {
    let mut hasher = Sha256::new();
    hasher.update(value);
    format!("{:x}", hasher.finalize())
}

/// Exact port of `engine/events.py::event_hash_for`: newline-joined fields in
/// predecessor-first order, hashed with plain SHA-256.
#[allow(clippy::too_many_arguments)]
pub fn event_hash_for(
    prev_hash: &str, id: &str, at: &str, research_id: &str, kind: &str, subject: &str,
    detail: &str, actor: &str, seq: i64, root_id: &str, parent_id: &str,
) -> String {
    let payload = [prev_hash, id, at, research_id, kind, subject, detail, actor,
        &seq.to_string(), root_id, parent_id].join("\n");
    sha256_text(&payload)
}

/// Python's `json.dumps(value, sort_keys=True)` default separators `, ` and `: `.
/// serde_json uses compact separators, so digests over serialized records would
/// otherwise differ from the Python engine byte for byte.
pub fn to_python_json(value: &Value) -> String {
    match value {
        Value::Null => "null".to_string(),
        Value::Bool(flag) => flag.to_string(),
        Value::Number(number) => number.to_string(),
        Value::String(text) => serde_json::to_string(text).unwrap_or_else(|_| "\"\"".to_string()),
        Value::Array(items) => format!(
            "[{}]",
            items.iter().map(to_python_json).collect::<Vec<_>>().join(", ")
        ),
        Value::Object(map) => format!(
            "{{{}}}",
            map.iter()
                .map(|(key, item)| format!("{}: {}", to_python_json(&Value::String(key.clone())), to_python_json(item)))
                .collect::<Vec<_>>()
                .join(", ")
        ),
    }
}

/// Python-compatible stable JSON rendering: 2-space indent, sorted keys, trailing newline.
pub fn to_stable_json(value: &Value) -> String {
    let mut text = serde_json::to_string_pretty(value).unwrap_or_else(|_| "{}".to_string());
    text.push('\n');
    text
}

/// Crash-resilient atomic UTF-8 replacement (PRINCIPLE-013, mirroring
/// `aikit-sys::atomic_write::write_atomic`): unique temp name, flush + fsync,
/// five retries on replace, parent-directory fsync on Unix, temp cleanup on error.
pub fn atomic_write_text(path: &std::path::Path, text: &str) -> Result<()> {
    use std::io::Write as _;
    use std::time::{Duration, SystemTime, UNIX_EPOCH};
    if path.as_os_str().is_empty() {
        return Err(crate::error::EngineError::new(
            "cannot write an empty path",
            "an atomic write needs a target file name.",
            "pass a non-empty path."));
    }
    let parent = path.parent().filter(|value| !value.as_os_str().is_empty())
        .unwrap_or_else(|| std::path::Path::new("."));
    std::fs::create_dir_all(parent)?;
    let name = path.file_name().and_then(|n| n.to_str()).filter(|n| !n.is_empty()).unwrap_or("output");
    let nonce = SystemTime::now().duration_since(UNIX_EPOCH).map(|duration| duration.as_nanos()).unwrap_or(0);
    let temp = parent.join(format!(".{name}.tmp_{}_{nonce}", std::process::id()));
    let outcome = (|| -> Result<()> {
        let mut file = std::fs::File::create(&temp)?;
        file.write_all(text.as_bytes())?;
        file.flush()?;
        file.sync_all()?;
        drop(file);
        let delays = [5u64, 10, 20, 40];
        let mut last_error: Option<std::io::Error> = None;
        for attempt in 0..5 {
            match std::fs::rename(&temp, path) {
                Ok(()) => { last_error = None; break; }
                Err(error) => {
                    last_error = Some(error);
                    if attempt < delays.len() {
                        std::thread::sleep(Duration::from_millis(delays[attempt]));
                    }
                }
            }
        }
        if let Some(error) = last_error {
            return Err(crate::error::EngineError::new(
                format!("cannot replace {}: {error}", path.display()),
                "the destination stayed busy after five rename attempts.",
                "close any process holding the file and retry."));
        }
        #[cfg(unix)]
        if let Ok(directory) = std::fs::File::open(parent) {
            let _ = directory.sync_all();
        }
        Ok(())
    })();
    if outcome.is_err() {
        let _ = std::fs::remove_file(&temp);
    }
    outcome
}

/// Python's `re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") or "research"`.
pub fn slugify(title: &str) -> String {
    let lower = title.to_lowercase();
    let mut out = String::new();
    let mut pending_dash = false;
    for c in lower.chars() {
        if c.is_ascii_alphanumeric() {
            if pending_dash && !out.is_empty() { out.push('-'); }
            out.push(c);
            pending_dash = false;
        } else {
            pending_dash = true;
        }
    }
    if out.is_empty() { "research".to_string() } else { out }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn digest_is_domain_separated() {
        assert_ne!(digest("report", b"x"), digest("graph", b"x"));
        assert_eq!(digest("graph", b"x"), digest("graph", b"x"));
    }

    #[test]
    fn slug_matches_python() {
        assert_eq!(slugify("Fluid Universe 101"), "fluid-universe-101");
        assert_eq!(slugify("!!!"), "research");
    }

    #[test]
    fn atomic_write_replaces_file_and_leaves_no_temp() {
        let dir = std::env::temp_dir().join(format!("re-atomic-{}-{}", std::process::id(),
            std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).unwrap().as_nanos()));
        let target = dir.join("nested").join("report.md");
        atomic_write_text(&target, "first").unwrap();
        assert_eq!(std::fs::read_to_string(&target).unwrap(), "first");
        atomic_write_text(&target, "second").unwrap();
        assert_eq!(std::fs::read_to_string(&target).unwrap(), "second");
        let leftovers: Vec<_> = std::fs::read_dir(target.parent().unwrap()).unwrap()
            .filter_map(|entry| entry.ok())
            .filter(|entry| entry.file_name().to_string_lossy().contains(".tmp_"))
            .collect();
        assert!(leftovers.is_empty(), "temp files left behind: {leftovers:?}");
        let _ = std::fs::remove_dir_all(&dir);
    }
}
