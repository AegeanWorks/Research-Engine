//! Core lifecycle graph: programs, sources, questions, claims, hypotheses and edges.

use rusqlite::{params, Connection};
use serde_json::{json, Value};

use crate::db::{next_id, utc_now};
use crate::error::{EngineError, Result};
use crate::util::{query_json, slugify};
use crate::vocab::*;

fn one(conn: &Connection, sql: &str, id: &str, kind: &str) -> Result<Value> {
    let rows = query_json(conn, sql, params![id])?;
    rows.into_iter().next().ok_or_else(|| EngineError::not_found(kind, id))
}

pub fn get_research(conn: &Connection, reference: &str) -> Result<Value> {
    one(conn, "SELECT * FROM research WHERE id = ?1 OR slug = ?1", reference, "research")
}

pub fn get_source(conn: &Connection, id: &str) -> Result<Value> {
    one(conn, "SELECT * FROM source WHERE id = ?1", id, "source")
}

pub fn get_claim(conn: &Connection, id: &str) -> Result<Value> {
    one(conn, "SELECT * FROM claim WHERE id = ?1", id, "claim")
}

/// The full claim revision chain, oldest first, with a cycle guard.
pub fn revision_chain(conn: &Connection, reference: &str) -> Result<Vec<Value>> {
    use std::collections::HashSet;
    let mut chain = vec![get_claim(conn, reference)?];
    let mut seen: HashSet<String> = HashSet::new();
    seen.insert(text(&chain[0], "id"));
    loop {
        let parent = text(&chain[0], "revision_of");
        if parent.is_empty() { break; }
        let row = get_claim(conn, &parent)?;
        let id = text(&row, "id");
        if !seen.insert(id.clone()) {
            return Err(EngineError::new(
                "claim revision cycle",
                format!("the chain revisits {id}, so it cannot be ordered."),
                "repair the revision links before rendering the history.",
            ));
        }
        chain.insert(0, row);
    }
    loop {
        let child = text(chain.last().expect("chain is never empty"), "superseded_by");
        if child.is_empty() { break; }
        let row = get_claim(conn, &child)?;
        let id = text(&row, "id");
        if !seen.insert(id.clone()) {
            return Err(EngineError::new(
                "claim revision cycle",
                format!("the chain revisits {id}, so it cannot be ordered."),
                "repair the revision links before rendering the history.",
            ));
        }
        chain.push(row);
    }
    Ok(chain)
}

pub fn get_question(conn: &Connection, id: &str) -> Result<Value> {
    one(conn, "SELECT * FROM question WHERE id = ?1", id, "question")
}

pub fn get_hypothesis(conn: &Connection, id: &str) -> Result<Value> {
    one(conn, "SELECT * FROM hypothesis WHERE id = ?1", id, "hypothesis")
}

fn text(value: &Value, field: &str) -> String {
    value.get(field).and_then(Value::as_str).unwrap_or("").to_string()
}

fn validate_choice(value: &str, allowed: &[&str], what: &str, fix: &str) -> Result<()> {
    if is_member(value, allowed) {
        Ok(())
    } else {
        Err(EngineError::new(
            what.to_string(),
            format!("allowed values are {}.", allowed.join(", ")),
            fix,
        ))
    }
}

// ---------------------------------------------------------------------------
// Research programs
// ---------------------------------------------------------------------------

pub fn add_research(conn: &Connection, title: &str, scope: &str, slug: Option<&str>) -> Result<Value> {
    let title = title.trim();
    if title.is_empty() {
        return Err(EngineError::new("research title is empty", "a program needs a name.", "pass a non-empty title."));
    }
    let tx = conn.unchecked_transaction()?;
    let chosen = match slug {
        Some(value) if !value.trim().is_empty() => value.trim().to_string(),
        _ => {
            let base = slugify(title);
            let mut candidate = base.clone();
            let mut suffix = 2;
            while tx.query_row("SELECT 1 FROM research WHERE slug = ?1", params![candidate], |_| Ok(()))
                .is_ok()
            {
                candidate = format!("{base}-{suffix}");
                suffix += 1;
            }
            candidate
        }
    };
    if chosen.is_empty()
        || !chosen.chars().next().map(|c| c.is_ascii_alphanumeric()).unwrap_or(false)
        || !chosen.chars().all(|c| c.is_ascii_alphanumeric() || c == '-')
    {
        return Err(EngineError::new(
            format!("invalid research slug: {chosen}"),
            "slugs are lowercase letters, digits and hyphens, and start with a letter or digit.",
            "use a slug such as `fluid-universe`.",
        ));
    }
    if tx.query_row("SELECT 1 FROM research WHERE slug = ?1", params![chosen], |_| Ok(())).is_ok() {
        return Err(EngineError::new(
            format!("research slug already exists: {chosen}"),
            "two programs cannot share a slug.",
            "choose another slug or use `research show` on the existing program.",
        ));
    }
    let id = next_id(&tx, "r")?;
    let stamp = utc_now();
    tx.execute(
        "INSERT INTO research(id, slug, title, scope, created_at) VALUES (?1,?2,?3,?4,?5)",
        params![id, chosen, title, scope.trim(), stamp],
    )?;
    tx.commit()?;
    get_research(conn, &id)
}

pub fn list_researches(conn: &Connection) -> Result<Vec<Value>> {
    query_json(conn, "SELECT * FROM research ORDER BY id", [])
}

pub fn research_counts(conn: &Connection, id: &str) -> Result<Value> {
    get_research(conn, id)?;
    let mut out = serde_json::Map::new();
    for table in ["source", "question", "hypothesis", "killtest"] {
        let n: i64 = conn.query_row(&format!("SELECT COUNT(*) FROM {table} WHERE research_id = ?1"), params![id], |r| r.get(0))?;
        out.insert(table.to_string(), json!(n));
    }
    let live: i64 = conn.query_row(
        "SELECT COUNT(*) FROM claim WHERE research_id = ?1 AND (superseded_by IS NULL OR superseded_by = '')",
        params![id], |r| r.get(0))?;
    let history: i64 = conn.query_row(
        "SELECT COUNT(*) FROM claim WHERE research_id = ?1 AND superseded_by IS NOT NULL AND superseded_by <> ''",
        params![id], |r| r.get(0))?;
    out.insert("claim".to_string(), json!(live));
    out.insert("claim_history".to_string(), json!(history));
    let open: i64 = conn.query_row(
        "SELECT COUNT(*) FROM question WHERE research_id = ?1 AND status = 'open'", params![id], |r| r.get(0))?;
    out.insert("open_questions".to_string(), json!(open));
    Ok(Value::Object(out))
}

// ---------------------------------------------------------------------------
// Sources
// ---------------------------------------------------------------------------

