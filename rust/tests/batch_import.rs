//! Batch source import contract tests (ADR-128).
//!
//! A corpus import runs in ONE process: dedup by DOI / normalized title,
//! checkpoint every record so a killed run resumes where it stopped, and
//! never register the same work twice.

use std::path::PathBuf;
use std::sync::atomic::{AtomicUsize, Ordering};

use research_engine::core;
use research_engine::db::{initialize, open};
use serde_json::json;

static COUNTER: AtomicUsize = AtomicUsize::new(0);

fn temp_db(name: &str) -> PathBuf {
    let n = COUNTER.fetch_add(1, Ordering::Relaxed);
    let mut path = std::env::temp_dir();
    path.push(format!("re-rust-{name}-{}-{n}.db", std::process::id()));
    let _ = std::fs::remove_file(&path);
    let _ = std::fs::remove_file(path.with_extension("db-wal"));
    let _ = std::fs::remove_file(path.with_extension("db-shm"));
    path
}

fn field(row: &serde_json::Value, key: &str) -> String {
    row.get(key).and_then(serde_json::Value::as_str).unwrap_or("").to_string()
}

fn count_sources(conn: &rusqlite::Connection, rid: &str) -> i64 {
    conn.query_row("SELECT COUNT(*) FROM source WHERE research_id=?1", [rid], |r| r.get(0)).unwrap()
}

#[test]
fn batch_import_adds_reuses_and_resumes() {
    let path = temp_db("batch_import");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Corpus", "", None).unwrap();
    let rid = field(&research, "id");
    let ckpt = std::env::temp_dir().join(format!("re-ckpt-{}-{}.jsonl", std::process::id(),
        COUNTER.fetch_add(1, Ordering::Relaxed)));
    let _ = std::fs::remove_file(&ckpt);

    let records = vec![
        json!({"title": "Alpha Paper", "authors": "A One", "year": 2020, "doi": "10.1000/alpha"}),
        json!({"title": "Beta Paper", "authors": "B Two", "year": 2021, "doi": "10.1000/beta"}),
        json!({"title": "Alpha Paper Duplicate Row", "authors": "A One", "year": 2020, "doi": "10.1000/ALPHA"}),
        json!({"title": "Gamma Without Doi", "authors": "G Three", "year": 2022}),
        json!({"title": "gamma without doi", "authors": "G Three", "year": 2022}),
    ];

    // Dry run writes nothing.
    let dry = core::import_sources(&conn, &rid, &records, None, false).unwrap();
    assert_eq!(dry["dry_run"].as_bool(), Some(true));
    assert_eq!(count_sources(&conn, &rid), 0, "dry run must not add sources: {dry}");

    let first = core::import_sources(&conn, &rid, &records, Some(&ckpt), true).unwrap();
    assert_eq!(first["added"].as_i64(), Some(3), "first import: {first}");
    assert_eq!(first["reused"].as_i64(), Some(2), "first import: {first}");
    assert_eq!(first["failed"].as_array().map(|a| a.len()), Some(0));
    assert_eq!(count_sources(&conn, &rid), 3);

    // Resume with the same checkpoint: everything is skipped, nothing duplicated.
    let second = core::import_sources(&conn, &rid, &records, Some(&ckpt), true).unwrap();
    assert_eq!(second["added"].as_i64(), Some(0), "resume: {second}");
    assert_eq!(second["skipped_checkpoint"].as_i64(), Some(5), "resume: {second}");
    assert_eq!(count_sources(&conn, &rid), 3);

    let _ = std::fs::remove_file(&ckpt);
}

#[test]
fn batch_import_reuses_manually_registered_title() {
    let path = temp_db("batch_import_title");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Corpus Two", "", None).unwrap();
    let rid = field(&research, "id");
    let manual = core::add_source(&conn, &rid, "Existing Work", Some(2019), "", "", "", "paper").unwrap();
    let records = vec![json!({"title": "existing work", "year": 2019})];
    let summary = core::import_sources(&conn, &rid, &records, None, true).unwrap();
    assert_eq!(summary["reused"].as_i64(), Some(1), "{summary}");
    assert_eq!(summary["added"].as_i64(), Some(0));
    assert_eq!(count_sources(&conn, &rid), 1);
    assert_eq!(field(&manual, "id"), "s_000001");
}

#[test]
fn batch_import_reports_bad_records_without_stopping() {
    let path = temp_db("batch_import_bad");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Corpus Three", "", None).unwrap();
    let rid = field(&research, "id");
    let records = vec![
        json!({"title": "Good Paper", "year": 2020}),
        json!({"authors": "No Title At All", "year": 2020}),
        json!({"title": "No Identifier Paper"}),
    ];
    let summary = core::import_sources(&conn, &rid, &records, None, true).unwrap();
    assert_eq!(summary["added"].as_i64(), Some(1), "{summary}");
    assert_eq!(summary["failed"].as_array().map(|a| a.len()), Some(2), "{summary}");
    assert_eq!(count_sources(&conn, &rid), 1);
}
