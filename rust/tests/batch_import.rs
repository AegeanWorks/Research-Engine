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

#[test]
fn batch_import_dry_run_reports_the_same_validation_errors_as_apply() {
    let path = temp_db("batch_import_dry_validation");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Corpus Four", "", None).unwrap();
    let rid = field(&research, "id");
    let records = vec![
        json!({"authors": "No Title At All", "year": 2020}),
        json!({"title": "No Identifier Paper"}),
        json!({"title": "Unknown Kind", "kind": "blog", "year": 2020}),
        json!({"title": "Bad Year", "year": 99, "doi": "10.1000/bad-year"}),
        json!({"title": "Good Paper", "year": 2020, "doi": "10.1000/good"}),
    ];
    let dry = core::import_sources(&conn, &rid, &records, None, false).unwrap();
    assert_eq!(dry["added"].as_i64(), Some(1), "{dry}");
    assert_eq!(dry["failed"].as_array().map(|a| a.len()), Some(4), "{dry}");
    assert_eq!(count_sources(&conn, &rid), 0, "dry run must not write sources");
    let summary = core::import_sources(&conn, &rid, &records, None, true).unwrap();
    assert_eq!(summary["added"].as_i64(), Some(1), "{summary}");
    assert_eq!(summary["failed"], dry["failed"],
        "dry-run validation must match apply validation: dry={dry} apply={summary}");
    assert_eq!(count_sources(&conn, &rid), 1);
}

#[test]
fn cli_import_text_lists_failed_records() {
    use research_engine::cli::{run, Cli, Commands, SourceAction};
    let path = temp_db("cli_import_text");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Corpus Five", "", None).unwrap();
    let rid = field(&research, "id");
    let file = std::env::temp_dir().join(format!("re-import-text-{}.jsonl", std::process::id()));
    std::fs::write(&file, concat!(
        "{\"title\":\"Good Paper\",\"year\":2020,\"doi\":\"10.1000/good\"}\n",
        "{\"authors\":\"No Title At All\",\"year\":2020}\n",
    )).unwrap();
    let cli = Cli {
        db: path.to_string_lossy().into_owned(),
        json: false,
        command: Commands::Source {
            action: SourceAction::Import {
                research: rid,
                file: file.to_string_lossy().into_owned(),
                checkpoint: None,
                dry_run: false,
            },
        },
    };
    let output = run(&cli).unwrap();
    assert_eq!(output.json["added"].as_i64(), Some(1), "{}", output.json);
    assert_eq!(output.json["failed"].as_array().map(|a| a.len()), Some(1), "{}", output.json);
    assert!(output.text.contains("import r_000001: 1 added, 0 reused, 0 skipped via checkpoint, 1 failed"),
        "{}", output.text);
    assert!(output.text.contains("record 1: source title is empty"), "{}", output.text);
    let _ = std::fs::remove_file(&file);
    let _ = std::fs::remove_file(&path);
    let _ = std::fs::remove_file(path.with_extension("db-wal"));
    let _ = std::fs::remove_file(path.with_extension("db-shm"));
}

#[test]
fn batch_import_reuses_by_title_across_doi_and_keeps_metadata() {
    let path = temp_db("batch_import_metadata");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Corpus Six", "", None).unwrap();
    let rid = field(&research, "id");
    let records = vec![
        json!({
            "title": "Microplastics in human placenta.", "authors": "A One",
            "url": "https://europepmc.org/article/PMC/1234567",
            "abstract": "Full text about polymers.", "venue": "Toxics",
            "tags": ["microplastics", "placenta"]
        }),
        json!({
            "title": "Microplastics in human placenta", "year": 2026,
            "doi": "https://doi.org/10.3390/TOXICS14110993",
            "abstract": "Full text about polymers."
        }),
        json!({
            "title": "A different work", "year": 2020,
            "doi": "10.3390/toxics14110993", "abstract": "Second abstract"
        }),
    ];
    // The second DOI row duplicates both the title and the prefix-bearing DOI
    // of the first title-matched record, so the batch must keep one source.
    let dry = core::import_sources(&conn, &rid, &records, None, false).unwrap();
    assert_eq!(dry["added"].as_i64(), Some(1), "{dry}");
    assert_eq!(dry["reused"].as_i64(), Some(2), "{dry}");
    assert_eq!(count_sources(&conn, &rid), 0, "dry run must not write sources");
    let summary = core::import_sources(&conn, &rid, &records, None, true).unwrap();
    assert_eq!(summary["added"].as_i64(), Some(1), "{summary}");
    assert_eq!(summary["reused"].as_i64(), Some(2), "{summary}");
    assert_eq!(count_sources(&conn, &rid), 1);
    let rows = core::list_sources(&conn, Some(&rid)).unwrap();
    let row = &rows[0];
    assert_eq!(field(row, "doi"), "https://doi.org/10.3390/TOXICS14110993");
    assert_eq!(row["year"].as_i64(), Some(2026));
    assert_eq!(field(row, "abstract"), "Full text about polymers.");
    assert_eq!(field(row, "venue"), "Toxics");
    assert_eq!(field(row, "tags"), "microplastics; placenta");
    let found = research_engine::search::search(&conn, "polymers", Some(&rid), None, 5, false, 800).unwrap();
    assert_eq!(found["counts"]["source"]["hits"].as_u64(), Some(1), "abstracts must be searchable: {found}");

    let refused = core::add_source(&conn, &rid, "Duplicate prefix form", Some(2026),
        "10.3390/toxics14110993", "", "", "paper");
    assert!(refused.is_err(), "registration must refuse the normalized duplicate DOI");
}