fn validate_source_fields(title: &str, year: Option<i64>, doi: &str, url: &str, kind: &str) -> Result<()> {
    if title.trim().is_empty() {
        return Err(EngineError::new("source title is empty", "a source needs a title.", "pass --title."));
    }
    validate_choice(kind, SOURCE_KINDS, &format!("unknown source kind: {kind}"), "pass one of the listed kinds with --kind.")?;
    if let Some(year) = year {
        if !(1000..=9999).contains(&year) {
            return Err(EngineError::new(
                format!("implausible year: {year}"),
                "the year must be a four-digit calendar year.",
                "pass the publication year, for example --year 2024.",
            ));
        }
    }
    if doi.trim().is_empty() && url.trim().is_empty() && year.is_none() {
        return Err(EngineError::new(
            "source has no identifier",
            "without a DOI, URL or year the source cannot be audited or found again.",
            "pass at least one of --doi, --url or --year.",
        ));
    }
    Ok(())
}

#[derive(Debug, Clone, Default)]
pub struct SourceExtras {
    pub arxiv: String,
    pub venue: String,
    pub abstract_text: String,
    pub tags: String,
    pub study_type: String,
}

#[allow(clippy::too_many_arguments)]
pub fn add_source(
    conn: &Connection,
    research_ref: &str,
    title: &str,
    year: Option<i64>,
    doi: &str,
    url: &str,
    authors: &str,
    kind: &str,
) -> Result<Value> {
    add_source_with_extras(conn, research_ref, title, year, doi, url, authors, kind,
        &SourceExtras::default())
}

#[allow(clippy::too_many_arguments)]
pub fn add_source_with_extras(
    conn: &Connection,
    research_ref: &str,
    title: &str,
    year: Option<i64>,
    doi: &str,
    url: &str,
    authors: &str,
    kind: &str,
    extras: &SourceExtras,
) -> Result<Value> {
    let research = get_research(conn, research_ref)?;
    validate_source_fields(title, year, doi, url, kind)?;
    let title = title.trim();
    let tx = conn.unchecked_transaction()?;
    // A DOI identifies exactly one work, so a second registration inside the
    // same program is always a duplicate. Catch it here rather than letting
    // DUP-002 report it later with claims already attached to the copy.
    // Resolver prefixes and case do not change identity.
    let doi = doi.trim();
    let normalized = crate::runtime_sources::normalize_doi(doi);
    if !normalized.is_empty() {
        let rows = query_json(&tx, "SELECT id, doi FROM source WHERE research_id=?1 ORDER BY id",
            params![text(&research, "id")])?;
        if let Some(existing) = rows.iter()
            .find(|row| crate::runtime_sources::normalize_doi(&text(row, "doi")) == normalized)
            .map(|row| text(row, "id")) {
            return Err(EngineError::new(
                format!("source already registered as {existing} with DOI {doi}"),
                "a DOI identifies one work, so registering it twice splits its claims and evidence.",
                format!("use {existing}, or re-point any new claim to it instead of adding a source."),
            ));
        }
    }
    let study_type = if extras.study_type.trim().is_empty() {
        String::new()
    } else {
        crate::lattice::normalize_study_type(extras.study_type.trim())
    };
    let id = next_id(&tx, "s")?;
    tx.execute(
        "INSERT INTO source(id, research_id, kind, title, authors, year, doi, url, retrieved_at, \
         arxiv, venue, abstract, tags, study_type) \
         VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14)",
        params![id, text(&research, "id"), kind, title, authors.trim(), year, doi, url.trim(),
            utc_now(), extras.arxiv.trim(), extras.venue.trim(), extras.abstract_text.trim(),
            extras.tags.trim(), study_type],
    )?;
    tx.commit()?;
    get_source(conn, &id)
}

fn source_import_key(title: &str, year: Option<i64>, doi: &str) -> String {
    let doi = crate::runtime_sources::normalize_doi(doi);
    if !doi.is_empty() {
        return format!("doi:{doi}");
    }
    format!("title:{}|{}", crate::runtime_sources::normalize_title(title), year.unwrap_or(0))
}

fn import_text(record: &Value, key: &str) -> String {
    match record.get(key) {
        Some(Value::String(value)) => value.trim().to_string(),
        Some(Value::Number(value)) => value.to_string(),
        _ => String::new(),
    }
}

fn import_tags(record: &Value) -> String {
    match record.get("tags") {
        Some(Value::String(value)) => value.trim().to_string(),
        Some(Value::Array(items)) => items.iter()
            .filter_map(|item| item.as_str().map(str::trim))
            .filter(|item| !item.is_empty())
            .collect::<Vec<_>>().join("; "),
        _ => String::new(),
    }
}

fn find_title_match(
    by_title_only: &std::collections::HashMap<String, Vec<String>>,
    doi_by_id: &std::collections::HashMap<String, String>,
    title_key: &str,
    incoming_doi: &str,
) -> Option<String> {
    let candidates = by_title_only.get(title_key)?;
    for id in candidates {
        let existing_doi = doi_by_id.get(id).map(String::as_str).unwrap_or("");
        if existing_doi.is_empty() || incoming_doi.is_empty() || existing_doi == incoming_doi {
            return Some(id.clone());
        }
    }
    None
}

fn fill_source_field(changes: &mut Vec<(&'static str, String)>, column: &'static str,
                     current: &str, incoming: &str) {
    if current.trim().is_empty() && !incoming.trim().is_empty() {
        changes.push((column, incoming.trim().to_string()));
    }
}

/// Fill missing metadata on a reused source without overwriting recorded values.
fn enrich_source(conn: &Connection, id: &str, authors: &str, year: Option<i64>,
                 doi: &str, url: &str, extras: &SourceExtras) -> Result<()> {
    let existing = get_source(conn, id)?;
    let mut changes: Vec<(&'static str, String)> = Vec::new();
    fill_source_field(&mut changes, "authors", &text(&existing, "authors"), authors);
    fill_source_field(&mut changes, "doi", &text(&existing, "doi"), doi);
    fill_source_field(&mut changes, "url", &text(&existing, "url"), url);
    if existing.get("year").and_then(Value::as_i64).is_none() {
        if let Some(year) = year { changes.push(("year", year.to_string())); }
    }
    fill_source_field(&mut changes, "arxiv", &text(&existing, "arxiv"), &extras.arxiv);
    fill_source_field(&mut changes, "venue", &text(&existing, "venue"), &extras.venue);
    fill_source_field(&mut changes, "abstract", &text(&existing, "abstract"), &extras.abstract_text);
    fill_source_field(&mut changes, "tags", &text(&existing, "tags"), &extras.tags);
    if !extras.study_type.trim().is_empty() {
        let normalized = crate::lattice::normalize_study_type(extras.study_type.trim());
        fill_source_field(&mut changes, "study_type", &text(&existing, "study_type"), &normalized);
    }
    if changes.is_empty() {
        return Ok(());
    }
    let clause = changes.iter().map(|(column, _)| format!("{column}=?")).collect::<Vec<_>>().join(", ");
    let mut values: Vec<Box<dyn rusqlite::ToSql>> = changes.iter()
        .map(|(_, value)| Box::new(value.clone()) as Box<dyn rusqlite::ToSql>)
        .collect();
    values.push(Box::new(id.to_string()));
    let refs: Vec<&dyn rusqlite::ToSql> = values.iter().map(|value| value.as_ref()).collect();
    conn.execute(&format!("UPDATE source SET {clause} WHERE id=?"), refs.as_slice())?;
    Ok(())
}

fn map_bib_type(raw: &str) -> &'static str {
    match raw.trim().to_lowercase().as_str() {
        "article" | "inproceedings" | "conference" | "proceedings" => "paper",
        "book" | "inbook" | "incollection" | "booklet" => "book",
        "phdthesis" | "mastersthesis" | "thesis" | "techreport" | "report" => "report",
        "preprint" | "posted-content" => "preprint",
        "dataset" | "data" => "dataset",
        "online" | "electronic" | "webpage" | "web" => "web",
        _ => "paper",
    }
}

/// Adapt an article-writer `article-citations/1` seed entry to the host source record.
pub fn adapt_import_record(record: &Value) -> Value {
    let Some(source) = record.as_object() else { return record.clone(); };
    let mut object = source.clone();
    let kind_empty = object.get("kind").and_then(Value::as_str)
        .map(|value| value.trim().is_empty()).unwrap_or(true);
    if kind_empty {
        let bib_type = object.get("type").and_then(Value::as_str).unwrap_or("");
        object.insert("kind".to_string(), json!(map_bib_type(bib_type)));
    }
    let pmid = match object.get("pmid") {
        Some(Value::String(value)) => value.trim().to_string(),
        Some(Value::Number(value)) => value.to_string(),
        _ => String::new(),
    };
    if !pmid.is_empty() {
        let existing = import_tags(&Value::Object(object.clone()));
        let mut parts: Vec<String> = existing.split(';')
            .map(str::trim).filter(|part| !part.is_empty()).map(str::to_string).collect();
        let tag = format!("pmid:{pmid}");
        if !parts.iter().any(|part| part == &tag) {
            parts.push(tag);
            object.insert("tags".to_string(), json!(parts.join("; ")));
        }
    }
    Value::Object(object)
}

/// Read either a JSONL record stream, a JSON array of records, or an
/// article-writer `article-citations/1` seed (`{entries: [...]}`).
fn ensure_import_objects<'a>(items: &'a [Value], label: &str) -> Result<Vec<Value>> {
    let mut records = Vec::with_capacity(items.len());
    for (index, item) in items.iter().enumerate() {
        if !item.is_object() {
            return Err(EngineError::new(
                format!("import file {label} {} is not a JSON object", index + 1),
                "every source record must be a JSON object.",
                "fix the record, or regenerate the file; nothing was imported."));
        }
        records.push(adapt_import_record(item));
    }
    Ok(records)
}

pub fn parse_import_records(raw: &str) -> Result<Vec<Value>> {
    if let Ok(value) = serde_json::from_str::<Value>(raw) {
        match value {
            Value::Array(items) => return ensure_import_objects(&items, "record"),
            Value::Object(map) => {
                if let Some(entries) = map.get("entries") {
                    let array = entries.as_array().ok_or_else(|| EngineError::new(
                        "import file has an `entries` field that is not an array",
                        "an article-citations/1 seed carries its source records in `entries`.",
                        "regenerate the seed, or pass a JSONL file with one object per line."))?;
                    return ensure_import_objects(array, "entry");
                }
                return Ok(vec![adapt_import_record(&Value::Object(map))]);
            }
            _ => return Err(EngineError::new(
                "import file top-level JSON must be an object or array",
                "a JSONL stream is parsed line by line; a single JSON document must hold records.",
                "pass a JSONL file, a JSON array of records, or an article-citations/1 seed.")),
        }
    }
    let mut records = Vec::new();
    for (index, line) in raw.lines().enumerate() {
        if line.trim().is_empty() { continue; }
        let value: Value = serde_json::from_str(line).map_err(|error| EngineError::new(
            format!("import file line {} is not JSON: {error}", index + 1),
            "every non-empty line must be one JSON object.",
            "fix the line, or regenerate the file; nothing was imported from a malformed file."))?;
        if !value.is_object() {
            return Err(EngineError::new(
                format!("import file line {} is not a JSON object", index + 1),
                "every non-empty line must be one JSON object.",
                "fix the line, or regenerate the file; nothing was imported from a malformed file."));
        }
        records.push(adapt_import_record(&value));
    }
    Ok(records)
}

/// Batch-import sources from JSONL-shaped records in one process (ADR-128).
///
/// Each record is an object with title (required), authors, year, doi, url,
/// kind (default paper) and optional arxiv, venue, abstract, tags, study_type.
/// A record whose normalized DOI, or normalized title (+ year, falling back
/// to title alone when only one side carries a DOI or year), is already
/// registered in the program is reused, never duplicated; missing metadata
/// on a reused row is filled from the incoming record. When a checkpoint path
/// is given and `apply` is true, every completed record is appended (and
/// synced) as {"key", "source_id", "status"} so a killed run resumes by
/// skipping completed keys; failed records are not checkpointed and are
/// retried on the next run. With `apply` false (dry run) nothing is written,
/// to the database or the checkpoint.
pub fn import_sources(
    conn: &Connection,
    research_ref: &str,
    records: &[Value],
    checkpoint: Option<&std::path::Path>,
    apply: bool,
) -> Result<Value> {
    use std::collections::HashMap;
    use std::io::Write as _;
    let research = get_research(conn, research_ref)?;
    let rid = text(&research, "id");
    let mut by_doi: HashMap<String, String> = HashMap::new();
    let mut by_title: HashMap<String, String> = HashMap::new();
    let mut by_title_only: HashMap<String, Vec<String>> = HashMap::new();
    let mut doi_by_id: HashMap<String, String> = HashMap::new();
    for row in query_json(conn, "SELECT id, title, year, doi FROM source WHERE research_id=?1", params![rid])? {
        let id = text(&row, "id");
        let doi_key = crate::runtime_sources::normalize_doi(&text(&row, "doi"));
        if !doi_key.is_empty() {
            by_doi.insert(doi_key.clone(), id.clone());
        }
        doi_by_id.insert(id.clone(), doi_key);
        let year = row.get("year").and_then(Value::as_i64);
        by_title.insert(source_import_key(&text(&row, "title"), year, ""), id.clone());
        let title_key = crate::runtime_sources::normalize_title(&text(&row, "title"));
        if !title_key.is_empty() {
            by_title_only.entry(title_key).or_default().push(id);
        }
    }
    // Keys completed by a PREVIOUS run (loaded from the checkpoint file).
    // Keys completed during THIS run are not skips: a duplicate row later
    // in the same file counts as reused, via the identity maps below.
    let mut resumed: HashMap<String, String> = HashMap::new();
    if let Some(path) = checkpoint {
        if path.exists() {
            let content = std::fs::read_to_string(path)?;
            for line in content.lines() {
                if line.trim().is_empty() {
                    continue;
                }
                if let Ok(v) = serde_json::from_str::<Value>(line) {
                    let key = text(&v, "key");
                    let sid = text(&v, "source_id");
                    if !key.is_empty() && !sid.is_empty() {
                        resumed.insert(key, sid);
                    }
                }
            }
        }
    }
    let mut ckpt_file = match (checkpoint, apply) {
        (Some(path), true) => Some(
            std::fs::OpenOptions::new().create(true).append(true).open(path)?,
        ),
        _ => None,
    };
    let (mut added, mut reused, mut skipped) = (0i64, 0i64, 0i64);
    let mut failures: Vec<Value> = Vec::new();
    for (idx, record) in records.iter().enumerate() {
        let title = text(record, "title");
        let authors = text(record, "authors");
        let doi = text(record, "doi");
        let url = text(record, "url");
        let kind_raw = text(record, "kind");
        let kind = if kind_raw.trim().is_empty() { "paper" } else { kind_raw.trim() };
        let year = record.get("year").and_then(Value::as_i64);
        let extras = SourceExtras {
            arxiv: import_text(record, "arxiv"),
            venue: import_text(record, "venue"),
            abstract_text: import_text(record, "abstract"),
            tags: import_tags(record),
            study_type: import_text(record, "study_type"),
        };
        let key = source_import_key(&title, year, &doi);
        if resumed.contains_key(&key) {
            skipped += 1;
            continue;
        }
        let doi_key = crate::runtime_sources::normalize_doi(&doi);
        let title_key = crate::runtime_sources::normalize_title(&title);
        let existing = if !doi_key.is_empty() {
            by_doi.get(&doi_key).cloned()
                .or_else(|| find_title_match(&by_title_only, &doi_by_id, &title_key, &doi_key))
        } else {
            by_title.get(&key).cloned()
                .or_else(|| find_title_match(&by_title_only, &doi_by_id, &title_key, ""))
        };
        let (sid, status) = match existing {
            Some(id) => {
                reused += 1;
                if apply {
                    enrich_source(conn, &id, &authors, year, &doi, &url, &extras)?;
                }
                (id, "reused")
            }
            None => {
                if !apply {
                    if let Err(e) = validate_source_fields(&title, year, &doi, &url, kind) {
                        failures.push(json!({"index": idx, "title": title, "error": e.what}));
                        continue;
                    }
                    added += 1;
                    let placeholder = format!("dry:{idx}:{key}");
                    if !doi_key.is_empty() {
                        by_doi.insert(doi_key.clone(), placeholder.clone());
                        doi_by_id.insert(placeholder.clone(), doi_key);
                    }
                    by_title.insert(source_import_key(&title, year, ""), placeholder.clone());
                    if !title_key.is_empty() {
                        let entry = by_title_only.entry(title_key).or_default();
                        if !entry.contains(&placeholder) { entry.push(placeholder); }
                    }
                    continue;
                }
                match add_source_with_extras(conn, &rid, &title, year, &doi, &url, &authors, kind, &extras) {
                    Ok(row) => {
                        added += 1;
                        (text(&row, "id"), "added")
                    }
                    Err(e) => {
                        failures.push(json!({"index": idx, "title": title, "error": e.what}));
                        continue;
                    }
                }
            }
        };
        if !doi_key.is_empty() {
            by_doi.insert(doi_key.clone(), sid.clone());
            doi_by_id.insert(sid.clone(), doi_key);
        }
        by_title.insert(source_import_key(&title, year, ""), sid.clone());
        if !title_key.is_empty() {
            let entry = by_title_only.entry(title_key).or_default();
            if !entry.contains(&sid) { entry.push(sid.clone()); }
        }
        if let Some(f) = ckpt_file.as_mut() {
            let line = json!({"key": key, "source_id": sid, "status": status});
            writeln!(f, "{line}")?;
            f.flush()?;
            f.sync_data()?;
        }
    }
    Ok(json!({
        "research_id": rid,
        "dry_run": !apply,
        "total": records.len(),
        "added": added,
        "reused": reused,
        "skipped_checkpoint": skipped,
        "failed": failures,
    }))
}

pub fn list_sources(conn: &Connection, research_ref: Option<&str>) -> Result<Vec<Value>> {
    if let Some(reference) = research_ref {
        let research = get_research(conn, reference)?;
        query_json(conn, "SELECT * FROM source WHERE research_id = ?1 ORDER BY id", params![text(&research, "id")])
    } else {
        query_json(conn, "SELECT * FROM source ORDER BY id", [])
    }
}

pub fn set_source_status(conn: &Connection, id: &str, status: &str, note: &str) -> Result<Value> {
    validate_choice(status, SOURCE_STATUSES, &format!("unknown source status: {status}"), "pass one of the listed statuses with --status.")?;
    let source = get_source(conn, id)?;
    let source_id = text(&source, "id");
    let previous = text(&source, "status");
    if status == "retracted" && previous != "retracted" {
        let live: i64 = conn.query_row(
            "SELECT COUNT(*) FROM claim WHERE source_id = ?1 \
             AND status NOT IN ('RETRACTED','INVALIDATED','FALSIFIED') \
             AND (superseded_by IS NULL OR superseded_by = '')",
            params![source_id], |row| row.get(0))?;
        if live > 0 {
            return Err(EngineError::new(
                format!("source {source_id} still supports {live} live claim(s); retract it through the cascade"),
                "marking the source retracted directly would leave citing claims looking live and skip the cascade record.",
                format!("run `cascade preview {source_id}`, then `source retract {source_id} --reason ... --evidence ...`.")));
        }
    }
    let tx = conn.unchecked_transaction()?;
    tx.execute(
        "UPDATE source SET status = ?1, status_note = ?2, status_at = ?3 WHERE id = ?4",
        params![status, note.trim(), utc_now(), source_id],
    )?;
    if previous != status || text(&source, "status_note") != note.trim() {
        record_event(&tx, &text(&source, "research_id"), "source.status", &source_id,
            &format!("status {previous} -> {status}{}", if note.trim().is_empty() { String::new() }
                else { format!(": {}", note.trim()) }), "agent")?;
    }
    tx.commit()?;
    get_source(conn, id)
}

pub fn set_screening(conn: &Connection, id: &str, status: &str, reason: &str) -> Result<Value> {
    let status = status.trim().to_lowercase();
    validate_choice(&status, SCREENING_STATUSES, &format!("unknown screening status: {status}"),
        "pass one of the listed statuses with --status.")?;
    let terminal = status == "screened_out" || status == "excluded";
    // Only exclusion decisions are bound to the closed exclusion taxonomy.
    // Non-terminal states (including `included`) keep an optional free-text
    // inclusion rationale in screening_reason instead of rejecting it as an
    // unknown exclusion reason.
    let mut reason = reason.trim().to_string();
    if terminal {
        let lowered = reason.to_lowercase();
        reason = if lowered.is_empty() { "other".to_string() } else { lowered };
        validate_choice(&reason, SCREENING_REASONS, &format!("unknown exclusion reason: {reason}"),
            "pass an exclusion reason from the closed taxonomy.")?;
    }
    let source = get_source(conn, id)?;
    if text(&source, "screening") == status && text(&source, "screening_reason") == reason {
        return Err(EngineError::new(
            if reason.is_empty() { format!("source already has screening {status}") }
            else { format!("source already has screening {status} ({reason})") },
            "a screening decision must change the recorded state.",
            "choose a different status or reason, or inspect the source."));
    }
    let tx = conn.unchecked_transaction()?;
    tx.execute(
        "UPDATE source SET screening = ?1, screening_reason = ?2, screening_at = ?3 WHERE id = ?4",
        params![status, reason, utc_now(), text(&source, "id")],
    )?;
    let previous_status = text(&source, "screening");
    let previous_reason = text(&source, "screening_reason");
    record_event(&tx, &text(&source, "research_id"), "source.screening", &text(&source, "id"),
        &format!("{} -> {status}{}", if previous_reason.is_empty() { previous_status }
            else { format!("{previous_status} ({previous_reason})") },
            if reason.is_empty() { String::new() } else { format!(" ({reason})") }), "agent")?;
    tx.commit()?;
    get_source(conn, id)
}

// ---------------------------------------------------------------------------
// Questions
// ---------------------------------------------------------------------------

pub fn add_question(conn: &Connection, research_ref: &str, question: &str) -> Result<Value> {
    let research = get_research(conn, research_ref)?;
    let question = question.trim();
    if question.is_empty() {
        return Err(EngineError::new("question text is empty", "a question needs a sentence.", "pass the question text."));
    }
    let tx = conn.unchecked_transaction()?;
    let id = next_id(&tx, "q")?;
    tx.execute(
        "INSERT INTO question(id, research_id, text, status, created_at) VALUES (?1,?2,?3,'open',?4)",
        params![id, text(&research, "id"), question, utc_now()],
    )?;
    tx.commit()?;
    get_question(conn, &id)
}

pub fn list_questions(conn: &Connection, research_ref: Option<&str>) -> Result<Vec<Value>> {
    if let Some(reference) = research_ref {
        let research = get_research(conn, reference)?;
        query_json(conn, "SELECT * FROM question WHERE research_id = ?1 ORDER BY id", params![text(&research, "id")])
    } else {
        query_json(conn, "SELECT * FROM question ORDER BY id", [])
    }
}

pub fn close_question(conn: &Connection, id: &str, actor: &str) -> Result<Value> {
    let question = get_question(conn, id)?;
    if text(&question, "status") == "closed" {
        return Err(EngineError::new(
            format!("question {id} is already closed"),
            "closing twice would hide when the question was actually resolved.",
            "list open questions instead, or inspect this one's history.",
        ));
    }
    let tx = conn.unchecked_transaction()?;
    tx.execute("UPDATE question SET status = 'closed' WHERE id = ?1", params![id])?;
    record_event(&tx, &text(&question, "research_id"), "question.close", id,
        "status open -> closed", actor)?;
    tx.commit()?;
    get_question(conn, id)
}

pub fn reopen_question(conn: &Connection, id: &str, actor: &str) -> Result<Value> {
    let question = get_question(conn, id)?;
    if text(&question, "status") == "open" {
        return Err(EngineError::new(
            format!("question {id} is already open"),
            "reopening an open question would add a misleading audit entry.",
            "inspect the question, or close it instead.",
        ));
    }
    let tx = conn.unchecked_transaction()?;
    tx.execute("UPDATE question SET status = 'open' WHERE id = ?1", params![id])?;
    record_event(&tx, &text(&question, "research_id"), "question.reopen", id,
        "status closed -> open", actor)?;
    tx.commit()?;
    get_question(conn, id)
}

// ---------------------------------------------------------------------------
// Edges, claims and verdicts
// ---------------------------------------------------------------------------

pub fn record_edge(
    conn: &Connection,
    src_kind: &str,
    src_id: &str,
    dst_kind: &str,
    dst_id: &str,
    rel: &str,
) -> Result<String> {
    let exists: bool = conn.query_row(
        "SELECT 1 FROM edge WHERE src_kind=?1 AND src_id=?2 AND dst_kind=?3 AND dst_id=?4 AND rel=?5",
        params![src_kind, src_id, dst_kind, dst_id, rel], |_| Ok(true)).unwrap_or(false);
    if exists {
        let id: String = conn.query_row(
            "SELECT id FROM edge WHERE src_kind=?1 AND src_id=?2 AND dst_kind=?3 AND dst_id=?4 AND rel=?5",
            params![src_kind, src_id, dst_kind, dst_id, rel], |r| r.get(0))?;
        return Ok(id);
    }
    let id = next_id(conn, "e")?;
    conn.execute(
        "INSERT INTO edge(id, src_kind, src_id, dst_kind, dst_id, rel, created_at) VALUES (?1,?2,?3,?4,?5,?6,?7)",
        params![id, src_kind, src_id, dst_kind, dst_id, rel, utc_now()],
    )?;
    Ok(id)
}

/// Link a claim to a question with a validated stance from the closed
/// claim-question vocabulary (`supports`, `contradicts`, `answers`, `mentions`).
pub fn link_question(conn: &Connection, claim_ref: &str, question_ref: &str, stance: &str) -> Result<String> {
    let stance = stance.trim().to_lowercase();
    validate_choice(&stance, CLAIM_QUESTION_RELATIONS, &format!("unknown stance: {stance}"),
        "pass one of supports, contradicts, answers or mentions with --stance.")?;
    let claim = get_claim(conn, claim_ref)?;
    let question = get_question(conn, question_ref)?;
    record_edge(conn, "claim", &text(&claim, "id"), "question", &text(&question, "id"), &stance)
}

/// Remove one or all recorded stances between a claim and a question.
///
/// `stance` restricts the removal to one relation; passing `None` removes every
/// claim-to-question edge between the pair. Missing links are an error so an
/// accidental unlink cannot silently do nothing.
pub fn unlink_question(
    conn: &Connection,
    claim_ref: &str,
    question_ref: &str,
    stance: Option<&str>,
    reason: &str,
    actor: &str,
) -> Result<Value> {
    let claim = get_claim(conn, claim_ref)?;
    let question = get_question(conn, question_ref)?;
    let claim_id = text(&claim, "id");
    let question_id = text(&question, "id");
    let wanted = stance.map(|value| value.trim().to_lowercase()).filter(|value| !value.is_empty());
    if let Some(stance) = &wanted {
        validate_choice(stance, CLAIM_QUESTION_RELATIONS, &format!("unknown stance: {stance}"),
            "pass one of supports, contradicts, answers or mentions with --stance.")?;
    }
    let existing: Vec<String> = match &wanted {
        Some(stance) => query_json(conn,
            "SELECT rel FROM edge WHERE src_kind='claim' AND src_id=?1 AND dst_kind='question' \
             AND dst_id=?2 AND rel=?3 ORDER BY rel", params![claim_id, question_id, stance])?,
        None => query_json(conn,
            "SELECT rel FROM edge WHERE src_kind='claim' AND src_id=?1 AND dst_kind='question' \
             AND dst_id=?2 ORDER BY rel", params![claim_id, question_id])?,
    }.into_iter().map(|row| text(&row, "rel")).filter(|rel| !rel.is_empty()).collect();
    if existing.is_empty() {
        let all: Vec<String> = query_json(conn,
            "SELECT rel FROM edge WHERE src_kind='claim' AND src_id=?1 AND dst_kind='question' \
             AND dst_id=?2 ORDER BY rel", params![claim_id, question_id])?
            .into_iter().map(|row| text(&row, "rel")).filter(|rel| !rel.is_empty()).collect();
        return Err(match &wanted {
            Some(stance) if all.is_empty() => EngineError::new(
                format!("claim {claim_id} has no link to question {question_id}"),
                "there is no recorded stance between this claim and question to remove.",
                "check the ids, or link the claim first with `claim link-question`."),
            Some(stance) => EngineError::new(
                format!("claim {claim_id} is not linked to question {question_id} with stance {stance}"),
                format!("recorded stances on this question are: {}.", all.join(", ")),
                "pass one of the recorded stances with --stance, or omit --stance to remove them all."),
            None => EngineError::new(
                format!("claim {claim_id} has no link to question {question_id}"),
                "there is no recorded stance between this claim and question to remove.",
                "check the ids, or link the claim first with `claim link-question`."),
        });
    }
    let tx = conn.unchecked_transaction()?;
    for rel in &existing {
        tx.execute(
            "DELETE FROM edge WHERE src_kind='claim' AND src_id=?1 AND dst_kind='question' \
             AND dst_id=?2 AND rel=?3", params![claim_id, question_id, rel])?;
    }
    let mut detail = format!("{question_id}: removed {}", existing.join(", "));
    if !reason.trim().is_empty() { detail.push_str(&format!(" ({})", reason.trim())); }
    record_event(&tx, &text(&claim, "research_id"), "claim.unlink_question", &claim_id, &detail, actor)?;
    tx.commit()?;
    Ok(json!({"claim": claim_id, "question": question_id, "removed": existing}))
}

#[allow(clippy::too_many_arguments)]
pub fn add_claim(
    conn: &Connection,
    research_ref: &str,
    claim_text: &str,
    kind: &str,
    source_ref: Option<&str>,
    quote: &str,
    locator: &str,
    confidence: f64,
    kill_test: &str,
    basis: &str,
    prerequisites: &[String],
) -> Result<Value> {
    let tx = conn.unchecked_transaction()?;
    let claim = add_claim_in(&tx, research_ref, claim_text, kind, source_ref, quote,
        locator, confidence, kill_test, basis, prerequisites, None, "")?;
    tx.commit()?;
    Ok(claim)
}

/// Insert a claim inside an existing transaction, with optional revision provenance.
/// (`&Transaction` derefs to `&Connection`, so all helpers see the uncommitted writes.)
pub fn add_claim_in(
    conn: &Connection,
    research_ref: &str,
    claim_text: &str,
    kind: &str,
    source_ref: Option<&str>,
    quote: &str,
    locator: &str,
    confidence: f64,
    kill_test: &str,
    basis: &str,
    prerequisites: &[String],
    revision_of: Option<&str>,
    revision_reason: &str,
) -> Result<Value> {
    let research = get_research(conn, research_ref)?;
    let claim_text = claim_text.trim();
    if claim_text.is_empty() {
        return Err(EngineError::new("claim text is empty", "a claim is an assertion.", "pass --text."));
    }
    validate_choice(kind, CLAIM_KINDS, &format!("unknown claim kind: {kind}"), "pass one of the listed kinds with --kind.")?;
    if !(0.0..=1.0).contains(&confidence) {
        return Err(EngineError::new(
            format!("confidence out of range: {confidence}"),
            "confidence is a probability in the closed interval [0, 1].",
            "pass a value such as --confidence 0.7.",
        ));
    }
    let mut source_id: Option<String> = None;
    if kind == "empirical" {
        let source_ref = source_ref.ok_or_else(|| EngineError::new(
            "empirical claim has no source",
            "every empirical claim needs a registered source for provenance.",
            "register the source with `source add`, then pass --source.",
        ))?;
        let source = get_source(conn, source_ref)?;
        if text(&source, "research_id") != text(&research, "id") {
            return Err(EngineError::new(
                "source belongs to another research program",
                "evidence cannot cross program boundaries in one claim.",
                "register the source in this program or use the program that owns it.",
            ));
        }
        if quote.trim().is_empty() || locator.trim().is_empty() {
            return Err(EngineError::new(
                "empirical claim has no quote or locator",
                "a claim without an exact quote and a locator cannot be audited.",
                "pass --quote with the source sentence and --locator with its section, page or line.",
            ));
        }
        source_id = Some(text(&source, "id"));
    } else if !quote.trim().is_empty() {
        return Err(EngineError::new(
            "quote supplied for a non-empirical claim",
            "quotes are evidence from a source; derived and assumed claims argue instead.",
            "remove --quote and use --basis for the derivation or assumption.",
        ));
    }
    if kind != "empirical" && source_ref.is_some() {
        return Err(EngineError::new(
            "source supplied for a non-empirical claim",
            "only empirical claims cite a source; derived and assumed claims use a basis.",
            "remove --source or record the assertion as empirical.",
        ));
    }
    if kind == "derived" && basis.trim().is_empty() && prerequisites.is_empty() {
        return Err(EngineError::new(
            "derived claim has no basis",
            "a derived claim must name its premises or its derivation.",
            "pass --basis with the argument or --from with one or more prerequisite claim IDs.",
        ));
    }
    let mut prereq_ids = Vec::new();
    for reference in prerequisites {
        let claim = get_claim(conn, reference)?;
        if text(&claim, "research_id") != text(&research, "id") {
            return Err(EngineError::new(
                "prerequisite belongs to another research program",
                "dependency edges cannot cross program boundaries.",
                "link claims from the same program.",
            ));
        }
        if !claim.get("superseded_by").and_then(Value::as_str).unwrap_or("").is_empty() {
            return Err(EngineError::new(
                format!("prerequisite {reference} is superseded"),
                "a new claim must depend on the current head, not on history.",
                "use the current head claim as the prerequisite.",
            ));
        }
        prereq_ids.push(text(&claim, "id"));
    }
    let id = next_id(conn, "c")?;
    let stamp = utc_now();
    conn.execute(&(
        "INSERT INTO claim(id, research_id, source_id, text, quote, locator, kind, basis,"
            .to_owned() + " kill_test, status, confidence, created_at, updated_at, revision_of, revision_reason)"
            + " VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,'UNVERIFIED',?10,?11,?11,?12,?13)"),
        params![id, text(&research, "id"), source_id, claim_text, quote.trim(), locator.trim(),
            kind, basis.trim(), kill_test.trim(), confidence, stamp, revision_of, revision_reason],
    )?;
    for prereq in &prereq_ids {
        record_edge(conn, "claim", &id, "claim", prereq, "derived_from")?;
    }
    get_claim(conn, &id)
}

pub fn list_claims(conn: &Connection, research_ref: Option<&str>, status: Option<&str>, history: bool,
                   question_ref: Option<&str>, source_ref: Option<&str>) -> Result<Vec<Value>> {
    let mut sql = String::from("SELECT * FROM claim WHERE 1=1");
    let mut params_vec: Vec<Box<dyn rusqlite::ToSql>> = Vec::new();
    if let Some(reference) = research_ref {
        let research = get_research(conn, reference)?;
        sql.push_str(" AND research_id = ?");
        params_vec.push(Box::new(text(&research, "id")));
    }
    if let Some(reference) = question_ref {
        let question = get_question(conn, reference)?;
        sql.push_str(" AND id IN (SELECT src_id FROM edge WHERE src_kind='claim' \
                      AND dst_kind='question' AND dst_id = ?)");
        params_vec.push(Box::new(text(&question, "id")));
    }
    if let Some(reference) = source_ref {
        let source = get_source(conn, reference)?;
        sql.push_str(" AND source_id = ?");
        params_vec.push(Box::new(text(&source, "id")));
    }
    if let Some(status) = status {
        sql.push_str(" AND status = ?");
        params_vec.push(Box::new(status.to_string()));
    }
    if !history {
        sql.push_str(" AND (superseded_by IS NULL OR superseded_by = '')");
    }
    sql.push_str(" ORDER BY id");
    let bindings: Vec<&dyn rusqlite::ToSql> = params_vec.iter().map(|p| p.as_ref()).collect();
    query_json(conn, &sql, bindings.as_slice())
}

pub fn set_verdict(
    conn: &Connection,
    reference: &str,
    status: &str,
    evidence: &str,
    note: &str,
    group: &str,
    actor: &str,
) -> Result<Value> {
    validate_choice(status, CLAIM_STATUSES, &format!("unknown claim status: {status}"), "pass one of the listed statuses with --status.")?;
    let claim = get_claim(conn, reference)?;
    if status == "NUMERIC" {
        crate::killtest::numeric_gate(conn, &text(&claim, "id"))?;
        let valid = crate::killtest::claim_groups(conn, &text(&claim, "id"))?;
        if group.is_empty() || !valid.iter().any(|g| g == group) {
            return Err(EngineError::new(
                format!("NUMERIC verdict is not tied to an authoritative run group: {}", if group.is_empty() { "none" } else { group }),
                "the promotion must cite the verified group that is current for this test.",
                &format!("run `test verify`, then pass --group {} with one of: {}.",
                    valid.first().cloned().unwrap_or_else(|| "<group>".to_string()),
                    if valid.is_empty() { "none".to_string() } else { valid.join(", ") }),
            ));
        }
    }
    let tx = conn.unchecked_transaction()?;
    let result = set_verdict_inner(&tx, &claim, status, evidence, note, group, actor)?;
    tx.commit()?;
    Ok(result)
}

/// Insert one verdict without opening a transaction; callers that cascade
/// several retirements wrap this in a single transaction.
pub fn set_verdict_inner(
    conn: &Connection,
    claim: &Value,
    status: &str,
    evidence: &str,
    note: &str,
    group: &str,
    actor: &str,
) -> Result<Value> {
    let id = next_id(conn, "v")?;
    conn.execute(&(
        "INSERT INTO verdict(id, subject_kind, subject_id, status, previous_status, evidence, note, actor, at, evidence_group)"
            .to_owned() + " VALUES (?1,'claim',?2,?3,?4,?5,?6,?7,?8,?9)"),
        params![id, text(claim, "id"), status, text(claim, "status"), evidence, note, actor, utc_now(), group],
    )?;
    conn.execute("UPDATE claim SET status = ?1, updated_at = ?2 WHERE id = ?3",
        params![status, utc_now(), text(claim, "id")])?;
    get_claim(conn, &text(claim, "id"))
}

// ---------------------------------------------------------------------------
// Hypotheses
// ---------------------------------------------------------------------------

pub fn add_hypothesis(
    conn: &Connection,
    research_ref: &str,
    statement: &str,
    criterion: &str,
    confidence: f64,
    question_ref: Option<&str>,
) -> Result<Value> {
    let tx = conn.unchecked_transaction()?;
    let hypothesis = add_hypothesis_in(&tx, research_ref, statement, criterion, confidence, question_ref)?;
    tx.commit()?;
    Ok(hypothesis)
}

/// Insert a hypothesis inside an existing transaction (no commit of its own).
pub fn add_hypothesis_in(
    conn: &Connection,
    research_ref: &str,
    statement: &str,
    criterion: &str,
    confidence: f64,
    question_ref: Option<&str>,
) -> Result<Value> {
    let research = get_research(conn, research_ref)?;
    if statement.trim().is_empty() {
        return Err(EngineError::new("hypothesis statement is empty", "a hypothesis needs a claim to test.", "pass --statement."));
    }
    if criterion.trim().is_empty() {
        return Err(EngineError::new("hypothesis criterion is empty", "a hypothesis needs a refuting observation at registration.", "pass --criterion."));
    }
    if !(0.0..=1.0).contains(&confidence) {
        return Err(EngineError::new("confidence out of range", "confidence is a probability in [0, 1].", "pass a value such as --confidence 0.7."));
    }
    let question_id = match question_ref {
        Some(reference) => {
            let question = get_question(conn, reference)?;
            if text(&question, "research_id") != text(&research, "id") {
                return Err(EngineError::new("question belongs to another program", "a hypothesis cannot cross program boundaries.", "use a question from this program."));
            }
            Some(text(&question, "id"))
        }
        None => None,
    };
    let id = next_id(conn, "h")?;
    let stamp = utc_now();
    conn.execute(&(
        "INSERT INTO hypothesis(id, research_id, question_id, statement, criterion, confidence, registered_at, status, updated_at)"
            .to_owned() + " VALUES (?1,?2,?3,?4,?5,?6,?7,'PREREGISTERED',?7)"),
        params![id, text(&research, "id"), question_id, statement.trim(), criterion.trim(), confidence, stamp],
    )?;
    get_hypothesis(conn, &id)
}

pub fn list_hypotheses(conn: &Connection, research_ref: Option<&str>) -> Result<Vec<Value>> {
    if let Some(reference) = research_ref {
        let research = get_research(conn, reference)?;
        query_json(conn, "SELECT * FROM hypothesis WHERE research_id = ?1 ORDER BY id", params![text(&research, "id")])
    } else {
        query_json(conn, "SELECT * FROM hypothesis ORDER BY id", [])
    }
}

pub fn record_outcome(conn: &Connection, id: &str, status: &str, evidence: &str, note: &str, actor: &str) -> Result<Value> {
    validate_choice(status, HYPOTHESIS_OUTCOMES, &format!("unknown outcome: {status}"), "pass one of the listed outcomes with --status.")?;
    let hypothesis = get_hypothesis(conn, id)?;
    let current = text(&hypothesis, "status");
    if current == "SUPPORTED" || current == "REFUTED" {
        return Err(EngineError::new(
            format!("hypothesis {id} already has decided outcome {current}"),
            "a decided outcome is final; overwriting it would rewrite the preregistered verdict",
            "register a new hypothesis for a different prediction instead."));
    }
    let tx = conn.unchecked_transaction()?;
    let vid = next_id(&tx, "v")?;
    tx.execute(&(
        "INSERT INTO verdict(id, subject_kind, subject_id, status, previous_status, evidence, note, actor, at)"
            .to_owned() + " VALUES (?1,'hypothesis',?2,?3,?4,?5,?6,?7,?8)"),
        params![vid, id, status, text(&hypothesis, "status"), evidence, note, actor, utc_now()],
    )?;
    tx.execute("UPDATE hypothesis SET status = ?1, outcome_note = ?2, updated_at = ?3 WHERE id = ?4",
        params![status, note, utc_now(), id])?;
    tx.commit()?;
    get_hypothesis(conn, id)
}

// ---------------------------------------------------------------------------
// Events (hash-chained ledger)
// ---------------------------------------------------------------------------

pub fn record_event(
    conn: &Connection,
    research_id: &str,
    kind: &str,
    subject: &str,
    detail: &str,
    actor: &str,
) -> Result<String> {
    if conn.is_autocommit() {
        let tx = rusqlite::Transaction::new_unchecked(conn, rusqlite::TransactionBehavior::Immediate)?;
        let id = record_event_inner(&tx, research_id, kind, subject, detail, actor)?;
        tx.commit()?;
        Ok(id)
    } else {
        record_event_inner(conn, research_id, kind, subject, detail, actor)
    }
}

fn record_event_inner(
    conn: &Connection,
    research_id: &str,
    kind: &str,
    subject: &str,
    detail: &str,
    actor: &str,
) -> Result<String> {
    let id = next_id(conn, "ev")?;
    let at = utc_now();
    // Link to the immediately preceding row in ledger order. A grandfathered
    // pre-hash row has an empty hash, so the chain restarts after it (prev_hash
    // empty), matching `integrity::check`; skipping it would break continuity.
    let previous: Option<(String, String)> = conn
        .query_row("SELECT id, event_hash FROM event ORDER BY seq DESC, id DESC LIMIT 1", [], |r| Ok((r.get(0)?, r.get(1)?)))
        .optional()?;
    let (prev_id, prev_hash) = previous.unwrap_or_default();
    let seq: i64 = conn.query_row("SELECT COALESCE(MAX(seq), 0) + 1 FROM event", [], |r| r.get(0))?;
    let root_id = if prev_id.is_empty() { id.clone() } else {
        let root: String = conn.query_row("SELECT root_id FROM event WHERE id = ?1", params![prev_id], |r| r.get(0))?;
        if root.is_empty() { prev_id.clone() } else { root }
    };
    let event_hash = crate::util::event_hash_for(
        &prev_hash, &id, &at, research_id, kind, subject, detail, actor, seq, &root_id, &prev_id,
    );
    conn.execute(&(
        "INSERT INTO event(id, at, research_id, kind, subject, detail, actor, seq, root_id, parent_id, prev_hash, event_hash)"
            .to_owned() + " VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12)"),
        params![id, at, research_id, kind, subject, detail, actor, seq, root_id, prev_id, prev_hash, event_hash],
    )?;
    Ok(id)
}

pub fn verify_events(conn: &Connection) -> Result<Value> {
    let rows = query_json(conn, "SELECT * FROM event ORDER BY seq, id", [])?;
    let mut checked = 0usize;
    let mut errors: Vec<String> = Vec::new();
    let mut previous_hash = String::new();
    for event in &rows {
        let id = text(event, "id");
        let at = text(event, "at");
        let rid = text(event, "research_id");
        let kind = text(event, "kind");
        let subject = text(event, "subject");
        let detail = text(event, "detail");
        let actor = text(event, "actor");
        let seq = event.get("seq").and_then(Value::as_i64).unwrap_or(0);
        let root = text(event, "root_id");
        let parent = text(event, "parent_id");
        let prev = text(event, "prev_hash");
        let stored = text(event, "event_hash");
        if stored.is_empty() {
            errors.push(format!("{id}: missing event_hash"));
        } else if crate::util::event_hash_for(&prev, &id, &at, &rid, &kind, &subject, &detail, &actor, seq, &root, &parent) != stored {
            errors.push(format!("{id}: event_hash mismatch"));
        }
        if prev != previous_hash {
            errors.push(format!("{id}: prev_hash does not match the preceding event"));
        }
        previous_hash = stored;
        checked += 1;
    }
    Ok(json!({"ok": errors.is_empty(), "checked": checked, "errors": errors}))
}

use rusqlite::OptionalExtension;
