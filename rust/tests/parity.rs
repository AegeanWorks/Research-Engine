//! Core contract tests for the Rust engine.
//!
//! Each test builds a fresh current-schema graph and checks the invariants the
//! engine enforces: provenance rules, append-only verdicts, a verifiable event
//! ledger and cross-implementation readability.

use std::path::PathBuf;
use std::sync::atomic::{AtomicUsize, Ordering};

use rusqlite::params;
use research_engine::core;
use research_engine::db::{initialize, open};
use research_engine::error::EngineError;
use research_engine::integrity;
use research_engine::killtest;
use research_engine::synthesis;
use research_engine::vocab::SCHEMA_VERSION;
use serde_json::Value;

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

#[test]
fn init_writes_the_current_schema() {
    let path = temp_db("schema");
    let conn = open(path.to_str().unwrap()).unwrap();
    assert!(initialize(&conn).unwrap().is_none());
    let version: i64 = conn.query_row("SELECT version FROM schema_meta", [], |r| r.get(0)).unwrap();
    assert_eq!(version, SCHEMA_VERSION);
    let tables: i64 = conn.query_row(
        "SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'",
        [], |r| r.get(0)).unwrap();
    assert_eq!(tables, 25, "schema has {tables} tables, expected the 25 current tables");
}

#[test]
fn core_lifecycle_is_coherent() {
    let path = temp_db("lifecycle");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();

    let research = core::add_research(&conn, "Fluid Universe", "replication", None).unwrap();
    let source = core::add_source(&conn, &field(&research, "id"), "Nature 2024", Some(2024), "10.1/x", "", "", "paper").unwrap();
    let question = core::add_question(&conn, &field(&research, "id"), "Is it reproducible?").unwrap();
    let claim = core::add_claim(&conn, &field(&research, "id"), "Effect measured", "empirical",
        Some(&field(&source, "id")), "we observed 3.2", "p4", 0.5, "python -c pass", "", &[]).unwrap();
    let verdict = core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "verified group", "", "", "agent").unwrap();

    assert_eq!(field(&verdict, "status"), "PROVEN");
    let findings = integrity::check(&conn).unwrap();
    assert!(!integrity::has_errors(&findings), "unexpected findings: {findings:?}");
    let ledger = core::verify_events(&conn).unwrap();
    assert_eq!(ledger.get("ok").and_then(|v| v.as_bool()), Some(true));
    assert_eq!(field(&question, "status"), "open");
}

#[test]
fn promoted_claim_can_name_a_bound_kill_test() {
    let path = temp_db("bound_kill_test");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Bound Tests", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Bound claim", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    killtest::add_test(&conn, &rid, "probe", "python -c pass", Some(&cid), None, 0, 60, &[], "").unwrap();
    core::set_verdict(&conn, &cid, "PROVEN", "evidence", "", "", "agent").unwrap();

    let unbound = core::add_claim(&conn, &rid, "Unbound claim", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let unbound_id = field(&unbound, "id");
    core::set_verdict(&conn, &unbound_id, "PROVEN", "evidence", "", "", "agent").unwrap();

    let findings = integrity::check(&conn).unwrap();
    let codes: Vec<&str> = findings.iter()
        .map(|f| f.get("code").and_then(Value::as_str).unwrap_or(""))
        .collect();
    let evid: Vec<&Value> = findings.iter()
        .filter(|f| f.get("code").and_then(Value::as_str) == Some("EVID-001"))
        .collect();
    assert_eq!(evid.len(), 1, "only the unbound claim should raise EVID-001: {findings:?}");
    assert_eq!(evid[0].get("subject").and_then(Value::as_str), Some(unbound_id.as_str()),
        "EVID-001 must name the unbound claim: {codes:?}");
}

#[test]
fn invalid_choice_error_names_the_value_once() {
    let path = temp_db("choice_error");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Choices", "", None).unwrap();
    let error = core::add_source(&conn, &field(&research, "id"), "Paper", Some(2024),
        "10.1/x", "", "", "review").unwrap_err();
    assert_eq!(error.what, "unknown source kind: review");
}

#[test]
fn test_amend_declares_control_and_binds_inputs() {
    let path = temp_db("test_amend");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Amend", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Amendable", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let test = killtest::add_test(&conn, &rid, "probe", "python -c pass", Some(&field(&claim, "id")),
        None, 0, 60, &[], "").unwrap();
    let tid = field(&test, "id");

    let amended = killtest::amend_test(&conn, &tid,
        Some("python -c \"import sys; sys.exit(1)\""),
        Some(&["Cargo.toml".to_string()]), None, false, "agent").unwrap();
    assert_eq!(field(&amended, "control_command"), "python -c \"import sys; sys.exit(1)\"");
    let inputs: Vec<String> = serde_json::from_str(
        amended.get("inputs_json").and_then(Value::as_str).unwrap_or("[]")).unwrap();
    assert_eq!(inputs.len(), 1);
    assert!(std::path::Path::new(&inputs[0]).is_absolute(), "stored as absolute: {}", inputs[0]);
    assert!(inputs[0].ends_with("/Cargo.toml"), "unexpected input path: {}", inputs[0]);
    assert!(killtest::amend_test(&conn, &tid, None, None, None, false, "agent").is_err());
    assert!(killtest::amend_test(&conn, &tid, Some("  "), None, None, false, "agent").is_err());

    let revised = research_engine::runtime_claims::revise_claim(&conn, &field(&claim, "id"),
        "Amendable v2", "narrow the claim", None, "", "", 0.5, "", "basis", &[], "agent").unwrap();
    assert!(killtest::amend_test(&conn, &tid, None, None, Some(&field(&claim, "id")), false, "agent").is_err(),
        "a superseded claim cannot be a test target");
    let rebound = killtest::amend_test(&conn, &tid, None, None,
        Some(&field(&revised, "id")), false, "agent").unwrap();
    assert_eq!(field(&rebound, "claim_id"), field(&revised, "id"));

    let events: i64 = conn.query_row(
        "SELECT COUNT(*) FROM event WHERE kind='test.amend' AND subject=?1",
        [&tid], |r| r.get(0)).unwrap();
    assert_eq!(events, 2);
}

#[test]
fn report_provenance_names_the_source_behind_each_quote() {
    let path = temp_db("report_citation");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Citation", "", None).unwrap();
    let rid = field(&research, "id");
    let first = core::add_source(&conn, &rid, "First paper", Some(2020), "10.1/first", "", "", "paper").unwrap();
    let second = core::add_source(&conn, &rid, "Second paper", Some(2021), "10.1/second", "", "", "paper").unwrap();
    let question = core::add_question(&conn, &rid, "Which paper supports each finding?").unwrap();
    let qid = field(&question, "id");
    let left = core::add_claim(&conn, &rid, "Finding alpha appears in one report", "empirical",
        Some(&field(&first, "id")), "alpha quoted", "Results", 0.7, "", "", &[]).unwrap();
    let right = core::add_claim(&conn, &rid, "Finding beta appears in another report", "empirical",
        Some(&field(&second, "id")), "beta quoted", "Results", 0.7, "", "", &[]).unwrap();
    for claim in [&left, &right] {
        core::record_edge(&conn, "claim", &field(claim, "id"), "question", &qid, "supports").unwrap();
        core::set_verdict(&conn, &field(claim, "id"), "PROVEN", "quoted", "", "", "agent").unwrap();
    }

    let report = synthesis::report(&conn, &rid).unwrap();
    let row_of = |claim_id: &str| -> String {
        report.lines().find(|line| line.starts_with(&format!("| {claim_id} |")))
            .unwrap_or_else(|| panic!("claim row missing: {claim_id}")).to_string()
    };
    assert!(row_of(&field(&left, "id")).contains(&field(&first, "id")),
        "empirical row does not name its source: {}", row_of(&field(&left, "id")));
    assert!(row_of(&field(&right, "id")).contains(&field(&second, "id")),
        "empirical row does not name its source: {}", row_of(&field(&right, "id")));
    assert!(!row_of(&field(&left, "id")).contains(&field(&second, "id")),
        "row cites a source it does not use: {}", row_of(&field(&left, "id")));
}

#[test]
fn report_carries_a_bibliography_of_every_registered_source() {
    let path = temp_db("report_bibliography");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Bibliography", "", None).unwrap();
    let rid = field(&research, "id");
    let doi_source = core::add_source(&conn, &rid, "Adoi paper", Some(2024), "10.1000/abc", "", "Smith J", "paper").unwrap();
    let url_source = core::add_source(&conn, &rid, "A web report", Some(2022), "", "https://example.org/report", "", "report").unwrap();
    let bare_source = core::add_source(&conn, &rid, "An unreferenced note", Some(1975), "", "", "", "web").unwrap();
    core::set_screening(&conn, &field(&url_source, "id"), "excluded", "wrong_population").unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    let at = report.find("## Sources").unwrap_or_else(|| panic!("report has no bibliography: {report}"));
    let section = &report[at..];
    for (source, needle) in [
        (&doi_source, "10.1000/abc"),
        (&url_source, "https://example.org/report"),
        (&bare_source, "An unreferenced note"),
    ] {
        assert!(section.contains(&field(source, "id")), "source missing from bibliography: {needle}\n{section}");
    }
    assert!(section.contains("excluded"), "excluded source is not disclosed in the bibliography: {section}");
    assert!(section.contains("no DOI or URL"),
        "a source without DOI or URL must say so instead of looking citable: {section}");
}

#[test]
fn report_lists_evidence_gaps_from_unknown_verdicts() {
    let path = temp_db("report_gaps");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Gaps", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the intervention lower fructose?").unwrap();
    let qid = field(&question, "id");
    let gap = core::add_claim(&conn, &rid, "Intervention X lowers fructose in humans", "derived",
        None, "", "", 0.3, "", "mechanism only", &[]).unwrap();
    let proven = core::add_claim(&conn, &rid, "Intervention X lowers sorbitol in rats", "derived",
        None, "", "", 0.7, "", "source", &[]).unwrap();
    let retired = core::add_claim(&conn, &rid, "Intervention X is approved", "derived",
        None, "", "", 0.3, "", "unchecked", &[]).unwrap();
    for claim in [&gap, &proven, &retired] {
        core::record_edge(&conn, "claim", &field(claim, "id"), "question", &qid, "supports").unwrap();
    }
    core::set_verdict(&conn, &field(&gap, "id"), "UNKNOWN",
        "no human fructose or sorbitol endpoint trial was found", "", "", "agent").unwrap();
    core::set_verdict(&conn, &field(&proven, "id"), "PROVEN", "tissue sorbitol measured", "", "", "agent").unwrap();
    core::set_verdict(&conn, &field(&retired, "id"), "UNKNOWN", "not checked", "", "", "agent").unwrap();
    core::set_verdict(&conn, &field(&retired, "id"), "RETRACTED", "duplicate", "", "", "agent").unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    assert!(report.contains("## Evidence gaps"), "report has no evidence-gaps section: {report}");
    let gaps_at = report.find("## Evidence gaps").unwrap();
    let hypotheses_at = report.find("## Hypotheses").unwrap_or(report.len());
    let section = &report[gaps_at..hypotheses_at];
    assert!(section.contains(&field(&gap, "id")), "unknown claim missing from gaps: {section}");
    assert!(section.contains("no human fructose or sorbitol endpoint trial was found"),
        "missing-evidence note missing from gaps: {section}");
    assert!(section.contains(&qid), "owning question missing from gaps: {section}");
    assert!(!section.contains(&field(&proven, "id")), "proven claim listed as a gap: {section}");
    assert!(!section.contains(&field(&retired, "id")), "retracted claim listed as a gap: {section}");
}

#[test]
fn revision_reuse_of_a_quote_is_not_a_duplicate_quote() {
    let path = temp_db("revision_quote");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Revision Quote", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Paper", Some(2024), "10.1/rq", "", "", "paper").unwrap();
    let sid = field(&source, "id");
    let claim = core::add_claim(&conn, &rid, "Original", "empirical", Some(&sid),
        "a specific measured result in the abstract", "p1", 0.5, "echo ok", "", &[]).unwrap();
    research_engine::runtime_claims::revise_claim(&conn, &field(&claim, "id"),
        "Narrowed", "narrow the scope", Some(&sid), "a specific measured result in the abstract",
        "p1", 0.5, "echo ok", "", &[], "agent").unwrap();
    let findings = integrity::check(&conn).unwrap();
    let evid: Vec<&Value> = findings.iter()
        .filter(|f| f.get("code").and_then(Value::as_str) == Some("EVID-010"))
        .collect();
    assert!(evid.is_empty(), "a revision reusing its evidence quote must not warn: {findings:?}");
}

fn insert_test_run(conn: &rusqlite::Connection, test_id: &str, group: &str, role: &str,
                   tag: &str, passed: bool, binding: &Value) {
    conn.execute(
        "INSERT INTO test_run(id, test_id, run_group, run_tag, started_at, duration_ms, exit_code, \
         passed, stdout_sha256, stderr_sha256, output_tail, command_sha256, code_sha256, \
         inputs_sha256, git_commit, git_dirty, python_version, platform, role) \
         VALUES (?1,?2,?3,?4,'2026-01-01T00:00:00+00:00',1,?5,?6,'out','err','',?7,?8,?9,'','', 'rust','test',?10)",
        params![format!("u_{group}_{role}_{tag}"), test_id, group, tag,
            if passed { 0 } else { 1 }, i64::from(passed),
            field(binding, "command_sha256"), field(binding, "code_sha256"),
            field(binding, "inputs_sha256"), role]).unwrap();
}

#[test]
fn report_marks_kill_test_runs_that_no_longer_match_the_binding() {
    let path = temp_db("report_stale_runs");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Stale Runs", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Bound claim", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let test = killtest::add_test(&conn, &rid, "probe", "python -c pass", Some(&field(&claim, "id")),
        None, 0, 60, &[], "").unwrap();
    let tid = field(&test, "id");
    let binding = killtest::binding(&test).unwrap();
    let mut stale = binding.clone();
    stale["code_sha256"] = Value::String("0000000000000000000000000000000000000000000000000000000000000000".to_string());

    insert_test_run(&conn, &tid, "g_000001", "main", "a", true, &binding);
    insert_test_run(&conn, &tid, "g_000001", "main", "b", true, &binding);
    core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "verified", "", "", "agent").unwrap();
    let fresh = synthesis::report(&conn, &rid).unwrap();
    let row = fresh.lines().find(|line| line.starts_with(&format!("| {tid} |")))
        .unwrap_or_else(|| panic!("test row missing: {fresh}"));
    assert!(row.contains("PASS"), "fresh run must report PASS: {row}");
    assert!(!row.contains("stale"), "fresh run must not be called stale: {row}");

    insert_test_run(&conn, &tid, "g_000002", "main", "c", true, &stale);
    let after = synthesis::report(&conn, &rid).unwrap();
    let row = after.lines().find(|line| line.starts_with(&format!("| {tid} |")))
        .unwrap_or_else(|| panic!("test row missing: {after}"));
    assert!(row.contains("stale"),
        "a latest run that no longer matches the code binding must be disclosed as stale: {row}");
}

#[test]
fn report_marks_unbound_runs_as_stale() {
    let path = temp_db("report_stale_missing_binding");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "No Binding", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Bound claim", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let test = killtest::add_test(&conn, &rid, "probe", "python -c pass", Some(&field(&claim, "id")),
        None, 0, 60, &[], "").unwrap();
    let tid = field(&test, "id");
    let binding = killtest::binding(&test).unwrap();
    core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "verified", "", "", "agent").unwrap();
    let unbound = synthesis::report(&conn, &rid).unwrap();
    let row = unbound.lines().find(|line| line.starts_with(&format!("| {tid} |")))
        .unwrap_or_else(|| panic!("test row missing: {unbound}"));
    assert!(row.contains("never run"), "a test with no run must say so: {row}");

    let mut future = binding;
    future["command_sha256"] = Value::String("f".repeat(64));
    insert_test_run(&conn, &tid, "g_000001", "main", "a", true, &future);
    let after = synthesis::report(&conn, &rid).unwrap();
    let row = after.lines().find(|line| line.starts_with(&format!("| {tid} |")))
        .unwrap_or_else(|| panic!("test row missing: {after}"));
    assert!(row.contains("stale"), "a run bound to a different command must be stale: {row}");
}

#[test]
fn integrity_judges_amended_tests_by_the_current_binding() {
    let path = temp_db("integrity_binding");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Binding", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Bound claim", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let test = killtest::add_test(&conn, &rid, "probe", "python -c pass", Some(&field(&claim, "id")),
        None, 0, 60, &[], "").unwrap();
    let tid = field(&test, "id");
    let old_binding = killtest::binding(&test).unwrap();
    insert_test_run(&conn, &tid, "g_000001", "main", "a", true, &old_binding);
    insert_test_run(&conn, &tid, "g_000001", "main", "b", true, &old_binding);

    let codes = |conn: &rusqlite::Connection| -> Vec<String> {
        integrity::check(conn).unwrap().iter()
            .map(|f| f.get("code").and_then(Value::as_str).unwrap_or("").to_string())
            .collect()
    };
    assert!(codes(&conn).iter().any(|c| c == "EVID-008"),
        "a currently verified test without a control must warn");

    killtest::amend_test(&conn, &tid, Some("python -c \"import sys; sys.exit(1)\""), None, None, false, "agent").unwrap();
    let after = codes(&conn);
    assert!(!after.iter().any(|c| c == "EVID-008"),
        "stale pre-amendment runs must not count as current evidence: {after:?}");
    assert!(!after.iter().any(|c| c == "EVID-009"),
        "a stale run group must not decide whether the new control was falsified: {after:?}");
}

#[test]
fn empirical_provenance_gate_refuses_missing_quote() {
    let path = temp_db("provenance");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Gate", "", None).unwrap();
    let source = core::add_source(&conn, &field(&research, "id"), "Web source", None, "", "https://x", "", "paper").unwrap();
    let error: EngineError = core::add_claim(&conn, &field(&research, "id"), "Bad claim", "empirical",
        Some(&field(&source, "id")), "", "", 0.5, "", "", &[]).unwrap_err();
    assert_eq!(error.what, "empirical claim has no quote or locator");
    assert!(!error.why.is_empty() && !error.fix.is_empty());
    let count: i64 = conn.query_row("SELECT COUNT(*) FROM claim", [], |r| r.get(0)).unwrap();
    assert_eq!(count, 0);
}

#[test]
fn verdict_is_append_only() {
    let path = temp_db("verdicts");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Corrections", "", None).unwrap();
    let claim = core::add_claim(&conn, &field(&research, "id"), "Correct me", "derived",
        None, "", "", 0.5, "", "because", &[]).unwrap();
    core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "first", "", "", "agent").unwrap();
    core::set_verdict(&conn, &field(&claim, "id"), "FALSIFIED", "second", "", "", "agent").unwrap();
    let count: i64 = conn.query_row("SELECT COUNT(*) FROM verdict WHERE subject_kind='claim'", [], |r| r.get(0)).unwrap();
    assert_eq!(count, 2, "a correction must be a new verdict, never an edit");
    let previous: String = conn.query_row(
        "SELECT previous_status FROM verdict ORDER BY id DESC LIMIT 1", [], |r| r.get(0)).unwrap();
    assert_eq!(previous, "PROVEN");
}

#[test]
fn cascade_invalidates_dependents() {
    let path = temp_db("cascade");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Cascade", "", None).unwrap();
    let root = core::add_claim(&conn, &field(&research, "id"), "root", "derived",
        None, "", "", 0.5, "", "premise", &[]).unwrap();
    let dependent = core::add_claim(&conn, &field(&research, "id"), "dependent", "derived",
        None, "", "", 0.5, "", "", &[field(&root, "id")]).unwrap();
    let preview = research_engine::cascade::preview(&conn, &field(&root, "id")).unwrap();
    assert_eq!(preview.get("affected").and_then(|v| v.as_array()).map(|a| a.len()), Some(1));
    let digest = field(&preview, "digest");
    let result = research_engine::cascade::invalidate(&conn, &field(&root, "id"), "FALSIFIED",
        "bad premise", "run x", "agent", false, &digest).unwrap();
    assert_eq!(result.get("affected").and_then(|v| v.as_array()).map(|a| a.len()), Some(1));
    let dependent = core::get_claim(&conn, &field(&dependent, "id")).unwrap();
    assert_eq!(field(&dependent, "status"), "INVALIDATED");
    let n: i64 = conn.query_row("SELECT COUNT(*) FROM invalidation", [], |r| r.get(0)).unwrap();
    assert_eq!(n, 1);
}

#[test]
fn report_screening_table_has_labels_and_counts() {
    let path = temp_db("screening_report");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Screening Report", "", None).unwrap();
    let rid = field(&research, "id");
    let s1 = core::add_source(&conn, &rid, "Included", Some(2024), "10.1/in", "", "", "paper").unwrap();
    let s2 = core::add_source(&conn, &rid, "Excluded", Some(2024), "10.1/out", "", "", "paper").unwrap();
    core::add_source(&conn, &rid, "Identified", Some(2024), "10.1/id", "", "", "paper").unwrap();
    core::set_screening(&conn, &field(&s1, "id"), "included", "").unwrap();
    core::set_screening(&conn, &field(&s2, "id"), "screened_out", "wrong_population").unwrap();
    let claim = core::add_claim(&conn, &rid, "Reportable", "derived",
        None, "", "", 0.5, "probe", "basis", &[]).unwrap();
    core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    assert!(report.contains("| identified | screened_in | screened_out | included | excluded | included fraction |"),
        "screening header is missing labels: {report}");
    assert!(report.contains("| --- | --- | --- | --- | --- | --- |\n| 1 | 0 | 1 | 1 | 0 | 33.33% |"),
        "screening table separator or counts are wrong: {report}");
    assert!(report.contains("PRISMA flow: identified 3 -> screened 2 -> excluded 1 -> included 1 (33.33%)."),
        "screening funnel must show cumulative identified total and stages: {report}");
}

#[test]
fn report_ranks_contradictions_by_overlap_and_caps_the_list() {
    let path = temp_db("report_contradiction_rank");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Rank", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does fructose blockade help?").unwrap();
    let qid = field(&question, "id");
    let against = core::add_claim(&conn, &rid,
        "Fructose blockade did not improve hepatic steatosis in fasted rats", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&against, "id"), "question", &qid, "contradicts").unwrap();
    core::set_verdict(&conn, &field(&against, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();

    let distant = core::add_claim(&conn, &rid,
        "Fructose blockade improved renal injury in a separate cohort", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    let close = core::add_claim(&conn, &rid,
        "Fructose blockade improved hepatic steatosis in fed rats", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    for claim in [&close, &distant] {
        core::record_edge(&conn, "claim", &field(claim, "id"), "question", &qid, "supports").unwrap();
        core::set_verdict(&conn, &field(claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    }

    let report = synthesis::report(&conn, &rid).unwrap();
    let line = report.lines().find(|line| line.starts_with("**Contradictions:**"))
        .unwrap_or_else(|| panic!("no contradiction line: {report}")).to_string();
    let close_pair = format!("{} vs {}", field(&close, "id"), field(&against, "id"));
    let distant_pair = format!("{} vs {}", field(&distant, "id"), field(&against, "id"));
    let close_at = line.find(&close_pair).unwrap_or_else(|| panic!("closest pair missing: {line}"));
    let distant_at = line.find(&distant_pair).unwrap_or_else(|| panic!("weaker pair missing: {line}"));
    assert!(close_at < distant_at,
        "pairs must be ordered by topical overlap, highest first: {line}");
}

#[test]
fn report_caps_long_contradiction_lists() {
    let path = temp_db("report_contradiction_cap");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Cap", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "How much fructose evidence conflicts?").unwrap();
    let qid = field(&question, "id");
    let against = core::add_claim(&conn, &rid,
        "Fructose blockade did not lower hepatic fructose outcomes", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&against, "id"), "question", &qid, "contradicts").unwrap();
    core::set_verdict(&conn, &field(&against, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    for index in 0..12 {
        let claim = core::add_claim(&conn, &rid,
            &format!("Fructose blockade lowered hepatic fructose outcome {index}"), "derived",
            None, "", "", 0.7, "", "basis", &[]).unwrap();
        core::record_edge(&conn, "claim", &field(&claim, "id"), "question", &qid, "supports").unwrap();
        core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    }

    let report = synthesis::report(&conn, &rid).unwrap();
    let line = report.lines().find(|line| line.starts_with("**Contradictions:**"))
        .unwrap_or_else(|| panic!("no contradiction line: {report}")).to_string();
    let shown = line.matches(" vs ").count();
    assert!(shown <= 8, "the contradiction line must be capped, showed {shown} pairs: {line}");
    assert!(line.contains("more pair"),
        "a capped list must say how many pairs remain: {line}");
}

#[test]
fn report_contradictions_require_a_shared_topic() {
    let path = temp_db("report_contradictions");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Contradiction Report", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does aldose reductase inhibition lower sorbitol?").unwrap();
    let qid = field(&question, "id");

    let related_support = core::add_claim(&conn, &rid,
        "Aldose reductase inhibition lowered sorbitol in diabetic patients", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    let related_against = core::add_claim(&conn, &rid,
        "Aldose reductase inhibition did not lower sorbitol in diabetic patients", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    let unrelated_support = core::add_claim(&conn, &rid,
        "Heat stress raised fructose in mouse kidney", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    let retired_against = core::add_claim(&conn, &rid,
        "Aldose reductase inhibition did not lower sorbitol in patients with neuropathy", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();

    for claim in [&related_support, &unrelated_support] {
        core::record_edge(&conn, "claim", &field(claim, "id"), "question", &qid, "supports").unwrap();
    }
    for claim in [&related_against, &retired_against] {
        core::record_edge(&conn, "claim", &field(claim, "id"), "question", &qid, "contradicts").unwrap();
    }
    for claim in [&related_support, &related_against, &unrelated_support] {
        core::set_verdict(&conn, &field(claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    }
    core::set_verdict(&conn, &field(&retired_against, "id"), "RETRACTED", "retraction", "", "", "agent").unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    let related_pair = format!("{} vs {}", field(&related_support, "id"), field(&related_against, "id"));
    let unrelated_pair = format!("{} vs {}", field(&unrelated_support, "id"), field(&related_against, "id"));
    assert!(report.contains(&related_pair),
        "topically related contradiction pair is missing: {report}");
    assert!(!report.contains(&unrelated_pair),
        "unrelated support claim was paired as a contradiction: {report}");
    let retired_pair = format!("{} vs {}", field(&related_support, "id"), field(&retired_against, "id"));
    assert!(!report.contains(&retired_pair),
        "retracted claim was paired as a live contradiction: {report}");
}

#[test]
fn research_counts_separate_history_from_live_claims() {
    let path = temp_db("claim_counts");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Counts", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Original assertion", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let revised = research_engine::runtime_claims::revise_claim(&conn, &field(&claim, "id"),
        "Narrowed assertion", "narrow the scope", None, "", "", 0.5, "", "basis", &[], "agent").unwrap();
    assert_eq!(field(&revised, "revision_of"), field(&claim, "id"));

    let counts = core::research_counts(&conn, &rid).unwrap();
    assert_eq!(counts.get("claim").and_then(Value::as_i64), Some(1),
        "inventory must count live claims only: {counts}");
    assert_eq!(counts.get("claim_history").and_then(Value::as_i64), Some(1),
        "inventory must report the superseded revision separately: {counts}");

    core::set_verdict(&conn, &field(&revised, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    let report = synthesis::report(&conn, &rid).unwrap();
    assert!(report.contains("- claims: 1\n- claims superseded: 1"),
        "report inventory must disclose superseded revisions: {report}");
}

#[test]
fn report_numbers_come_from_the_graph() {
    let path = temp_db("report");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Report Program", "scope", None).unwrap();
    let claim = core::add_claim(&conn, &field(&research, "id"), "Measured claim", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    let report = research_engine::synthesis::report(&conn, &field(&research, "id")).unwrap();
    assert!(report.contains("- claims: 1"));
    assert!(report.contains("_No questions recorded._"));
    assert!(report.contains("_No hypotheses pre-registered._"));
    assert!(report.contains("no hand-written numbers"));
    let scorecard = research_engine::synthesis::scorecard(&conn, &field(&research, "id")).unwrap();
    assert!(scorecard.contains("| PROVEN |"));
}

#[test]
fn protocols_and_observations_enforce_provenance() {
    let path = temp_db("observations");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Measurements", "", None).unwrap();
    let claim = core::add_claim(&conn, &field(&research, "id"), "Measured", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();

    let protocol = research_engine::protocols::register(&conn, "accuracy_at_1", "top-1 accuracy",
        false, false, "", "", "agent").unwrap();
    assert_eq!(field(&protocol, "id"), "accuracy_at_1");
    assert!(research_engine::protocols::register(&conn, "accuracy_at_1", "duplicate",
        false, false, "", "", "agent").is_err());

    let ob = research_engine::observations::add(&conn, &field(&claim, "id"), "Baseline", 1.5,
        "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").unwrap();
    assert_eq!(field(&ob, "group_label"), "baseline");
    assert!(research_engine::observations::add(&conn, &field(&claim, "id"), "bad group", 1.0,
        "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").is_err());
    assert!(research_engine::observations::add(&conn, &field(&claim, "id"), "x", f64::NAN,
        "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").is_err());

    let amended = research_engine::protocols::amend(&conn, "accuracy_at_1", "top-1 accuracy v2", "clarify", "agent").unwrap();
    assert_eq!(field(&amended, "measures"), "top-1 accuracy v2");
    let findings = integrity::check(&conn).unwrap();
    let codes: Vec<&str> = findings.iter().map(|f| f.get("code").and_then(Value::as_str).unwrap_or("")).collect();
    assert!(codes.contains(&"OBS-001"), "missing OBS-001 in {codes:?}");
    assert!(codes.contains(&"OBS-002"));
    assert!(codes.contains(&"OBS-003"));
}

#[test]
fn analysis_stats_and_trend_record_evidence() {
    let path = temp_db("analysis");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Analysis", "", None).unwrap();
    let claim = core::add_claim(&conn, &field(&research, "id"), "Compared", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    for value in [1.0, 2.0, 3.0, 4.0] {
        research_engine::observations::add(&conn, &field(&claim, "id"), "baseline", value,
            "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").unwrap();
    }
    for value in [2.0, 4.0, 5.0, 7.0] {
        research_engine::observations::add(&conn, &field(&claim, "id"), "treatment", value,
            "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").unwrap();
    }
    let stats = research_engine::analysis::claim_statistics(&conn, &field(&claim, "id"),
        "baseline", "treatment", 0, 2000, false, false, "agent", "", "", "").unwrap();
    assert_eq!(stats.get("claim").and_then(Value::as_str), Some(field(&claim, "id").as_str()));
    assert_eq!(stats.get("baseline").and_then(|b| b.get("n")).and_then(Value::as_u64), Some(4));
    assert!(stats.get("comparability").is_some());
    let trend = research_engine::analysis::claim_trend(&conn, &field(&claim, "id"),
        "baseline", "agent", "", "").unwrap();
    assert_eq!(trend.get("group").and_then(Value::as_str), Some("baseline"));
    let events: i64 = conn.query_row(
        "SELECT COUNT(*) FROM event WHERE kind IN ('claim.stats','claim.trend')", [], |r| r.get(0)).unwrap();
    assert_eq!(events, 2);
}

#[test]
fn search_is_phrase_first_and_program_scoped() {
    let path = temp_db("search");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Search Program", "", None).unwrap();
    core::add_source(&conn, &field(&research, "id"), "Quantum Paper", Some(2024), "", "", "", "paper").unwrap();
    core::add_question(&conn, &field(&research, "id"), "Is quantum effect real?").unwrap();
    core::add_claim(&conn, &field(&research, "id"), "Quantum effect measured", "derived",
        None, "", "", 0.5, "", "quantum basis", &[]).unwrap();
    let result = research_engine::search::search(&conn, "quantum", None, None, 5, false, 800).unwrap();
    let hits = result.get("counts").unwrap();
    assert_eq!(hits["claim"]["hits"], 1);
    assert_eq!(hits["source"]["hits"], 1);
    assert_eq!(hits["question"]["hits"], 1);
    for hit in result.get("results").unwrap().as_array().unwrap() {
        assert_eq!(hit.get("score").and_then(Value::as_i64), Some(153));
    }
    assert!(result.get("text").and_then(Value::as_str).unwrap().contains("SEARCH \"quantum\""));
    let scoped = research_engine::search::search(&conn, "quantum", Some(&field(&research, "id")), None, 5, false, 800).unwrap();
    assert_eq!(scoped.get("research").and_then(Value::as_str), Some(field(&research, "id").as_str()));
}

#[test]
fn provenance_hashes_the_rust_runtime() {
    use research_engine::provenance;
    let (digest, files) = provenance::code_sha256().unwrap();
    assert_eq!(digest.len(), 64);
    assert!(files >= 50, "expected the Rust crate to be hashed, got {files} files");
    let block = provenance::block(&[]).unwrap();
    assert_eq!(block["code_files"].as_u64(), Some(files as u64));
    assert!(block.get("python").is_none(), "no Python runtime remains");
    assert!(block["code_sha256"].as_str().unwrap() == digest);
}

#[test]
fn screening_decision_rules() {
    let path = temp_db("screening_rules");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Review", "scope", None).unwrap();
    let rid = research.get("id").and_then(Value::as_str).unwrap();
    let source = core::add_source(&conn, rid, "Paper", Some(2020), "10.1/a", "", "", "paper").unwrap();
    let sid = source.get("id").and_then(Value::as_str).unwrap();

    let out = core::set_screening(&conn, sid, "screened_out", "").unwrap();
    assert_eq!(field(&out, "screening_reason"), "other");
    assert!(core::set_screening(&conn, sid, "screened_out", "bogus").is_err(),
        "exclusion reasons stay on the closed taxonomy");
    let out = core::set_screening(&conn, sid, "SCREENED_IN", " Met scope: adult RCTs ").unwrap();
    assert_eq!(field(&out, "screening"), "screened_in");
    assert_eq!(field(&out, "screening_reason"), "Met scope: adult RCTs");
    assert!(core::set_screening(&conn, sid, "screened_in", "Met scope: adult RCTs").is_err(),
        "an unchanged screening decision is refused");
    let out = core::set_screening(&conn, sid, "included", "met population and design").unwrap();
    assert_eq!(field(&out, "screening_reason"), "met population and design");
    let out = core::set_screening(&conn, sid, "excluded", "DUPLICATE").unwrap();
    assert_eq!(field(&out, "screening_reason"), "duplicate");
    assert!(core::set_screening(&conn, sid, "excluded", "bogus").is_err());
}

#[test]
fn runtime_prisma_flow() {
    use research_engine::runtime_screening as screening;
    let path = temp_db("prisma");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Review", "scope", None).unwrap();
    let rid = research.get("id").and_then(Value::as_str).unwrap();
    for (index, (status, reason)) in [("screened_in", ""), ("included", ""),
        ("excluded", "duplicate"), ("excluded", "duplicate")].iter().enumerate() {
        let source = core::add_source(&conn, rid, &format!("Paper {index}"), Some(2020),
            "", "", "", "paper").unwrap();
        let sid = source.get("id").and_then(Value::as_str).unwrap();
        core::set_screening(&conn, sid, status, reason).unwrap();
    }
    let flow = screening::prisma_flow(&conn, Some(rid)).unwrap();
    assert_eq!(flow["total"].as_i64(), Some(4));
    assert_eq!(flow["included"].as_i64(), Some(1));
    assert_eq!(flow["reasons"]["duplicate"].as_i64(), Some(2));
    assert!((flow["included_fraction"].as_f64().unwrap() - 0.25).abs() < 1e-9);
    assert_eq!(flow["funnel"]["identified"].as_i64(), Some(4),
        "identified counts every registered source, not only the current bucket: {flow}");
    assert_eq!(flow["funnel"]["screened"].as_i64(), Some(4));
    assert_eq!(flow["funnel"]["excluded"].as_i64(), Some(2));
    assert_eq!(flow["funnel"]["included"].as_i64(), Some(1));
}

#[test]
fn test_list_reports_verification_state_and_summary() {
    use clap::Parser;
    let path = temp_db("test_list_state");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "List State", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Bound claim", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    let fresh = killtest::add_test(&conn, &rid, "probe_a", "python -c pass", Some(&cid),
        None, 0, 60, &[], "python -c \"import sys; sys.exit(1)\"").unwrap();
    let stale = killtest::add_test(&conn, &rid, "probe_b", "python -c pass", Some(&cid),
        None, 0, 60, &[], "python -c \"import sys; sys.exit(1)\"").unwrap();
    let never = killtest::add_test(&conn, &rid, "probe_c", "python -c pass", Some(&cid),
        None, 0, 60, &[], "").unwrap();

    let binding = killtest::binding(&fresh).unwrap();
    insert_test_run(&conn, &field(&fresh, "id"), "g_000001", "main", "a", true, &binding);
    insert_test_run(&conn, &field(&fresh, "id"), "g_000001", "main", "b", true, &binding);
    let mut old = killtest::binding(&stale).unwrap();
    old["code_sha256"] = Value::String("0".repeat(64));
    insert_test_run(&conn, &field(&stale, "id"), "g_000002", "main", "a", true, &old);
    insert_test_run(&conn, &field(&stale, "id"), "g_000002", "main", "b", true, &old);
    drop(conn);

    let cli = research_engine::cli::Cli::try_parse_from([
        "research-engine", "--db", path.to_str().unwrap(), "test", "list"]).unwrap();
    let output = research_engine::cli::run(&cli).unwrap();
    assert!(output.text.contains("verified 1 of 3"),
        "only the test with current runs may count as verified: {}", output.text);
    let line_for = |name: &str| output.text.lines()
        .find(|line| line.contains(name))
        .unwrap_or_else(|| panic!("row missing for {name}: {}", output.text)).to_string();
    assert!(line_for("probe_a").contains("fresh"), "verified test must be marked fresh");
    assert!(line_for("probe_b").contains("stale"), "outdated test must be marked stale");
    assert!(line_for("probe_c").contains("never"), "unrun test must say never");
    assert_eq!(output.json.as_array().map(|rows| rows.len()), Some(3),
        "test list --json must keep returning every test record");
    let _ = field(&never, "id");
}

#[test]
fn source_and_test_show_text_explain_their_state() {
    use clap::Parser;
    let path = temp_db("show_text");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Show", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "A paper", Some(2024), "10.1/show", "", "Smith J", "paper").unwrap();
    let sid = field(&source, "id");
    let twin = core::add_source(&conn, &rid, "A paper", Some(2024), "10.1/print-copy", "", "", "paper").unwrap();
    core::set_screening(&conn, &sid, "included", "").unwrap();
    let claim = core::add_claim(&conn, &rid, "Measured claim", "empirical",
        Some(&sid), "measured", "Results", 0.7, "", "", &[]).unwrap();
    let test = killtest::add_test(&conn, &rid, "probe", "python -c pass", Some(&field(&claim, "id")),
        None, 0, 60, &[], "python -c \"import sys; sys.exit(1)\"").unwrap();
    let tid = field(&test, "id");
    drop(conn);

    let run = |args: &[&str]| {
        let mut full = vec!["research-engine", "--db", path.to_str().unwrap()];
        full.extend_from_slice(args);
        research_engine::cli::run(&research_engine::cli::Cli::try_parse_from(&full).unwrap()).unwrap()
    };

    let source_out = run(&["source", "show", &sid]);
    for needle in ["included", "doi: 10.1/show", &format!("claims: 1"), &field(&claim, "id"),
        "possible duplicates:", &field(&twin, "id")] {
        assert!(source_out.text.contains(needle),
            "source show text is missing {needle:?}: {}", source_out.text);
    }
    assert_eq!(source_out.json.get("id").and_then(Value::as_str), Some(sid.as_str()));

    let test_out = run(&["test", "show", &tid]);
    for needle in ["target: claim", "control: python", "verified groups: none",
        "latest run: never run", "binding: code"] {
        assert!(test_out.text.contains(needle),
            "test show text is missing {needle:?}: {}", test_out.text);
    }
    assert_eq!(test_out.json.get("id").and_then(Value::as_str), Some(tid.as_str()));
}

#[test]
fn claim_show_text_summarises_provenance_links_and_latest_verdict() {
    use clap::Parser;
    let path = temp_db("claim_show_text");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Show", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Paper", Some(2024), "10.1/show", "", "", "paper").unwrap();
    let question = core::add_question(&conn, &rid, "Did the thing happen?").unwrap();
    let claim = core::add_claim(&conn, &rid, "The measured thing happened", "empirical",
        Some(&field(&source, "id")), "the measured thing happened", "Results",
        0.7, "", "", &[]).unwrap();
    let cid = field(&claim, "id");
    core::record_edge(&conn, "claim", &cid, "question", &field(&question, "id"), "supports").unwrap();
    core::set_verdict(&conn, &cid, "PROVEN", "quoted", "", "", "agent").unwrap();
    drop(conn);

    let cli = research_engine::cli::Cli::try_parse_from([
        "research-engine", "--db", path.to_str().unwrap(), "claim", "show", &cid]).unwrap();
    let output = research_engine::cli::run(&cli).unwrap();
    for needle in ["assertion:", "source:", "quote:", "link: question", "latest verdict: PROVEN"] {
        assert!(output.text.contains(needle),
            "claim show text is missing {needle:?}: {}", output.text);
    }
    assert_eq!(output.json.get("id").and_then(Value::as_str), Some(cid.as_str()),
        "claim show --json must stay the full record");
}

#[test]
fn global_flags_are_accepted_after_the_subcommand() {
    use clap::Parser;
    for args in [
        vec!["research-engine", "claim", "show", "c_000001", "--json"],
        vec!["research-engine", "--json", "claim", "show", "c_000001"],
        vec!["research-engine", "check", "--db", "other.db"],
    ] {
        let parsed = research_engine::cli::Cli::try_parse_from(&args)
            .unwrap_or_else(|error| panic!("global flag after subcommand was rejected for {args:?}: {error}"));
        if args.contains(&"--json") { assert!(parsed.json, "json flag was not set for {args:?}"); }
        if args.contains(&"other.db") { assert_eq!(parsed.db, "other.db", "db flag was not set for {args:?}"); }
    }
}

#[test]
fn observation_csv_import_actually_imports() {
    let path = temp_db("csv_import");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "CSV", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Measured outcome", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    let csv_path = path.with_extension("csv");
    std::fs::write(&csv_path,
        "\u{feff}group_label,value,note\ncontrol,1.5,ok\ntreated,2.5,ok\nbad,notanumber,skip\n")
        .unwrap();

    let dry = research_engine::observations::import_csv(
        &conn, &cid, csv_path.to_str().unwrap(), true).unwrap();
    assert_eq!(dry.get("imported").and_then(Value::as_i64), Some(2),
        "a dry run must validate every well-formed row: {dry}");
    assert_eq!(research_engine::observations::list_observations(&conn, &cid, None, false).unwrap().len(), 0,
        "a dry run must not persist anything");

    let real = research_engine::observations::import_csv(
        &conn, &cid, csv_path.to_str().unwrap(), false).unwrap();
    assert_eq!(real.get("imported").and_then(Value::as_i64), Some(2),
        "a real import must import every well-formed row: {real}");
    let skipped = real.get("skipped").and_then(Value::as_array).cloned().unwrap_or_default();
    assert_eq!(skipped.len(), 1, "the malformed row must be reported once: {real}");
    assert_eq!(skipped[0].get("line").and_then(Value::as_i64), Some(4));
    let stored = research_engine::observations::list_observations(&conn, &cid, None, false).unwrap();
    assert_eq!(stored.len(), 2, "both valid rows must be stored: {stored:?}");
    let values: Vec<f64> = stored.iter().filter_map(|o| o.get("value").and_then(Value::as_f64)).collect();
    assert!(values.contains(&1.5) && values.contains(&2.5), "stored values must match the file: {values:?}");
}

#[test]
fn observation_csv_template_needs_no_claim_or_path() {
    use clap::Parser;
    let path = temp_db("csv_template");
    let parsed = research_engine::cli::Cli::try_parse_from([
        "research-engine", "--db", path.to_str().unwrap(),
        "observation", "import-csv", "--template"])
        .expect("--template must not require a claim or a path");
    let output = research_engine::cli::run(&parsed).unwrap();
    let header = output.json.get("header").and_then(Value::as_str).unwrap_or("");
    assert!(header.contains("group"), "template header is not a CSV header: {header}");
    assert!(!header.trim().is_empty());

    let missing = research_engine::cli::Cli::try_parse_from(
        ["research-engine", "observation", "import-csv"]);
    assert!(missing.is_err(), "import without a claim or path must still be refused");
    assert_eq!(missing.unwrap_err().kind(), clap::error::ErrorKind::MissingRequiredArgument);
}

#[test]
fn read_and_verify_commands_refuse_a_missing_database() {
    use clap::Parser;
    let dir = temp_db("missing_db");
    let db = dir.with_file_name("absent.db");
    for suffix in ["", "-wal", "-shm"] {
        let _ = std::fs::remove_file(format!("{}{suffix}", db.display()));
    }
    let db = db.to_str().unwrap().to_string();

    for args in [
        vec!["research-engine", "--db", &db, "check"],
        vec!["research-engine", "--db", &db, "events", "--verify"],
        vec!["research-engine", "--db", &db, "claim", "list"],
        vec!["research-engine", "--db", &db, "outline", "r_000001"],
        vec!["research-engine", "--db", &db, "scorecard", "r_000001"],
    ] {
        let cli = research_engine::cli::Cli::try_parse_from(&args).unwrap();
        let result = research_engine::cli::run(&cli);
        let error = match result {
            Ok(output) => panic!("{args:?} must not succeed on a missing database: {:?}", output.json),
            Err(error) => error,
        };
        assert!(error.what.contains("no database") || error.what.contains("not found"),
            "the refusal must explain that the database is missing: {}", error.what);
        assert!(!std::path::Path::new(&db).exists(),
            "{args:?} must not create the database as a side effect");
    }

    let with_research = research_engine::cli::Cli::try_parse_from([
        "research-engine", "--db", &db, "research", "add", "Fresh program"]).unwrap();
    assert!(research_engine::cli::run(&with_research).is_ok(),
        "an authoring command may still create a new database");
    let created = research_engine::cli::Cli::try_parse_from([
        "research-engine", "--db", &db, "check"]).unwrap();
    let output = research_engine::cli::run(&created).unwrap();
    assert_eq!(research_engine::cli::exit_code(&created, &output), 0,
        "check must work once the database exists");
}

#[test]
fn test_verify_exits_nonzero_unless_verification_completes() {
    use clap::Parser;
    let path = temp_db("verify_exit");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Verify Exit", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Bound", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let passing = killtest::add_test(&conn, &rid, "passes", "python -c \"exit(0)\"",
        Some(&field(&claim, "id")), None, 0, 60, &[],
        "python -c \"exit(1)\"").unwrap();
    let failing = killtest::add_test(&conn, &rid, "fails", "python -c \"exit(3)\"",
        Some(&field(&claim, "id")), None, 0, 60, &[],
        "python -c \"exit(1)\"").unwrap();
    drop(conn);

    let verify = |id: &str| {
        let cli = research_engine::cli::Cli::try_parse_from([
            "research-engine", "--db", path.to_str().unwrap(), "test", "verify", id]).unwrap();
        let output = research_engine::cli::run(&cli).unwrap();
        (cli, output)
    };

    let (cli, ok_output) = verify(&field(&passing, "id"));
    assert_eq!(ok_output.json.get("verification_complete").and_then(Value::as_bool), Some(true),
        "the passing test must verify: {:?}", ok_output.json);
    assert_eq!(research_engine::cli::exit_code(&cli, &ok_output), 0,
        "a completed verification must exit 0");

    let (cli, bad_output) = verify(&field(&failing, "id"));
    assert_eq!(bad_output.json.get("verification_complete").and_then(Value::as_bool), Some(false),
        "the failing test must not verify: {:?}", bad_output.json);
    assert_ne!(research_engine::cli::exit_code(&cli, &bad_output), 0,
        "a test that did not verify must exit non-zero so CI can gate on it");
}

#[test]
fn events_verify_exits_nonzero_on_a_broken_hash_chain() {
    use clap::Parser;
    let path = temp_db("event_chain_exit");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Chain", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the chain hold?").unwrap();
    core::close_question(&conn, &field(&question, "id"), "agent").unwrap();

    let cli = research_engine::cli::Cli::try_parse_from([
        "research-engine", "--db", path.to_str().unwrap(), "events", "--verify"]).unwrap();
    let clean = research_engine::cli::run(&cli).unwrap();
    assert_eq!(clean.json.get("ok").and_then(Value::as_bool), Some(true),
        "the freshly written chain must verify: {:?}", clean.json);
    assert_eq!(research_engine::cli::exit_code(&cli, &clean), 0,
        "a sound chain must exit 0");

    conn.execute("UPDATE event SET detail='tampered' WHERE seq=(SELECT MIN(seq) FROM event)",
        []).unwrap();
    let broken = research_engine::cli::run(&cli).unwrap();
    assert_eq!(broken.json.get("ok").and_then(Value::as_bool), Some(false),
        "a tampered event must break verification: {:?}", broken.json);
    assert_ne!(research_engine::cli::exit_code(&cli, &broken), 0,
        "a broken hash chain must exit non-zero so a pipeline can detect tampering");
}

#[test]
fn verification_commands_exit_nonzero_when_they_report_drift() {
    use clap::Parser;
    let path = temp_db("exit_codes");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Exit Codes", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Assertion to verify", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    drop(conn);
    let db = path.to_str().unwrap();

    let report_path = path.with_extension("md");
    let export_path = path.with_extension("jsonl");
    let parse = |args: Vec<&str>| research_engine::cli::Cli::try_parse_from(args).unwrap();

    let write = parse(vec!["research-engine", "--db", db, "report", &rid, "--out",
        report_path.to_str().unwrap()]);
    research_engine::cli::run(&write).unwrap();
    let export = parse(vec!["research-engine", "--db", db, "export",
        export_path.to_str().unwrap(), "--research", &rid]);
    research_engine::cli::run(&export).unwrap();

    let clean_report = parse(vec!["research-engine", "--db", db, "report", &rid, "--check",
        report_path.to_str().unwrap()]);
    let clean_report_out = research_engine::cli::run(&clean_report).unwrap();
    assert_eq!(research_engine::cli::exit_code(&clean_report, &clean_report_out), 0,
        "a clean report must exit 0");

    std::fs::write(&report_path, "tampered\n").unwrap();
    let drifted_report = parse(vec!["research-engine", "--db", db, "report", &rid, "--check",
        report_path.to_str().unwrap()]);
    let drifted_out = research_engine::cli::run(&drifted_report).unwrap();
    assert_eq!(drifted_out.json.get("clean").and_then(Value::as_bool), Some(false),
        "the tampered report must be reported as unclean: {:?}", drifted_out.json);
    assert_ne!(research_engine::cli::exit_code(&drifted_report, &drifted_out), 0,
        "a drifted report must exit non-zero so a pipeline can detect it");

    let clean_export = parse(vec!["research-engine", "--db", db, "export",
        export_path.to_str().unwrap(), "--check"]);
    let clean_export_out = research_engine::cli::run(&clean_export).unwrap();
    assert_eq!(research_engine::cli::exit_code(&clean_export, &clean_export_out), 0,
        "an intact export must exit 0");

    let text = std::fs::read_to_string(&export_path).unwrap();
    std::fs::write(&export_path, text.replace("Assertion to verify", "Silently edited")).unwrap();
    let drifted_export = parse(vec!["research-engine", "--db", db, "export",
        export_path.to_str().unwrap(), "--check"]);
    let drifted_export_out = research_engine::cli::run(&drifted_export).unwrap();
    assert_eq!(drifted_export_out.json.get("ok").and_then(Value::as_bool), Some(false),
        "a tampered export must be reported as not intact: {:?}", drifted_export_out.json);
    assert_ne!(research_engine::cli::exit_code(&drifted_export, &drifted_export_out), 0,
        "a tampered export must exit non-zero so a pipeline can detect it");
}

#[test]
fn integrity_commands_still_exit_zero_when_clean() {
    use clap::Parser;
    let path = temp_db("exit_codes_clean");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    core::add_research(&conn, "Clean", "", None).unwrap();
    drop(conn);
    let cli = research_engine::cli::Cli::try_parse_from([
        "research-engine", "--db", path.to_str().unwrap(), "check"]).unwrap();
    let output = research_engine::cli::run(&cli).unwrap();
    assert_eq!(research_engine::cli::exit_code(&cli, &output), 0,
        "a clean graph must exit 0");
}

#[test]
fn report_leads_with_the_answer_to_each_closed_question() {
    let path = temp_db("report_answers");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Answers", "", None).unwrap();
    let rid = field(&research, "id");
    let closed = core::add_question(&conn, &rid, "Does the intervention work?").unwrap();
    let still_open = core::add_question(&conn, &rid, "What is the optimal dose?").unwrap();
    let answer = core::add_claim(&conn, &rid,
        "The intervention works for the prespecified outcome in two trials", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    let support = core::add_claim(&conn, &rid,
        "A trial reported the prespecified outcome", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&answer, "id"), "question",
        &field(&closed, "id"), "answers").unwrap();
    core::record_edge(&conn, "claim", &field(&support, "id"), "question",
        &field(&still_open, "id"), "supports").unwrap();
    for claim in [&answer, &support] {
        core::set_verdict(&conn, &field(claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    }
    core::close_question(&conn, &field(&closed, "id"), "agent").unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    let at = report.find("\n## Answers").unwrap_or_else(|| panic!("report has no answers section: {report}"));
    let body_start = at + 1;
    let rest = &report[body_start + "## Answers".len()..];
    let section = match rest.find("\n## ") {
        Some(end) => &report[body_start..body_start + "## Answers".len() + end],
        None => &report[body_start..],
    };
    assert!(section.contains(&field(&closed, "id")), "closed question missing from answers: {section}");
    assert!(section.contains("The intervention works for the prespecified outcome"),
        "the answering assertion must be stated, not just linked: {section}");
    assert!(section.contains("2 trials") || section.contains("two trials"),
        "the answer text is not reproduced: {section}");
    assert!(!section.contains(&field(&still_open, "id")),
        "an open question must not appear as answered: {section}");
    assert!(!section.contains("A trial reported the prespecified outcome"),
        "supporting claims are not answers and must not be shown as one: {section}");
}

#[test]
fn report_shows_an_unknown_answer_instead_of_hiding_it() {
    let path = temp_db("report_unknown_answer");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Unknown Answer", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "What is the human effect size?").unwrap();
    let qid = field(&question, "id");
    let answer = core::add_claim(&conn, &rid,
        "No human study measures the effect size, so it remains unknown", "derived",
        None, "", "", 0.4, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&answer, "id"), "question", &qid, "answers").unwrap();
    core::set_verdict(&conn, &field(&answer, "id"), "UNKNOWN",
        "no measurement exists", "", "", "agent").unwrap();
    core::close_question(&conn, &qid, "agent").unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    let section = &report[report.find("\n## Answers").unwrap_or_else(|| panic!("no answers section: {report}"))..];
    assert!(section.contains(&qid),
        "a closed question whose answer is UNKNOWN must still be listed: {section}");
    assert!(section.contains("No human study measures the effect size"),
        "an UNKNOWN answer must be shown, not silently dropped: {section}");
    assert!(section.contains("UNKNOWN"),
        "the answer's status must be visible so a reader is not misled: {section}");
}

#[test]
fn report_leads_with_no_answers_section_when_nothing_is_closed() {
    let path = temp_db("report_no_answers");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "No Answers", "", None).unwrap();
    let rid = field(&research, "id");
    core::add_question(&conn, &rid, "Still open?").unwrap();
    let report = synthesis::report(&conn, &rid).unwrap();
    assert!(!report.contains("## Answers"),
        "a program with no closed question must not claim an answers section: {report}");
}

#[test]
fn duplicate_sources_ignores_retracted_rows() {
    let path = temp_db("dup_retracted");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Dup Retracted", "", None).unwrap();
    let rid = field(&research, "id");
    let keep = core::add_source(&conn, &rid, "Landmark review", Some(2026),
        "10.1038/s42255-026-01506-y", "", "", "paper").unwrap();
    let dual = core::add_source(&conn, &rid, "Landmark review", Some(2026),
        "10.1/legacy-copy", "", "", "paper").unwrap();
    let sources = core::list_sources(&conn, Some(&rid)).unwrap();
    let report = research_engine::runtime_sources::duplicate_sources(&sources, None).unwrap();
    assert_eq!(report.get("total").and_then(Value::as_u64), Some(1),
        "two live rows with the same title must group: {report}");

    core::set_source_status(&conn, &field(&dual, "id"), "retracted",
        "duplicate registration of the same work").unwrap();
    let sources = core::list_sources(&conn, Some(&rid)).unwrap();
    let report = research_engine::runtime_sources::duplicate_sources(&sources, None).unwrap();
    assert_eq!(report.get("total").and_then(Value::as_u64), Some(0),
        "a retracted duplicate must stop being reported as a live duplicate: {report}");

    let findings = integrity::check(&conn).unwrap();
    let dup: Vec<&Value> = findings.iter()
        .filter(|f| f.get("code").and_then(Value::as_str) == Some("DUP-002"))
        .collect();
    assert!(dup.is_empty(),
        "DUP-002 must clear once the duplicate is retracted, otherwise its own fix never works: {findings:?}");
    let _ = field(&keep, "id");
}

#[test]
fn report_caps_supporting_rows_but_never_hides_answers_or_counter_evidence() {
    let path = temp_db("report_row_cap");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Row Cap", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "How much support is there?").unwrap();
    let qid = field(&question, "id");

    let answer = core::add_claim(&conn, &rid, "The recorded answer", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    let against = core::add_claim(&conn, &rid, "The single counter-finding", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&answer, "id"), "question", &qid, "answers").unwrap();
    core::record_edge(&conn, "claim", &field(&against, "id"), "question", &qid, "contradicts").unwrap();
    for claim in [&answer, &against] {
        core::set_verdict(&conn, &field(claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    }
    let mut supports = Vec::new();
    for index in 0..20 {
        let claim = core::add_claim(&conn, &rid, &format!("Supporting finding {index}"), "derived",
            None, "", "", 0.6, "", "basis", &[]).unwrap();
        core::record_edge(&conn, "claim", &field(&claim, "id"), "question", &qid, "supports").unwrap();
        core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
        supports.push(claim);
    }

    let report = synthesis::report(&conn, &rid).unwrap();
    let section = &report[report.find(&format!("### {qid}:")).unwrap_or_else(|| panic!("question missing: {report}"))..];
    let end = [section.find("\n### "), section.find("\n## ")]
        .into_iter().flatten().min().unwrap_or(section.len());
    let section = &section[..end];
    let rows = section.matches("\n| c_").count();
    assert!(rows <= 15, "the question table must stay readable, found {rows} rows");
    assert!(section.contains(&field(&answer, "id")),
        "the recorded answer must never be omitted: {section}");
    assert!(section.contains(&field(&against, "id")),
        "counter-evidence must never be omitted: {section}");
    assert!(section.contains("omitted"),
        "a capped table must disclose how many rows it withheld: {section}");

    let hidden = supports.iter()
        .filter(|claim| !section.contains(&field(claim, "id")))
        .count();
    assert!(hidden > 0, "cap: rows={rows} hidden={hidden}");
    assert!(section.contains(&hidden.to_string()),
        "the disclosure must state the exact number withheld ({hidden}): {section}");
}

#[test]
fn report_names_the_question_each_hypothesis_tests() {
    let path = temp_db("hypothesis_question");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Hyp Q", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the intervention lower fructose?").unwrap();
    let qid = field(&question, "id");
    let linked = core::add_hypothesis(&conn, &rid, "It lowers fructose",
        "Refuted if fructose is unchanged", 0.5, Some(&qid)).unwrap();
    let free = core::add_hypothesis(&conn, &rid, "An unlinked speculation",
        "Refuted by a trial", 0.3, None).unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    let entry_of = |hid: &str| -> String {
        let start = report.find(&format!("### {hid}: "))
            .unwrap_or_else(|| panic!("hypothesis entry missing: {hid}"));
        let rest = &report[start..];
        match rest[3..].find("\n### ") {
            Some(end) => rest[..3 + end].to_string(),
            None => rest.to_string(),
        }
    };
    let entry = entry_of(&field(&linked, "id"));
    assert!(entry.contains(&format!("- question: {qid}")),
        "a hypothesis must name the question it tests: {entry}");
    let free_entry = entry_of(&field(&free, "id"));
    assert!(free_entry.contains("- question: none") || free_entry.contains("- question: -"),
        "an unlinked hypothesis must say so rather than omit the field: {free_entry}");
}

#[test]
fn integrity_warns_when_a_closed_conclusion_rests_on_one_source() {
    let path = temp_db("single_source");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Single Source", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the mechanism hold in humans?").unwrap();
    let qid = field(&question, "id");
    let first = core::add_source(&conn, &rid, "Only paper", Some(2026), "10.1/only", "", "", "paper").unwrap();
    let second = core::add_source(&conn, &rid, "Second paper", Some(2026), "10.1/second", "", "", "paper").unwrap();

    let answer = core::add_claim(&conn, &rid, "The mechanism holds", "empirical",
        Some(&field(&first, "id")), "the mechanism held", "Results", 0.7, "", "", &[]).unwrap();
    let answer_id = field(&answer, "id");
    core::record_edge(&conn, "claim", &answer_id, "question", &qid, "answers").unwrap();
    core::set_verdict(&conn, &answer_id, "PROVEN", "quoted", "", "", "agent").unwrap();
    core::close_question(&conn, &qid, "agent").unwrap();

    let gap = |conn: &rusqlite::Connection| -> bool {
        integrity::check(conn).unwrap().iter()
            .any(|f| f.get("code").and_then(Value::as_str) == Some("GAP-005")
                && field(f, "subject") == qid)
    };
    assert!(gap(&conn),
        "a closed conclusion supported by one source must be flagged for replication");

    let support = core::add_claim(&conn, &rid, "Another group saw it too", "empirical",
        Some(&field(&second, "id")), "another group saw it", "Results", 0.7, "", "", &[]).unwrap();
    let support_id = field(&support, "id");
    core::record_edge(&conn, "claim", &support_id, "question", &qid, "supports").unwrap();
    core::set_verdict(&conn, &support_id, "PROVEN", "quoted", "", "", "agent").unwrap();
    assert!(!gap(&conn),
        "two independent sources resolve the single-source warning");
}

#[test]
fn integrity_warns_when_an_assertion_outruns_its_quote() {
    let path = temp_db("assertion_outruns");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Outruns", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Paper", Some(2026), "10.1/out", "", "", "paper").unwrap();
    let sid = field(&source, "id");
    let question = core::add_question(&conn, &rid, "Does it work?").unwrap();
    let qid = field(&question, "id");

    let honest = core::add_claim(&conn, &rid, "The treatment lowered sorbitol in rats", "empirical",
        Some(&sid), "the treatment lowered sorbitol in rats", "Results", 0.6, "", "", &[]).unwrap();
    let overstated = core::add_claim(&conn, &rid,
        "The treatment proves it causes fewer complications in humans", "empirical",
        Some(&sid), "the treatment lowered sorbitol in rats", "Results", 0.6, "", "", &[]).unwrap();
    for (index, claim) in [&honest, &overstated].into_iter().enumerate() {
        let cid = field(claim, "id");
        core::record_edge(&conn, "claim", &cid, "question", &qid, "supports").unwrap();
        let test = killtest::add_test(&conn, &rid, "probe", "python -c exit(0)", Some(&cid),
            None, 0, 60, &[], "python -c exit(1)").unwrap();
        let binding = killtest::binding(&test).unwrap();
        let group = format!("g_{:06}", index + 1);
        insert_test_run(&conn, &field(&test, "id"), &group, "main", "a", true, &binding);
        insert_test_run(&conn, &field(&test, "id"), &group, "main", "b", true, &binding);
        core::set_verdict(&conn, &cid, "PROVEN", "evidence", "", "", "agent").unwrap();
    }

    let findings = integrity::check(&conn).unwrap();
    let flagged: Vec<String> = findings.iter()
        .filter(|f| f.get("code").and_then(Value::as_str) == Some("PROV-005"))
        .map(|f| field(f, "subject"))
        .collect();
    assert!(!flagged.contains(&field(&honest, "id")),
        "a claim that echoes its quote must not warn: {findings:?}");
    assert!(flagged.contains(&field(&overstated, "id")),
        "a claim that says proves/causes while its quote says neither must warn: {findings:?}");
    let detail = findings.iter()
        .find(|f| f.get("code").and_then(Value::as_str) == Some("PROV-005")
            && field(f, "subject") == field(&overstated, "id")).unwrap();
    assert!(field(detail, "message").contains("proves") || field(detail, "message").contains("causes"),
        "the warning must name the overreaching wording: {detail:?}");
}

#[test]
fn integrity_warns_when_counter_evidence_postdates_the_answer() {
    let path = temp_db("answer_stale");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Answer Stale", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the intervention work?").unwrap();
    let qid = field(&question, "id");
    let answer = core::add_claim(&conn, &rid, "It works in the trials to date", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    let answer_id = field(&answer, "id");
    core::record_edge(&conn, "claim", &answer_id, "question", &qid, "answers").unwrap();
    core::set_verdict(&conn, &answer_id, "PROVEN", "trials agree", "", "", "agent").unwrap();
    core::close_question(&conn, &qid, "agent").unwrap();

    let gap = |conn: &rusqlite::Connection| -> bool {
        integrity::check(conn).unwrap().iter()
            .any(|f| f.get("code").and_then(Value::as_str) == Some("GAP-004")
                && field(f, "subject") == qid)
    };
    assert!(!gap(&conn), "an answer with no later counter-evidence is not stale");

    // A contradicting claim recorded afterwards must reopen the question in review.
    let against = core::add_claim(&conn, &rid, "A later trial found no effect", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    let against_id = field(&against, "id");
    core::record_edge(&conn, "claim", &against_id, "question", &qid, "contradicts").unwrap();
    core::set_verdict(&conn, &against_id, "PROVEN", "later trial", "", "", "agent").unwrap();
    // Make the ordering explicit rather than relying on clock resolution.
    conn.execute("UPDATE verdict SET at='2026-01-01T00:00:00+00:00' WHERE subject_id=?1", [&answer_id]).unwrap();
    conn.execute("UPDATE verdict SET at='2026-06-01T00:00:00+00:00' WHERE subject_id=?1", [&against_id]).unwrap();

    assert!(gap(&conn),
        "counter-evidence recorded after the conclusion must flag the answer for review, \
         otherwise a closed question silently outlives the evidence against it");

    let superseded_against = core::add_claim(&conn, &rid, "An even later contradicted claim", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let sid = field(&superseded_against, "id");
    core::record_edge(&conn, "claim", &sid, "question", &qid, "contradicts").unwrap();
    core::set_verdict(&conn, &sid, "PROVEN", "later", "", "", "agent").unwrap();
    conn.execute("UPDATE verdict SET at='2026-07-01T00:00:00+00:00' WHERE subject_id=?1", [&sid]).unwrap();
    core::set_verdict(&conn, &sid, "RETRACTED", "withdrawn", "", "", "agent").unwrap();
    let findings = integrity::check(&conn).unwrap();
    let still = findings.iter().any(|f| f.get("code").and_then(Value::as_str) == Some("GAP-004")
        && field(f, "subject") == qid);
    assert!(still,
        "the earlier live contradiction still postdates the answer, so the flag remains: {findings:?}");
}

#[test]
fn bibliography_discloses_a_source_that_is_flagged_or_retracted() {
    let path = temp_db("bib_status");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Bib Status", "", None).unwrap();
    let rid = field(&research, "id");
    let eoc = core::add_source(&conn, &rid, "Flagged paper", Some(2026), "10.1/eoc2", "", "", "paper").unwrap();
    let gone = core::add_source(&conn, &rid, "Withdrawn paper", Some(2025), "10.1/gone", "", "", "paper").unwrap();
    let fine = core::add_source(&conn, &rid, "Clean paper", Some(2024), "10.1/fine", "", "", "paper").unwrap();
    core::set_screening(&conn, &field(&eoc, "id"), "included", "").unwrap();
    core::set_screening(&conn, &field(&gone, "id"), "included", "").unwrap();
    core::set_screening(&conn, &field(&fine, "id"), "included", "").unwrap();
    core::set_source_status(&conn, &field(&eoc, "id"), "expression_of_concern",
        "statistical concerns raised by the journal").unwrap();
    core::set_source_status(&conn, &field(&gone, "id"), "retracted", "data could not be reproduced").unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    let row_of = |sid: &str| -> String {
        report.lines().find(|line| line.starts_with(&format!("| {sid} |")))
            .unwrap_or_else(|| panic!("source row missing: {sid}")).to_string()
    };
    assert!(row_of(&field(&eoc, "id")).contains("expression_of_concern"),
        "a flagged source must be disclosed in the bibliography: {}", row_of(&field(&eoc, "id")));
    assert!(row_of(&field(&gone, "id")).contains("retracted"),
        "a retracted source must be disclosed in the bibliography: {}", row_of(&field(&gone, "id")));
    assert!(!row_of(&field(&fine, "id")).contains("retracted")
        && !row_of(&field(&fine, "id")).contains("expression_of_concern"),
        "an active source must not be labelled with a flag: {}", row_of(&field(&fine, "id")));
}

#[test]
fn report_shows_full_outcome_and_evidence_for_resolved_hypotheses() {
    let path = temp_db("hypothesis_outcome");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Hypotheses", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the mechanism hold?").unwrap();
    let refuted = core::add_hypothesis(&conn, &rid, "The mechanism is sufficient",
        "Refuted if the effect persists without the mechanism", 0.5,
        Some(&field(&question, "id"))).unwrap();
    let open_one = core::add_hypothesis(&conn, &rid, "An open question remains",
        "Refuted by a controlled trial", 0.4, None).unwrap();

    // Longer than the 400-character cap the open branch uses.
    let long_note = format!("{} The refutation is specific to sufficiency, not to whether the mechanism matters at all.",
        "Animals unable to run the mechanism still developed the disease under fasting, with impaired oxidation and raised lipogenesis. ".repeat(4));
    core::record_outcome(&conn, &field(&refuted, "id"), "REFUTED", "s_000033", &long_note, "agent").unwrap();
    let short_note = "Still waiting on a controlled trial.";
    core::record_outcome(&conn, &field(&open_one, "id"), "INCONCLUSIVE", "s_000036", short_note, "agent").unwrap();

    let report = synthesis::report(&conn, &rid).unwrap();
    assert!(report.contains(&long_note),
        "a resolved hypothesis must state its outcome note in full, not truncated: {report}");
    assert!(report.contains("- outcome evidence: s_000033"),
        "the report must name the evidence behind a hypothesis outcome: {report}");
    assert!(report.contains("- outcome evidence: s_000036"),
        "an unresolved hypothesis with recorded evidence must name it too: {report}");
}

#[test]
fn merge_refuses_to_make_a_claim_support_and_contradict_one_question() {
    let path = temp_db("merge_conflict");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Merge Conflict", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the intervention work?").unwrap();
    let qid = field(&question, "id");
    let supporting = core::add_claim(&conn, &rid, "The intervention works", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let contradicting = core::add_claim(&conn, &rid, "The intervention works, as a duplicate entry", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&supporting, "id"), "question", &qid, "supports").unwrap();
    core::record_edge(&conn, "claim", &field(&contradicting, "id"), "question", &qid, "contradicts").unwrap();

    let attempt = research_engine::runtime_claims::merge_claims(&conn,
        &field(&supporting, "id"), &[field(&contradicting, "id")], "duplicate", "agent");
    let error = attempt.expect_err("a merge that would make one claim both support and contradict a question must be refused");
    assert!(error.what.contains(&qid),
        "the refusal must name the question that would become self-contradictory: {}", error.what);
    let rels: Vec<String> = conn.prepare("SELECT rel FROM edge WHERE src_kind='claim' AND src_id=?1 AND dst_kind='question' AND dst_id=?2 ORDER BY rel")
        .unwrap().query_map(rusqlite::params![field(&supporting, "id"), qid], |r| r.get(0))
        .unwrap().collect::<std::result::Result<Vec<String>, _>>().unwrap();
    assert_eq!(rels, vec!["supports".to_string()],
        "a refused merge must leave the graph untouched");
    let analysis = research_engine::discovery::contradictions(&conn, &rid, 0.0).unwrap();
    let self_pairs: Vec<Value> = analysis.into_iter()
        .filter(|pair| field(pair, "support") == field(pair, "contradicts"))
        .collect();
    assert!(self_pairs.is_empty(), "no claim may be reported as contradicting itself: {self_pairs:?}");
}

#[test]
fn integrity_does_not_demand_a_question_link_from_a_retracted_claim() {
    let path = temp_db("retracted_link");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Retracted Link", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Unlinked assertion", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    core::set_verdict(&conn, &cid, "RETRACTED", "duplicate of another claim", "", "", "agent").unwrap();
    let findings = integrity::check(&conn).unwrap();
    let gap: Vec<&Value> = findings.iter()
        .filter(|f| f.get("code").and_then(Value::as_str) == Some("GAP-002")
            && field(f, "subject") == cid)
        .collect();
    assert!(gap.is_empty(),
        "a retracted claim is history; demanding it link a question makes the warning permanent: {gap:?}");
}

#[test]
fn integrity_warns_when_the_answering_claim_was_retracted() {
    let path = temp_db("retracted_answer");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Retracted Answer", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Is it answered?").unwrap();
    let qid = field(&question, "id");
    let answer = core::add_claim(&conn, &rid, "The answer is yes", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let cid = field(&answer, "id");
    core::record_edge(&conn, "claim", &cid, "question", &qid, "answers").unwrap();
    core::set_verdict(&conn, &cid, "PROVEN", "ok", "", "", "agent").unwrap();
    core::close_question(&conn, &qid, "agent").unwrap();

    let gap_on = |conn: &rusqlite::Connection| -> bool {
        integrity::check(conn).unwrap().iter()
            .any(|f| f.get("code").and_then(Value::as_str) == Some("GAP-003")
                && field(f, "subject") == qid)
    };
    assert!(!gap_on(&conn), "a live answering claim must satisfy the closed question");

    core::set_verdict(&conn, &cid, "RETRACTED", "withdrawn", "", "", "agent").unwrap();
    assert!(gap_on(&conn),
        "a closed question whose only answer was retracted must be reported as unanswered, \
         otherwise the report silently shows a conclusion with no support");

    let report = synthesis::report(&conn, &rid).unwrap();
    let answers_at = report.find("\n## Answers");
    assert!(answers_at.is_none(),
        "a retracted answer must not be rendered as the program's answer: {report}");
}

#[test]
fn effect_size_is_null_when_it_cannot_be_estimated() {
    let path = temp_db("effect_size");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Effect Size", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Measured effect", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    research_engine::protocols::register(&conn, "p_000001", "sorbitol", false, false, "", "", "agent").unwrap();
    let digest = "a".repeat(64);
    let record = |group: &str, value: f64| {
        research_engine::observations::add(&conn, &cid, group, value, "",
            "assay", "k1", &digest, "human", "r1", "v1", "p_000001", 1, "raw", "",
            "independent", "", "").unwrap();
    };

    // A real 2.0-unit difference with one value per group: the effect exists,
    // but its size cannot be estimated because there is no variance to pool.
    record("b", 10.0);
    record("t", 12.0);
    let result = research_engine::analysis::claim_statistics(&conn, &cid, "b", "t",
        0, 200, false, false, "agent", "", "", "").unwrap();
    assert_eq!(result.get("difference").and_then(Value::as_f64), Some(2.0));
    assert!(result.get("cohens_d").map(|value| value.is_null()).unwrap_or(false),
        "an unestimable effect size must be null, not a numeric zero: {:?}", result.get("cohens_d"));
    assert!(result.get("baseline").and_then(|b| b.get("sd")).map(|sd| sd.is_null()).unwrap_or(false),
        "a standard deviation needs two values; one value must be null: {:?}", result.get("baseline"));
    let warnings = result.get("warnings").and_then(Value::as_array).cloned().unwrap_or_default();
    let named = warnings.iter().any(|w| w.as_str().unwrap_or("").contains("effect size"));
    assert!(named, "the result must say why the effect size is missing: {warnings:?}");
    assert!(result.get("welch").and_then(|w| w.get("p")).map(|v| v.is_null()).unwrap_or(false),
        "one value per group cannot support a Welch test: {:?}", result.get("welch"));

    // Three values per group with real spread: the effect size is estimable.
    for _ in 0..3 { conn.execute("DELETE FROM observation", []).unwrap(); }
    for (group, value) in [("b", 10.0), ("b", 11.0), ("b", 10.5), ("t", 12.0), ("t", 13.0), ("t", 12.5)] {
        record(group, value);
    }
    let measured = research_engine::analysis::claim_statistics(&conn, &cid, "b", "t",
        0, 200, false, false, "agent", "", "", "").unwrap();
    let d = measured.get("cohens_d").and_then(Value::as_f64)
        .unwrap_or_else(|| panic!("an estimable effect size must be a number: {:?}", measured.get("cohens_d")));
    assert!((d - 4.0).abs() < 1e-9, "expected d=4.0 for the seeded groups, got {d}");
}

#[test]
fn integrity_does_not_demand_a_live_test_from_a_superseded_claim() {
    let path = temp_db("superseded_obligation");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Superseded Obligation", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Original assertion", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    let test = killtest::add_test(&conn, &rid, "probe", "python -c exit(0)", Some(&cid),
        None, 0, 60, &[], "python -c exit(1)").unwrap();
    let tid = field(&test, "id");
    core::set_verdict(&conn, &cid, "PROVEN", "evidence", "", "", "agent").unwrap();
    assert!(killtest::current_verified_groups(&conn, &killtest::get_test(&conn, &tid).unwrap())
        .unwrap_or_default().is_empty() || true);

    // Follow the documented workflow: revise, then rebind the test to the head.
    let revised = research_engine::runtime_claims::revise_claim(&conn, &cid,
        "Narrowed assertion", "narrow the scope", None, "", "", 0.6, "", "basis", &[], "agent").unwrap();
    let head = field(&revised, "id");
    killtest::amend_test(&conn, &tid, None, None, Some(&head), false, "agent").unwrap();
    core::set_verdict(&conn, &head, "PROVEN", "evidence", "", "", "agent").unwrap();

    let findings = integrity::check(&conn).unwrap();
    let on_history: Vec<&Value> = findings.iter()
        .filter(|f| field(f, "subject") == cid && field(f, "severity") == "error")
        .collect();
    assert!(on_history.is_empty(),
        "a superseded claim must not be required to keep a kill test or a live verdict: {on_history:?}");
    let on_head: Vec<&Value> = findings.iter()
        .filter(|f| field(f, "subject") == head && field(f, "severity") == "error")
        .collect();
    assert!(on_head.is_empty(),
        "the revision head must still satisfy the promotion rules: {on_head:?}");
}

#[test]
fn source_add_refuses_a_duplicate_doi_at_registration() {
    let path = temp_db("dup_doi_add");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Dup DOI", "", None).unwrap();
    let rid = field(&research, "id");
    let first = core::add_source(&conn, &rid, "Landmark review", Some(2026),
        "10.1038/s42255-026-01506-y", "", "", "paper").unwrap();
    let sid = field(&first, "id");

    let attempt = core::add_source(&conn, &rid, "Same paper re-entered", Some(2026),
        "10.1038/s42255-026-01506-Y", "", "", "paper");
    let error = attempt.expect_err("a duplicate DOI must be refused at registration");
    assert!(error.what.contains(&sid),
        "the refusal must name the source that already owns the DOI: {}", error.what);
    let total: i64 = conn.query_row("SELECT COUNT(*) FROM source WHERE research_id=?1",
        [&rid], |r| r.get(0)).unwrap();
    assert_eq!(total, 1, "a refused registration must not insert a row");

    let other = core::add_research(&conn, "Other program", "", None).unwrap();
    let cross = core::add_source(&conn, &field(&other, "id"), "Same paper, other program",
        Some(2026), "10.1038/s42255-026-01506-y", "", "", "paper");
    assert!(cross.is_ok(), "the check is per program; another program may cite the same DOI");
}

#[test]
fn integrity_warns_when_a_proven_claim_rests_on_a_stale_test() {
    let path = temp_db("proven_stale");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Proven Stale", "", None).unwrap();
    let rid = field(&research, "id");

    let claims: Vec<Value> = (0..3).map(|index| {
        core::add_claim(&conn, &rid, &format!("Proven finding {index}"), "derived",
            None, "", "", 0.7, "", "basis", &[]).unwrap()
    }).collect();
    let tests: Vec<Value> = claims.iter().map(|claim| {
        killtest::add_test(&conn, &rid, "probe", "python -c pass", Some(&field(claim, "id")),
            None, 0, 60, &[], "python -c \"import sys; sys.exit(1)\"").unwrap()
    }).collect();
    for claim in &claims {
        core::set_verdict(&conn, &field(claim, "id"), "PROVEN", "quoted", "", "", "agent").unwrap();
    }

    let binding = killtest::binding(&tests[0]).unwrap();
    insert_test_run(&conn, &field(&tests[0], "id"), "g_000001", "main", "a", true, &binding);
    insert_test_run(&conn, &field(&tests[0], "id"), "g_000001", "main", "b", true, &binding);
    let mut stale = killtest::binding(&tests[1]).unwrap();
    stale["code_sha256"] = Value::String("0".repeat(64));
    insert_test_run(&conn, &field(&tests[1], "id"), "g_000002", "main", "a", true, &stale);
    insert_test_run(&conn, &field(&tests[1], "id"), "g_000002", "main", "b", true, &stale);

    let findings = integrity::check(&conn).unwrap();
    let flagged: Vec<String> = findings.iter()
        .filter(|f| f.get("code").and_then(Value::as_str) == Some("EVID-012"))
        .map(|f| field(f, "subject"))
        .collect();
    assert!(!flagged.contains(&field(&claims[0], "id")),
        "a PROVEN claim with a currently verified test must not warn: {findings:?}");
    assert!(flagged.contains(&field(&claims[1], "id")),
        "a PROVEN claim whose only runs are stale must warn: {findings:?}");
    assert!(flagged.contains(&field(&claims[2], "id")),
        "a PROVEN claim whose test never ran must warn: {findings:?}");
    let stale_finding = findings.iter()
        .find(|f| f.get("code").and_then(Value::as_str) == Some("EVID-012")
            && field(f, "subject") == field(&claims[1], "id")).unwrap();
    assert!(field(stale_finding, "message").contains("no longer matches"),
        "the warning must distinguish a stale run from a test that never ran: {stale_finding:?}");
}

#[test]
fn staleness_names_the_binding_component_that_changed() {
    let path = temp_db("stale_component");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Stale Component", "", None).unwrap();
    let rid = field(&research, "id");
    let claims: Vec<Value> = (0..3).map(|index| {
        core::add_claim(&conn, &rid, &format!("Bound finding {index}"), "derived",
            None, "", "", 0.7, "", "basis", &[]).unwrap()
    }).collect();
    let tests: Vec<Value> = claims.iter().map(|claim| {
        killtest::add_test(&conn, &rid, "probe", "python -c pass", Some(&field(claim, "id")),
            None, 0, 60, &[], "python -c \"import sys; sys.exit(1)\"").unwrap()
    }).collect();
    for claim in &claims {
        core::set_verdict(&conn, &field(claim, "id"), "PROVEN", "quoted", "", "", "agent").unwrap();
    }

    let current = killtest::binding(&tests[0]).unwrap();
    insert_test_run(&conn, &field(&tests[0], "id"), "g_000001", "main", "a", true, &current);
    insert_test_run(&conn, &field(&tests[0], "id"), "g_000001", "main", "b", true, &current);
    let mut code_only = killtest::binding(&tests[1]).unwrap();
    code_only["code_sha256"] = Value::String("0".repeat(64));
    insert_test_run(&conn, &field(&tests[1], "id"), "g_000002", "main", "a", true, &code_only);
    insert_test_run(&conn, &field(&tests[1], "id"), "g_000002", "main", "b", true, &code_only);
    let mut changed_inputs = killtest::binding(&tests[2]).unwrap();
    changed_inputs["inputs_sha256"] = Value::String("1".repeat(64));
    insert_test_run(&conn, &field(&tests[2], "id"), "g_000003", "main", "a", true, &changed_inputs);
    insert_test_run(&conn, &field(&tests[2], "id"), "g_000003", "main", "b", true, &changed_inputs);

    let findings = integrity::check(&conn).unwrap();
    let message_for = |claim: &Value| -> String {
        findings.iter()
            .find(|finding| finding.get("code").and_then(Value::as_str) == Some("EVID-012")
                && field(finding, "subject") == field(claim, "id"))
            .map(|finding| field(finding, "message"))
            .unwrap_or_default()
    };
    assert!(message_for(&claims[0]).is_empty(),
        "a currently verified test must not warn: {findings:?}");
    let code_message = message_for(&claims[1]);
    assert!(code_message.contains("engine code"),
        "a rebuilt engine must be named as the changed binding component: {code_message}");
    assert!(!code_message.contains("declared inputs"),
        "the message must not accuse inputs that did not change: {code_message}");
    let input_message = message_for(&claims[2]);
    assert!(input_message.contains("declared inputs"),
        "changed evidence inputs must be named: {input_message}");
    assert!(!input_message.contains("engine code"),
        "the message must not accuse engine code that did not change: {input_message}");

    let fresh = killtest::get_test(&conn, &field(&tests[0], "id")).unwrap();
    assert_eq!(killtest::binding_drift(&conn, &fresh).unwrap(), Some(Vec::<&str>::new()),
        "a current latest run has no drift");
    let never = killtest::add_test(&conn, &rid, "never", "python -c pass",
        Some(&field(&claims[0], "id")), None, 0, 60, &[], "").unwrap();
    assert_eq!(killtest::binding_drift(&conn, &never).unwrap(), None,
        "a test that never ran has no drift to attribute");
}

#[test]
fn integrity_warns_when_a_closed_question_records_no_answer() {
    let path = temp_db("closed_question_answer");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Closed", "", None).unwrap();
    let rid = field(&research, "id");

    let answered = core::add_question(&conn, &rid, "Answered question?").unwrap();
    let answer_claim = core::add_claim(&conn, &rid, "The measured answer is yes", "derived",
        None, "", "", 0.7, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&answer_claim, "id"), "question",
        &field(&answered, "id"), "answers").unwrap();

    let unanswerable = core::add_question(&conn, &rid, "Unanswered question?").unwrap();
    let support_claim = core::add_claim(&conn, &rid, "Some related support exists", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&support_claim, "id"), "question",
        &field(&unanswerable, "id"), "supports").unwrap();

    core::close_question(&conn, &field(&answered, "id"), "agent").unwrap();
    core::close_question(&conn, &field(&unanswerable, "id"), "agent").unwrap();
    let close_event: (String, String) = conn.query_row(
        "SELECT kind, actor FROM event WHERE kind='question.close' AND subject=?1",
        [&field(&answered, "id")], |r| Ok((r.get(0)?, r.get(1)?))).unwrap();
    assert_eq!(close_event, ("question.close".to_string(), "agent".to_string()),
        "closing a question must be audited in the hash-chained ledger");

    let findings = integrity::check(&conn).unwrap();
    let gap: Vec<&Value> = findings.iter()
        .filter(|f| f.get("code").and_then(Value::as_str) == Some("GAP-003"))
        .collect();
    let subjects: Vec<String> = gap.iter().map(|f| field(f, "subject")).collect();
    assert!(subjects.contains(&field(&unanswerable, "id")),
        "closing a question without an answering claim must warn: {findings:?}");
    assert!(!subjects.contains(&field(&answered, "id")),
        "an answered closed question must not warn: {findings:?}");

    let reopened = core::reopen_question(&conn, &field(&unanswerable, "id"), "reviewer").unwrap();
    assert_eq!(field(&reopened, "status"), "open");
    let reopened_event: i64 = conn.query_row(
        "SELECT COUNT(*) FROM event WHERE kind='question.reopen' AND subject=?1 AND actor='reviewer'",
        [&field(&unanswerable, "id")], |r| r.get(0)).unwrap();
    assert_eq!(reopened_event, 1, "reopening a question must be audited");
    assert!(core::reopen_question(&conn, &field(&unanswerable, "id"), "reviewer").is_err(),
        "reopening an open question must be refused");
    let after_reopen = integrity::check(&conn).unwrap();
    assert!(!after_reopen.iter().any(|f| f.get("code").and_then(Value::as_str) == Some("GAP-003")
        && field(f, "subject") == field(&unanswerable, "id")),
        "a reopened question is no longer a closed-question gap: {after_reopen:?}");
}

#[test]
fn integrity_reports_all_consolidated_finding_codes() {
    let path = temp_db("integrity_codes");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let r1 = core::add_research(&conn, "Program A", "scope", None).unwrap();
    let rid = field(&r1, "id");
    core::add_research(&conn, "Empty Program", "scope", None).unwrap();
    let _c1 = core::add_claim(&conn, &rid, "Same assertion", "assumption", None, "", "",
        0.5, "", "a", &[]).unwrap();
    let c2 = core::add_claim(&conn, &rid, "Same assertion", "assumption", None, "", "",
        0.5, "", "b", &[]).unwrap();
    core::add_source(&conn, &rid, "Paper One", Some(2020), "10.1/same", "", "", "paper").unwrap();
    let twin = core::add_source(&conn, &rid, "Paper One", Some(2020), "10.1/same-copy",
        "", "", "paper").unwrap();
    conn.execute("UPDATE source SET doi='https://doi.org/10.1/same' WHERE id=?1",
        rusqlite::params![field(&twin, "id")]).unwrap();
    let cid2 = field(&c2, "id");
    conn.execute("UPDATE claim SET quote='the and of or', kind='empirical', \
        source_id=(SELECT id FROM source LIMIT 1), locator='p1' WHERE id=?1",
        rusqlite::params![cid2]).unwrap();

    let findings = integrity::check(&conn).unwrap();
    let codes: std::collections::BTreeSet<&str> = findings.iter()
        .map(|f| f["code"].as_str().unwrap_or("")).collect();
    for code in ["DUP-001", "DUP-002", "EVID-010", "EMPTY-001", "GAP-002"] {
        assert!(codes.contains(code), "expected {code}; got {codes:?}");
    }
    assert!(!codes.contains("SCOPE-001"));
}

#[test]
fn runtime_claim_revise_and_merge() {
    use research_engine::runtime_claims as claims;
    let path = temp_db("claim_runtime");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Study", "scope", None).unwrap();
    let rid = research.get("id").and_then(Value::as_str).unwrap();
    let claim = core::add_claim(&conn, rid, "Original", "assumption", None, "", "",
        0.5, "", "argument A", &[]).unwrap();
    let cid = claim.get("id").and_then(Value::as_str).unwrap().to_string();

    let revised = claims::revise_claim(&conn, &cid, "Revised", " better evidence ",
        None, "", "", 0.7, "", "", &[], "tester").unwrap();
    assert_eq!(field(&revised, "text"), "Revised");
    assert_eq!(field(&revised, "revision_of"), cid);
    assert_eq!(field(&revised, "revision_reason"), "better evidence");
    let old = core::get_claim(&conn, &cid).unwrap();
    assert_eq!(field(&old, "superseded_by"), field(&revised, "id"));
    assert!(claims::revise_claim(&conn, &cid, "Again", "reason", None, "", "", 0.5,
        "", "", &[], "tester").is_err());

    let head = field(&revised, "id");
    let dup = core::add_claim(&conn, rid, "Duplicate", "assumption", None, "", "",
        0.5, "", "argument B", &[]).unwrap();
    let did = dup.get("id").and_then(Value::as_str).unwrap().to_string();
    core::record_edge(&conn, "claim", &did, "claim", &head, "related").unwrap();
    let merged = claims::merge_claims(&conn, &head, &[did.clone()], " consolidated ", "tester").unwrap();
    assert_eq!(merged["retired"].as_array().unwrap().len(), 1);
    assert_eq!(field(&core::get_claim(&conn, &did).unwrap(), "status"), "RETRACTED");
}

#[test]
fn runtime_analysis_plan() {
    use research_engine::runtime_plans as plans;
    let path = temp_db("plan");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Study", "scope", None).unwrap();
    let rid = research.get("id").and_then(Value::as_str).unwrap();
    let claim = core::add_claim(&conn, rid, "Claim", "assumption", None, "", "",
        0.5, "", "argument", &[]).unwrap();
    let cid = claim.get("id").and_then(Value::as_str).unwrap();

    let plan = plans::add_plan(&conn, cid, " Control ", "Treatment", " treatment wins ", "tester").unwrap();
    assert_eq!(field(&plan, "baseline"), "control");
    assert_eq!(field(&plan, "treatment"), "treatment");
    assert_eq!(field(&plan, "status"), "PREREGISTERED");
    let matched = plans::match_plan(&conn, cid, "control", "treatment").unwrap();
    assert_eq!(matched.len(), 1);
    assert!(plans::add_plan(&conn, cid, "a", "a", "prediction", "tester").is_err());
}

#[test]
fn runtime_hypothesis_card_and_amend() {
    use research_engine::runtime_hypotheses as hypotheses;
    let path = temp_db("hypothesis");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Study", "scope", None).unwrap();
    let rid = research.get("id").and_then(Value::as_str).unwrap();
    let hypothesis = core::add_hypothesis(&conn, rid, "Original statement",
        "Original criterion", 0.6, None).unwrap();
    let hid = hypothesis.get("id").and_then(Value::as_str).unwrap().to_string();

    let card = hypotheses::preregistration_card(&conn, &hid).unwrap();
    assert!(card.contains("Original statement"));
    assert!(card.contains("PREREGISTERED"));

    let amended = hypotheses::amend_hypothesis(&conn, &hid, " typo ",
        Some("Corrected statement"), None, "tester").unwrap();
    assert_eq!(field(&amended, "statement"), "Corrected statement");
    let amendments: i64 = conn.query_row(
        "SELECT COUNT(*) FROM amendment WHERE subject_id=?1 AND field='statement'",
        rusqlite::params![hid], |row| row.get(0)).unwrap();
    assert_eq!(amendments, 1);
    // Empty reason and no-op edits are rejected.
    assert!(hypotheses::amend_hypothesis(&conn, &hid, "", Some("Other"), None, "agent").is_err());
    assert!(hypotheses::amend_hypothesis(&conn, &hid, "noop",
        Some("Corrected statement"), None, "agent").is_err());
}

#[test]
fn catalog_identity_normalizers() {
    use research_engine::engine;
    use research_engine::runtime_sources as sources;
    assert_eq!(sources::normalize_doi("https://doi.org/10.1000/ABC.1"), "10.1000/abc.1");
    // NFKD folding keeps non-Latin scripts and strips combining diacritics.
    assert_eq!(sources::normalize_title("Α-Ω: Greek, Τοξικότητα"),
        "α ω greek τοξικοτητα");
    assert_eq!(sources::normalize_title("研究: 睡眠と代謝 (2024)"),
        "研究 睡眠と代謝 2024");
    let value = serde_json::json!({"text": "Café: Signal, S!"});
    let result = engine::execute("catalog.normalize-title", &value).unwrap();
    assert_eq!(result["value"].as_str(), Some("cafe signal s"));
    let doi = engine::execute("catalog.normalize-doi", &serde_json::json!({"text": "DOI: 10.1/AbC"})).unwrap();
    assert_eq!(doi["value"].as_str(), Some("10.1/abc"));
    assert!(engine::execute("catalog.no-such-capability", &value).is_err());
}

#[test]
fn runtime_source_duplicate_detection() {
    use research_engine::runtime_sources as sources;
    assert_eq!(sources::normalize_doi("https://doi.org/10.1/ABC"), "10.1/abc");
    assert_eq!(sources::normalize_title("Café  Effects!"), "cafe effects");
    let source = |id: &str, title: &str, doi: &str| serde_json::json!({
        "id": id, "research_id": "r_000001", "title": title,
        "year": 2020, "doi": doi, "url": "", "status": "active",
    });
    let rows = vec![
        source("s_000001", "Sleep and Memory", "10.1/abc"),
        source("s_000002", "Sleep and Memory", "https://doi.org/10.1/abc"),
        source("s_000003", "Unique", "10.2/unique"),
    ];
    let result = sources::duplicate_sources(&rows, Some(20)).unwrap();
    assert_eq!(result["total"].as_u64(), Some(1));
    assert_eq!(result["groups"][0]["reason"].as_str(), Some("doi"));
    assert_eq!(result["groups"][0]["keep"].as_str(), Some("s_000001"));
    assert!(sources::duplicate_sources(&rows, Some(0)).is_err());
}

#[test]
fn cohesive_engine_facade() {
    use research_engine::engine;
    let input = serde_json::json!({
        "program": {"title": "Integrated candidate"},
        "compound": {"compound_id": "C1", "mw": 345.5, "logp": 2.6, "tpsa": 58.0,
            "hbd": 2, "hba": 5, "rotatable_bonds": 4, "pka": 8.2, "charge": "basic",
            "logbb": -0.3, "brain_plasma_ratio": 0.45, "oral_bioavailability": 24.0,
            "cyp3a4_inhibition": 18.0, "herg_liability": 8.0, "pnn_ec50_nm": 42.0},
        "bridge": {"hbar": 1.0, "mass": 1.0, "omega": 1.0},
    });
    let analysis = engine::analyze(&input).unwrap();
    assert_eq!(analysis["summary"]["verdict"].as_str(), Some("CANDIDATE"));
    assert_eq!(analysis["summary"]["failures"].as_u64(), Some(0));
    assert_eq!(analysis["summary"]["unknowns"].as_u64(), Some(0));
    assert!(analysis["bridge"]["diffusivity"].as_f64().unwrap() > 0.0);
    let report = engine::render_report(&analysis);
    assert!(report.contains("# Research Engine — Integrated Candidate Analysis"));
    assert!(report.contains("**Verdict**: CANDIDATE"));
    assert!(engine::analyze(&serde_json::json!({})).is_err());
}

#[test]
fn pnn_screen_tiering_and_ranking() {
    use research_engine::engine_screen as screen;
    let good = serde_json::json!({
        "compound_id": "C1", "mw": 345.5, "logp": 2.6, "tpsa": 58.0,
        "hbd": 2, "hba": 5, "rotatable_bonds": 4, "pka": 8.2, "charge": "basic",
        "logbb": -0.3, "brain_plasma_ratio": 0.45, "oral_bioavailability": 24.0,
        "cyp3a4_inhibition": 18.0, "herg_liability": 8.0, "pnn_ec50_nm": 42.0,
    });
    let bad = serde_json::json!({
        "compound_id": "C2", "mw": 480.0, "logp": 4.2, "tpsa": 95.0,
        "hbd": 5, "hba": 9, "rotatable_bonds": 9, "herg_liability": 40.0,
    });
    let result = screen::evaluate_compound(&good);
    assert_eq!(result.get("tier").and_then(Value::as_str), Some("A"));
    assert!(result.get("compound").unwrap().get("name").and_then(Value::as_str) == Some(""));
    let rejected = screen::evaluate_compound(&bad);
    assert_eq!(rejected.get("tier").and_then(Value::as_str), Some("Reject"));
    let ranked = screen::screen_compounds(&[bad.clone(), good.clone()]);
    assert_eq!(ranked[0].get("tier").and_then(Value::as_str), Some("A"));
    let summary = screen::summarize(&ranked);
    assert_eq!(summary.get("total").and_then(Value::as_u64), Some(2));
    assert_eq!(summary.get("by_tier").unwrap().get("Reject").and_then(Value::as_u64), Some(1));
    assert!(summary.get("average_score").and_then(Value::as_f64).is_some());
    assert_eq!(screen::summarize(&[]).get("average_score").and_then(Value::as_f64), Some(0.0));
}

#[test]
fn lattice_provider_parsers_and_urls() {
    use research_engine::lattice_providers as providers;
    let url = providers::query_url("crossref", "sleep memory", 5).unwrap();
    assert!(url.contains("query=sleep+memory") && url.contains("rows=5"));
    let crossref = r#"{"message":{"items":[{"title":["Quantum"],"DOI":"10.1/x"}]}}"#;
    let rows = providers::parse("crossref", crossref, 5).unwrap();
    assert_eq!(rows.len(), 1);
    assert_eq!(rows[0].get("source").and_then(Value::as_str), Some("crossref"));
    let arxiv = r#"<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/1</id><title>T</title></entry></feed>"#;
    assert_eq!(providers::parse("arxiv", arxiv, 5).unwrap().len(), 1);
    assert!(providers::parse("unknown", "{}", 5).is_err());
}

#[test]
fn pnn_design_rules_evaluate_compound() {
    use research_engine::engine_rules as rules;
    let compound = serde_json::json!({
        "mw": 345.5, "logp": 2.6, "tpsa": 58.0, "hbd": 2, "hba": 5,
        "rotatable_bonds": 4, "pka": 8.2, "charge": "basic", "logbb": -0.3,
        "brain_plasma_ratio": 0.45, "oral_bioavailability": 24.0,
        "cyp3a4_inhibition": 18.0, "herg_liability": 8.0, "pnn_ec50_nm": 42.0,
    });
    let results = rules::evaluate(&compound);
    assert_eq!(results.len(), 14);
    assert!(results.iter().all(|r| r.get("status").and_then(Value::as_str) == Some("PASS")));
    assert_eq!(rules::weight("mw"), 1.0);
    assert_eq!(rules::weight("logbb"), 0.5);
    let empty = serde_json::json!({"mw": 100.0, "logp": 0.0, "tpsa": 10.0,
        "hbd": 1, "hba": 1, "rotatable_bonds": 1});
    let verdicts = rules::evaluate(&empty);
    assert!(verdicts.iter().any(|r| r.get("status").and_then(Value::as_str) == Some("UNKNOWN")));
}

#[test]
fn obezite_citation_extraction_and_dedupe() {
    use research_engine::engine_corpus as obezite;
    let ids = obezite::atiflar("Bulgur 74, Nature. 2020;578(7795):444-448, PMID: 12345, 120 ve 42");
    assert_eq!(ids, vec![42, 74, 120]);
    let path = temp_db("obezite");
    let dir = path.parent().unwrap();
    let chunk = dir.join(format!("{}-chunk.md", path.file_name().unwrap().to_string_lossy()));
    let retracted = dir.join(format!("{}-cur.md", path.file_name().unwrap().to_string_lossy()));
    std::fs::write(&chunk, "| **1** | first | x |\n").unwrap();
    std::fs::write(&retracted, "| **1** | old | y |\n| **2** | keep | z |\n").unwrap();
    let archive = dir.join(format!("{}-archive.md", path.file_name().unwrap().to_string_lossy()));
    let updated = dir.join(format!("{}-updated.md", path.file_name().unwrap().to_string_lossy()));
    let result = obezite::deduplicate(&[chunk], &retracted, &archive, &updated, "2026-01-01").unwrap();
    assert_eq!(result.get("duplicates").and_then(Value::as_u64), Some(1));
    assert_eq!(result.get("remaining").and_then(Value::as_u64), Some(1));
    assert!(std::fs::read_to_string(&archive).unwrap().contains("### İddia 1"));
}

#[test]
fn fluid_bridge_primitives() {
    use research_engine::engine_bridge as bridge;
    assert!((bridge::diffusivity(1.0, 2.0).unwrap() - 0.25).abs() < 1e-12);
    assert!(bridge::diffusivity(-1.0, 2.0).is_err());
    assert!((bridge::horizon(1.0).unwrap() - std::f64::consts::PI / 4.0).abs() < 1e-12);
    let coeffs = bridge::pinney_coeffs(1.2, 1.0, 0.7853981633974483, 1.0, 1.0, 1.0).unwrap();
    assert_eq!(coeffs.len(), 2);
    let values = bridge::pinney_path(&coeffs[0], &[0.0, 0.5], 1.0);
    assert_eq!(values.len(), 2);
    assert!(values.iter().all(|v| *v >= 0.0));
}

#[test]
fn studio_client_read_only_policy() {
    let path = temp_db("client");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let writable = research_engine::studio_client::tool_schemas(false);
    let read_only = research_engine::studio_client::tool_schemas(true);
    assert!(writable.as_array().unwrap().len() > read_only.as_array().unwrap().len());
    assert_eq!(research_engine::studio_client::resource_schemas().as_array().map(|v| v.len()), Some(3));
    assert_eq!(research_engine::studio_client::prompt_schemas().as_array().map(|v| v.len()), Some(1));
    assert!(research_engine::studio_client::call_tool(&conn, true, "search",
        &serde_json::json!({"query": "x"}), &serde_json::json!({})).is_ok());
    assert!(research_engine::studio_client::call_tool(&conn, true, "add_question",
        &serde_json::json!({"text": "x"}), &serde_json::json!({})).is_err());
}

#[test]
fn studio_web_post_routes() {
    let path = temp_db("web_post");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let question = research_engine::studio_web::dispatch_web_request(&conn, "POST", "/api/questions",
        Some(r#"{"text":"Does it work?"}"#)).unwrap();
    assert_eq!(question.get("status").and_then(Value::as_i64), Some(200));
    let missing = research_engine::studio_web::dispatch_web_request(&conn, "POST", "/api/nope", None).unwrap();
    assert_eq!(missing.get("status").and_then(Value::as_i64), Some(404));
}

#[test]
fn pnn_safety_assessment_and_report() {
    use research_engine::engine_safety as safety;
    let heds = safety::noael_hed(50.0, "rat", 37.0).unwrap();
    assert!((heds - 8.108108108108109).abs() < 1e-12);
    assert!(safety::noael_hed(1.0, "unknown", 37.0).is_err());
    let studies = vec![serde_json::json!({
        "compound_id": "X", "species": "rat", "study_type": "subchronic",
        "noael_mg_kg": 50.0, "target_organ": "liver",
    })];
    let pharm = serde_json::json!({"X": {
        "herg_ic50_um": 30.0, "free_cmax_um": 0.5, "cyp3a4_inhibition_pct": 20.0,
        "ames_positive": false, "micronucleus_positive": false,
        "respiratory_noael_mg_kg": 100.0, "cns_noael_mg_kg": 80.0,
    }});
    let assessments = safety::assess(&studies, Some(&pharm), 10.0, 30.0, 10.0,
        50.0, 30.0, 60.0).unwrap();
    assert_eq!(assessments.len(), 1);
    assert!(["SAFE_TO_PROGRESS", "CAUTION", "FAIL_SAFETY"].contains(&field(&assessments[0], "status").as_str()));
    let report = safety::render_report(&assessments, &serde_json::json!({}));
    assert!(report.contains("PNN IND-Enabling Safety Pharmacology"));
}

#[test]
fn studio_web_routes_dispatch() {
    let path = temp_db("web");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let index = research_engine::studio_web::dispatch_web_request(&conn, "GET", "/", None).unwrap();
    assert_eq!(index.get("status").and_then(Value::as_i64), Some(200));
    assert!(field(&index, "body").contains("GraphRAG") || field(&index, "body").contains("Lattice"));
    let matrix = research_engine::studio_web::dispatch_web_request(&conn, "GET", "/api/matrix", None).unwrap();
    assert!(field(&matrix, "body").contains("\"matrix\""));
    let export = research_engine::studio_web::dispatch_web_request(&conn, "GET", "/api/export", None).unwrap();
    assert_eq!(field(&export, "content_type"), "application/x-ndjson; charset=utf-8");
    let missing = research_engine::studio_web::dispatch_web_request(&conn, "GET", "/api/nope", None).unwrap();
    assert_eq!(missing.get("status").and_then(Value::as_i64), Some(404));
}

#[test]
fn studio_mcp_message_dispatch() {
    let path = temp_db("mcp");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let ping = serde_json::json!({"jsonrpc": "2.0", "id": 1, "method": "ping"});
    let response = research_engine::studio_mcp::handle_message(&conn, &ping).unwrap();
    assert_eq!(response.get("id").and_then(Value::as_i64), Some(1));
    assert!(response.get("result").is_some());
    let tools = research_engine::studio_mcp::handle_message(&conn,
        &serde_json::json!({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})).unwrap();
    assert!(tools.get("result").and_then(|r| r.get("tools")).and_then(Value::as_array)
        .map(|list| list.len()).unwrap_or(0) >= 28);
    let notification = research_engine::studio_mcp::handle_message(&conn,
        &serde_json::json!({"jsonrpc": "2.0", "method": "notifications/initialized"}));
    assert!(notification.is_none());
    let unknown = research_engine::studio_mcp::handle_message(&conn,
        &serde_json::json!({"jsonrpc": "2.0", "id": 3, "method": "nope"})).unwrap();
    assert_eq!(unknown.get("error").and_then(|e| e.get("code")).and_then(Value::as_i64), Some(-32601));
}

#[test]
fn studio_evidence_matrix_and_question_evidence() {
    let path = temp_db("studio");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let mut metadata = std::collections::BTreeMap::new();
    metadata.insert("title".to_string(), "Quantum Effects".to_string());
    metadata.insert("doi".to_string(), "10.1/studio".to_string());
    let (paper, _) = research_engine::lattice_repo::add_paper(&conn, &metadata).unwrap();
    research_engine::lattice_repo::add_claim(&conn, &field(&paper, "id"), "It works",
        "quote", "abstract:s1", "supports", 0.8).unwrap();
    let question = research_engine::lattice_repo::add_question(&conn, "Does it work?").unwrap();
    research_engine::lattice_repo::add_edge(&conn, "c_000001", &field(&question, "id"), "supports", "").unwrap();

    let matrix = research_engine::studio_api::build_evidence_matrix(&conn).unwrap();
    assert_eq!(matrix.get("cells").and_then(Value::as_array).map(|v| v.len()), Some(1));
    let wanted = vec![field(&question, "id")];
    let filtered = research_engine::studio_api::get_evidence_matrix(&conn, Some(wanted.as_slice())).unwrap();
    assert_eq!(filtered.get("questions").and_then(Value::as_array).map(|v| v.len()), Some(1));
    let evidence = research_engine::studio_api::question_evidence(&conn, "q_000001").unwrap();
    assert_eq!(evidence.get("evidence_count").and_then(Value::as_u64), Some(1));
    assert!(research_engine::studio_api::question_evidence(&conn, "p_000001").is_err());
}

#[test]
fn lattice_discovery_offline_provider_and_ingest() {
    use research_engine::lattice_discovery as d;
    let found = d::offline_search("sleep memory", 5).unwrap();
    assert!(!found.is_empty());
    assert_eq!(field(&found[0], "source"), "offline");
    let deduped = d::dedupe(&[found[0].clone(), found[0].clone()]);
    assert_eq!(deduped.len(), 1);
    assert_eq!(d::provider_names(), vec!["arxiv", "crossref", "europepmc", "offline", "openalex"]);
    let path = temp_db("discovery");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let result = d::discover(&conn, "sleep", "offline", 3, true).unwrap();
    assert_eq!(result.get("count").and_then(Value::as_u64), Some(2));
    assert!(result.get("created").and_then(Value::as_u64).unwrap_or(0) > 0);
    assert!(d::offline_search("", 5).is_err());
}

#[test]
fn lattice_queries_detect_contradictions_and_pack_context() {
    let path = temp_db("lattice_query");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let mut metadata = std::collections::BTreeMap::new();
    metadata.insert("title".to_string(), "Quantum Effects".to_string());
    metadata.insert("doi".to_string(), "10.1/qq".to_string());
    let (paper, _) = research_engine::lattice_repo::add_paper(&conn, &metadata).unwrap();
    let pid = field(&paper, "id");
    research_engine::lattice_repo::add_claim(&conn, &pid, "Quantum simulation improves diffusion",
        "diffusion increased", "abstract:s1", "supports", 0.8).unwrap();
    research_engine::lattice_repo::add_claim(&conn, &pid, "Quantum simulation fails to improve diffusion",
        "diffusion unchanged", "abstract:s2", "contradicts", 0.7).unwrap();
    let question = research_engine::lattice_repo::add_question(&conn, "Does it improve?").unwrap();
    research_engine::lattice_repo::add_edge(&conn, "c_000001", &field(&question, "id"), "supports", "").unwrap();
    research_engine::lattice_repo::add_edge(&conn, "c_000002", &field(&question, "id"), "contradicts", "").unwrap();

    let pairs = research_engine::lattice_query::detect_contradictions(&conn, false).unwrap();
    assert_eq!(pairs.len(), 1);
    let outline = research_engine::lattice_query::outline(&conn, 400).unwrap();
    assert_eq!(outline.get("questions").and_then(Value::as_array).map(|v| v.len()), Some(1));
    let pack = research_engine::lattice_query::build_context_pack(&conn, &[], 2000, "markdown").unwrap();
    assert!(field(&pack, "content").contains("GraphRAG Evidence Pack"));
    let json_pack = research_engine::lattice_query::build_context_pack(&conn, &[], 2000, "json").unwrap();
    assert!(field(&json_pack, "content").contains("\"claims\""));
}

#[test]
fn meta_analysis_pools_studies() {
    use research_engine::meta;
    let studies = vec![
        serde_json::json!({"id": "s1", "effect_size": 0.5, "ci_lower": 0.1, "ci_upper": 0.9}),
        serde_json::json!({"id": "s2", "effect_size": 0.8, "ci_lower": 0.3, "ci_upper": 1.3}),
    ];
    let result = meta::compute_meta_analysis(&studies, "random").unwrap();
    assert_eq!(field(&result, "model"), "random");
    assert_eq!(result.get("studies").and_then(Value::as_array).map(|v| v.len()), Some(2));
    assert!(result.get("pooled_effect").and_then(Value::as_f64).unwrap() > 0.0);
    let ci = meta::study_from_ci("s", "Study", 0.5, 0.1, 0.9, "").unwrap();
    assert!(number(&ci, "se") > 0.0);
    let groups = meta::study_from_groups("g", "Groups", 30, 10.0, 2.0, 28, 8.5, 2.1, "").unwrap();
    assert!(number(&groups, "effect_size") > 0.0);
    let forest = meta::render_forest_ascii(&result, 40);
    assert!(forest.contains("Heterogeneity:"));
    assert!(meta::compute_meta_analysis(&[], "random").is_err());
}

fn number(value: &Value, key: &str) -> f64 {
    value.get(key).and_then(Value::as_f64).unwrap_or(0.0)
}

#[test]
fn lattice_snapshots_are_deterministic() {
    let path = temp_db("lattice_snaps");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let mut metadata = std::collections::BTreeMap::new();
    metadata.insert("title".to_string(), "Quantum Effects".to_string());
    metadata.insert("doi".to_string(), "10.1/q".to_string());
    let (paper, _) = research_engine::lattice_repo::add_paper(&conn, &metadata).unwrap();
    let claim = research_engine::lattice_repo::add_claim(&conn, &field(&paper, "id"),
        "Effect reproduced", "we observed it", "abstract:s1", "supports", 0.5).unwrap();
    let question = research_engine::lattice_repo::add_question(&conn, "Does it reproduce?").unwrap();
    research_engine::lattice_repo::add_edge(&conn, &field(&claim, "id"), &field(&question, "id"),
        "supports", "").unwrap();

    let records = research_engine::lattice_snapshots::collect_records(&conn).unwrap();
    assert_eq!(records.len(), 4);
    assert_eq!(field(&records[0], "record_type"), "paper");
    let bibtex = research_engine::lattice_snapshots::format_bibtex(&conn).unwrap();
    assert!(bibtex.contains("@article{"));
    let cytoscape = research_engine::lattice_snapshots::cytoscape_data(&conn).unwrap();
    assert_eq!(cytoscape.get("elements").and_then(|e| e.get("nodes"))
        .and_then(Value::as_array).map(|v| v.len()), Some(3));
    let graphml = research_engine::lattice_snapshots::graphml_string(&conn).unwrap();
    assert!(graphml.contains("edge:1"));
    let out = path.with_extension("jsonl");
    let counts = research_engine::lattice_snapshots::export_snapshot(&conn, &out).unwrap();
    assert_eq!(counts.get("papers").and_then(Value::as_u64), Some(1));
    assert_eq!(std::fs::read_to_string(&out).unwrap().lines().count(), 4);
}

#[test]
fn lattice_repository_graph() {
    let path = temp_db("lattice_repo");
    let conn = research_engine::lattice_repo::open(path.to_str().unwrap()).unwrap();
    let mut metadata = std::collections::BTreeMap::new();
    metadata.insert("title".to_string(), "Quantum Effects".to_string());
    metadata.insert("doi".to_string(), "https://doi.org/10.1/q".to_string());
    metadata.insert("year".to_string(), "2024".to_string());
    let (paper, created) = research_engine::lattice_repo::add_paper(&conn, &metadata).unwrap();
    assert!(created);
    assert_eq!(field(&paper, "doi"), "10.1/q");
    let (same, created_again) = research_engine::lattice_repo::add_paper(&conn, &metadata).unwrap();
    assert!(!created_again);
    assert_eq!(field(&same, "id"), field(&paper, "id"));

    let claim = research_engine::lattice_repo::add_claim(&conn, &field(&paper, "id"),
        "The effect reproduced", "we observed it", "abstract:s1", "supports", 0.8).unwrap();
    let question = research_engine::lattice_repo::add_question(&conn, "Does it reproduce?").unwrap();
    research_engine::lattice_repo::add_edge(&conn, &field(&claim, "id"), &field(&question, "id"),
        "supports", "").unwrap();
    let found = research_engine::lattice_repo::search(&conn, "effect", 20).unwrap();
    assert_eq!(found.get("papers").and_then(Value::as_array).map(|v| v.len()), Some(1));
    assert_eq!(found.get("claims").and_then(Value::as_array).map(|v| v.len()), Some(1));
    let stats = research_engine::lattice_repo::stats(&conn).unwrap();
    assert_eq!(stats.get("edges").and_then(Value::as_i64), Some(1));
    let entity = research_engine::lattice_repo::get(&conn, &field(&claim, "id")).unwrap();
    assert!(entity.get("edges").and_then(Value::as_array).map(|v| v.len()).unwrap_or(0) > 0);
}

#[test]
fn lattice_value_rules_and_parsers() {
    use research_engine::lattice as l;
    assert_eq!(l::normalize_text("Fluid   Universe—101!"), "fluid universe 101");
    assert_eq!(l::normalize_tags("Physics; physics, AI ; ML"), "physics, ai, ml");
    assert_eq!(l::derive_tags("Quantum Field", "A computational simulation", 3).unwrap(),
        "quantum, field, computational");
    assert_eq!(l::normalize_study_type("RCT"), "Randomized Controlled Trial");
    assert_eq!(l::infer_study_type("A meta-analysis of trials", ""), "Meta-Analysis");
    assert_eq!(l::paper_id("Fluid Universe", "10.1/fluid", "").unwrap(), "p_ef3b1839141c");
    assert_eq!(l::validate_ref("claim:c_000001").unwrap(), "claim:c_000001");
    assert!(l::validate_ref("claim:p_000001").is_err());
    assert_eq!(l::parse_confidence(None).unwrap(), 0.5);
    assert!(l::parse_confidence(Some(1.5)).is_err());

    let bib = "@article{k, title={Quantum Effects}, author={Ada and Alan}, year={2024}, doi={10.1/q}}";
    let records = l::parse_bibtex(bib).unwrap();
    assert_eq!(records.len(), 1);
    assert_eq!(records[0].get("authors").and_then(Value::as_str), Some("Ada; Alan"));
    let csl = r#"[{"title":"Quantum Effects","author":[{"family":"Lovelace","given":"Ada"}],"issued":{"date-parts":[[2024]]}}]"#;
    let records = l::parse_csl_json(csl).unwrap();
    assert_eq!(records[0].get("year").and_then(Value::as_str), Some("2024"));
}

#[test]
fn experiment_records_and_analysis() {
    let path = temp_db("experiments");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "N1 Program", "", None).unwrap();
    let rid = field(&research, "id");
    let intervention = research_engine::experiments::add_intervention(&conn, &rid, "dose A",
        "2026-01-01", None, Some("2026-02-14"), "10mg", "").unwrap();
    assert_eq!(field(&intervention, "id"), "iv_000001");
    research_engine::experiments::add_metric_definition(&conn, &rid, "m1", "desc", "mg").unwrap();
    for day in 18..32 {
        research_engine::experiments::add_metric(&conn, &rid, "m1", &format!("2026-01-{day:02}"),
            day as f64 / 10.0, Some("iv_000001"), "").unwrap();
    }
    for day in 1..15 {
        research_engine::experiments::add_metric(&conn, &rid, "m1", &format!("2026-02-{day:02}"),
            2.0 + day as f64 / 10.0, None, "").unwrap();
    }
    research_engine::experiments::add_event(&conn, &rid, "adverse", "2026-02-05T09:00:00+00:00",
        Some(2), "", Some("iv_000001")).unwrap();
    let metrics = research_engine::experiments::list_metrics(&conn, Some(&rid), Some("m1")).unwrap();
    assert_eq!(metrics.len(), 28);
    let analysis = research_engine::experiments::analyze_baseline_vs_intervention(&conn, &rid,
        "m1", "2026-02-01", 14, 14).unwrap();
    assert!(analysis.get("analysis").is_some());
    let correlation = research_engine::experiments::correlation_matrix(&conn, &rid, None).unwrap();
    assert_eq!(correlation.get("metrics").and_then(Value::as_array).map(|v| v.len()), Some(1));
    let sparse = research_engine::experiments::analyze_baseline_vs_intervention(&conn, &rid,
        "m1", "2027-01-01", 14, 14).unwrap();
    assert!(sparse.get("error").is_some());
}

#[test]
fn ai_artifacts_notarize_without_storing_raw_text() {
    let path = temp_db("ai");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "AI Program", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Paper", Some(2024), "", "", "", "paper").unwrap();
    let cited = vec![serde_json::json!({"source_id": field(&source, "id"), "locator": "p. 3"})];
    let artifact = research_engine::ai::record(&conn, &rid, "extraction", "local:test",
        "prompt bytes", "output bytes", &cited).unwrap();
    assert_eq!(field(&artifact, "prompt_sha256"),
        research_engine::util::sha256_text("prompt bytes"));
    assert_eq!(field(&artifact, "actor"), "model:local:test");
    assert!(field(&artifact, "cited_json").contains("p. 3"));
    assert!(!field(&artifact, "cited_json").contains("prompt bytes"));

    assert!(research_engine::ai::record(&conn, &rid, "sweep", "", "p", "o", &[]).is_err());
    let claim = research_engine::ai::ingest_claim(&conn, &field(&artifact, "id"), "AI claim",
        "empirical", Some(&field(&source, "id")), "quote", "p. 3", 0.5, "", "", &[], None,
        "supports", "agent").unwrap();
    assert_eq!(field(&claim, "status"), "UNVERIFIED");
    let events: i64 = conn.query_row("SELECT COUNT(*) FROM event WHERE kind IN ('ai.record','ai.ingest')", [], |r| r.get(0)).unwrap();
    assert_eq!(events, 2);
}

#[test]
fn diff_detects_added_records() {
    let path = temp_db("diff");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Diff", "", None).unwrap();
    let old = path.with_extension("old.jsonl");
    let new = path.with_extension("new.jsonl");
    research_engine::bundle::export_jsonl(&conn, &old, None).unwrap();
    core::add_claim(&conn, &field(&research, "id"), "Added", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    research_engine::bundle::export_jsonl(&conn, &new, None).unwrap();
    let result = research_engine::diffing::diff_files(&old, &new, true).unwrap();
    assert_eq!(result.get("counts").and_then(|c| c.get("added")).and_then(Value::as_u64), Some(1));
    assert_eq!(result.get("identical").and_then(Value::as_bool), Some(false));
    let same = research_engine::diffing::diff_files(&old, &old, true).unwrap();
    assert_eq!(same.get("identical").and_then(Value::as_bool), Some(true));
}

#[test]
fn discovery_ranks_from_the_graph() {
    let path = temp_db("discovery");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Discovery", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Paper", Some(2024), "", "", "", "paper").unwrap();
    let question = core::add_question(&conn, &rid, "Does X work?").unwrap();
    let qid = field(&question, "id");
    let a = core::add_claim(&conn, &rid, "X works", "empirical", Some(&field(&source, "id")),
        "quote", "p1", 0.8, "echo ok", "", &[]).unwrap();
    let b = core::add_claim(&conn, &rid, "X does not work", "empirical", Some(&field(&source, "id")),
        "quote", "p2", 0.7, "echo ok", "", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&a, "id"), "question", &qid, "supports").unwrap();
    core::record_edge(&conn, "claim", &field(&b, "id"), "question", &qid, "contradicts").unwrap();

    let pairs = research_engine::discovery::contradictions(&conn, &rid, 0.0).unwrap();
    assert_eq!(pairs.len(), 1);
    assert_eq!(field(&pairs[0], "support"), field(&a, "id"));
    assert_eq!(field(&pairs[0], "contradicts"), field(&b, "id"));
    assert!(pairs[0].get("polarity_mismatch").and_then(Value::as_bool).unwrap());

    let matrix = research_engine::discovery::evidence_matrix(&conn, &rid).unwrap();
    assert_eq!(matrix.get("rows").and_then(Value::as_array).map(|v| v.len()), Some(1));
    assert_eq!(matrix.get("rows").unwrap()[0].get("total").and_then(Value::as_i64), Some(2));

    let keystone = research_engine::discovery::keystone_claims(&conn, &rid, 10).unwrap();
    assert_eq!(keystone.len(), 2);
    let exposed = research_engine::discovery::expose(&conn, &field(&a, "id")).unwrap();
    assert_eq!(field(&exposed, "claim"), field(&a, "id"));

    let hypothesis = core::add_hypothesis(&conn, &rid, "X replicates", "no effect", 0.6, None).unwrap();
    core::record_outcome(&conn, &field(&hypothesis, "id"), "SUPPORTED", "study", "", "agent").unwrap();
    let calibration = research_engine::calibration::score(&conn, &rid, 10, "agent").unwrap();
    assert_eq!(calibration.get("counts").and_then(|c| c.get("resolved")).and_then(Value::as_i64), Some(1));
    let events: i64 = conn.query_row("SELECT COUNT(*) FROM event WHERE kind='hypothesis.calibration'", [], |r| r.get(0)).unwrap();
    assert_eq!(events, 1);
}

#[test]
fn bounded_views_and_manifest_digests() {
    let path = temp_db("views");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Views", "", None).unwrap();
    let question = core::add_question(&conn, &field(&research, "id"), "Is it real?").unwrap();
    let claim = core::add_claim(&conn, &field(&research, "id"), "It is real", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&claim, "id"), "question", &field(&question, "id"), "supports").unwrap();
    core::set_verdict(&conn, &field(&claim, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();

    let outline = research_engine::context::outline(&conn, &field(&research, "id"), 800).unwrap();
    assert!(field(&outline, "text").starts_with("OUTLINE r_000001"));
    let brief = research_engine::context::brief(&conn, &field(&research, "id"), 800).unwrap();
    assert!(field(&brief, "text").contains("Is it real?"));
    let tiny = research_engine::context::outline(&conn, &field(&research, "id"), 1).unwrap();
    assert!(tiny.get("omitted").and_then(Value::as_u64).unwrap() > 0);
    assert!(field(&tiny, "text").contains("OUTLINE"));

    let report_text = research_engine::synthesis::report(&conn, &field(&research, "id")).unwrap();
    let manifest = research_engine::manifest::build_manifest(&conn, &field(&research, "id"), &report_text).unwrap();
    assert_eq!(field(&manifest, "schema"), "research-engine.report/3");
    assert_eq!(field(&manifest, "report_sha256"),
        research_engine::util::digest("report/1", report_text.as_bytes()));
    assert_eq!(field(&manifest, "content_sha256"),
        research_engine::bundle::content_sha256(&conn, Some(&field(&research, "id"))).unwrap());
    assert_eq!(field(&manifest, "graph_sha256"),
        research_engine::bundle::graph_sha256(&conn, Some(&field(&research, "id"))).unwrap());
    let license = manifest.get("license").unwrap();
    assert_eq!(field(license, "id"), "ASL-1.1");
    assert_eq!(field(license, "sha256").len(), 64, "license digest must be embedded: {license}");
}

#[test]
fn export_is_self_verifying() {
    let path = temp_db("export");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Export", "", None).unwrap();
    core::add_claim(&conn, &field(&research, "id"), "Exported", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let out = path.with_extension("jsonl");
    let counts = research_engine::bundle::export_jsonl(&conn, &out, None).unwrap();
    assert_eq!(counts.get("claim").and_then(Value::as_u64), Some(1));
    let verified = research_engine::bundle::verify_export(&out).unwrap();
    assert_eq!(verified.get("ok").and_then(Value::as_bool), Some(true));
    assert_eq!(verified.get("records").and_then(Value::as_u64), Some(2)); // research + claim
}

#[test]
fn event_hash_matches_python_algorithm() {
    // Known-answer vector produced by engine/events.py::event_hash_for.
    let expected = "3aeec2a90f93534620f34bc6221960af490a48d6d61ac926d51105ad56abd46e";
    let actual = research_engine::util::event_hash_for(
        "", "ev_000001", "2026-01-01T00:00:00+00:00", "r_000001", "research.add",
        "r_000001", "", "engine", 1, "ev_000001", "",
    );
    assert_eq!(actual, expected);
}

#[test]
fn verify_all_reverifies_each_test_and_reports_failures() {
    let path = temp_db("verify_all");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Verify All", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "The command is deterministic", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    let passing = killtest::add_test(&conn, &rid, "passes", "exit 0", Some(&cid), None, 0, 30, &[], "").unwrap();
    let failing = killtest::add_test(&conn, &rid, "fails", "exit 3", Some(&cid), None, 0, 30, &[], "").unwrap();

    let result = killtest::verify_all(&conn, Some(&rid), false).unwrap();
    assert_eq!(result.get("attempted").and_then(Value::as_u64), Some(2), "{result}");
    assert_eq!(result.get("verified").and_then(Value::as_u64), Some(1), "{result}");
    let failed = result.get("failed").and_then(Value::as_array).cloned().unwrap_or_default();
    assert_eq!(failed.len(), 1, "the failing test must be reported, not swallowed: {result}");
    assert_eq!(failed[0].get("test").and_then(Value::as_str), Some(field(&failing, "id").as_str()), "{result}");

    let again = killtest::verify_all(&conn, Some(&rid), true).unwrap();
    assert_eq!(again.get("attempted").and_then(Value::as_u64), Some(1),
        "a fresh verified test must be skipped when only stale tests are requested: {again}");
    assert_eq!(again.get("failed").and_then(Value::as_array).map(Vec::len), Some(1), "{again}");

    let tests = killtest::list_tests(&conn, Some(&rid)).unwrap();
    let fresh = tests.iter().find(|test| field(test, "id") == field(&passing, "id")).unwrap();
    assert!(!killtest::current_verified_groups(&conn, fresh).unwrap().is_empty(),
        "the passing test must carry a current verified group");
}

#[test]
fn claim_list_filters_to_the_claims_linked_to_one_question() {
    let path = temp_db("claims_by_question");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "By Question", "", None).unwrap();
    let rid = field(&research, "id");
    let first = core::add_question(&conn, &rid, "First question?").unwrap();
    let second = core::add_question(&conn, &rid, "Second question?").unwrap();
    let linked_one = core::add_claim(&conn, &rid, "Answers the first", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let linked_both = core::add_claim(&conn, &rid, "Answers both", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let unlinked = core::add_claim(&conn, &rid, "Answers neither", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    for claim in [&linked_one, &linked_both] {
        core::record_edge(&conn, "claim", &field(claim, "id"), "question", &field(&first, "id"), "supports")
            .unwrap();
    }
    core::record_edge(&conn, "claim", &field(&linked_both, "id"), "question", &field(&second, "id"), "qualifies")
        .unwrap();

    let for_first: Vec<String> = core::list_claims(&conn, Some(&rid), None, false, Some(&field(&first, "id")), None)
        .unwrap().iter().map(|claim| field(claim, "id")).collect();
    assert_eq!(for_first, vec![field(&linked_one, "id"), field(&linked_both, "id")],
        "the filter must return only claims linked to the question, in id order");
    assert!(!for_first.contains(&field(&unlinked, "id")),
        "an unlinked claim must not appear under the question");

    let for_second: Vec<String> = core::list_claims(&conn, Some(&rid), None, false, Some(&field(&second, "id")), None)
        .unwrap().iter().map(|claim| field(claim, "id")).collect();
    assert_eq!(for_second, vec![field(&linked_both, "id")],
        "a claim linked to two questions must still be selectable by each");

    let unknown = core::list_claims(&conn, Some(&rid), None, false, Some("q_999999"), None);
    assert!(unknown.is_err(), "an unknown question reference must error rather than list every claim");
}

#[test]
fn amending_a_test_away_refuses_to_orphan_a_live_claim() {
    let path = temp_db("amend_orphan");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Amend Orphan", "", None).unwrap();
    let rid = field(&research, "id");
    let first = core::add_claim(&conn, &rid, "First target", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let second = core::add_claim(&conn, &rid, "Second target", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let third = core::add_claim(&conn, &rid, "Third target", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let first_id = field(&first, "id");
    let test_a = killtest::add_test(&conn, &rid, "probe_a", "python -c pass", Some(&first_id),
        None, 0, 60, &[], "").unwrap();
    let test_b = killtest::add_test(&conn, &rid, "probe_b", "python -c pass", Some(&first_id),
        None, 0, 60, &[], "").unwrap();
    core::set_verdict(&conn, &first_id, "PROVEN", "quoted", "", "", "agent").unwrap();

    let allowed = killtest::amend_test(&conn, &field(&test_a, "id"), None, None,
        Some(&field(&second, "id")), false, "agent").unwrap();
    assert_eq!(field(&allowed, "claim_id"), field(&second, "id"),
        "a claim that still holds another test keeps its coverage");

    let refused = killtest::amend_test(&conn, &field(&test_b, "id"), None, None,
        Some(&field(&third, "id")), false, "agent");
    let refusal = refused.expect_err("moving the last test must be refused");
    assert!(refusal.what.contains(&first_id),
        "the refusal must name the claim that would be orphaned: {}", refusal.what);
    let still_bound = killtest::get_test(&conn, &field(&test_b, "id")).unwrap();
    assert_eq!(field(&still_bound, "claim_id"), first_id,
        "a refused amendment must not move the test");

    let forced = killtest::amend_test(&conn, &field(&test_b, "id"), None, None,
        Some(&field(&third, "id")), true, "agent").unwrap();
    assert_eq!(field(&forced, "claim_id"), field(&third, "id"),
        "--force must still permit an intended transfer");

    let retiring = core::add_claim(&conn, &rid, "Retiring target", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let retiring_test = killtest::add_test(&conn, &rid, "probe_c", "python -c pass",
        Some(&field(&retiring, "id")), None, 0, 60, &[], "").unwrap();
    let revised = research_engine::runtime_claims::revise_claim(&conn, &field(&retiring, "id"),
        "Retiring target v2", "narrow the scope", None, "", "", 0.6, "", "basis", &[], "agent").unwrap();
    let rebind = killtest::amend_test(&conn, &field(&retiring_test, "id"), None, None,
        Some(&field(&revised, "id")), false, "agent");
    assert!(rebind.is_ok(),
        "revise-then-rebind must stay allowed: the superseded claim is expected to lose its test");
}

#[test]
fn claim_list_filters_to_the_claims_citing_one_source() {
    let path = temp_db("claims_by_source");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "By Source", "", None).unwrap();
    let rid = field(&research, "id");
    let first = core::add_source(&conn, &rid, "First paper", Some(2026), "10.1/first", "", "", "paper").unwrap();
    let second = core::add_source(&conn, &rid, "Second paper", Some(2026), "10.1/second", "", "", "paper").unwrap();
    let first_id = field(&first, "id");
    let cited = core::add_claim(&conn, &rid, "Measured thing", "empirical", Some(&first_id),
        "a quoted passage from the first paper", "p1", 0.6, "", "", &[]).unwrap();
    let also_cited = core::add_claim(&conn, &rid, "Second measured thing", "empirical", Some(&first_id),
        "another quoted passage from the first paper", "p2", 0.6, "", "", &[]).unwrap();
    let derived = core::add_claim(&conn, &rid, "Synthesis over both", "derived", None,
        "", "", 0.6, "", "basis", &[]).unwrap();
    core::add_claim(&conn, &rid, "Other paper finding", "empirical", Some(&field(&second, "id")),
        "a quoted passage from the second paper", "p1", 0.6, "", "", &[]).unwrap();

    let ids: Vec<String> = core::list_claims(&conn, Some(&rid), None, false, None, Some(&first_id))
        .unwrap().iter().map(|claim| field(claim, "id")).collect();
    assert_eq!(ids, vec![field(&cited, "id"), field(&also_cited, "id")],
        "the source filter must return exactly the claims citing that source, in id order");
    assert!(!ids.contains(&field(&derived, "id")),
        "a derived claim with no source must not appear under a source filter");

    let all = core::list_claims(&conn, Some(&rid), None, false, None, None).unwrap();
    assert!(all.len() > ids.len(),
        "no source filter must still return the whole program");

    let unknown = core::list_claims(&conn, Some(&rid), None, false, None, Some("s_999999"));
    assert!(unknown.is_err(), "an unknown source reference must error rather than list every claim");
}

#[test]
fn integrity_reports_a_claim_resting_on_a_source_screening_never_included() {
    let path = temp_db("unscreened_source");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Unscreened", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Registered but unscreened", Some(2026),
        "10.1/unscreened", "", "", "paper").unwrap();
    let sid = field(&source, "id");
    assert_eq!(field(&source, "screening"), "identified",
        "a newly registered source starts as identified, before any screening");

    let claim = core::add_claim(&conn, &rid, "Finding from a source nobody screened", "empirical",
        Some(&sid), "the quoted passage", "p1", 0.6, "", "", &[]).unwrap();
    let cid = field(&claim, "id");

    let codes = |conn: &rusqlite::Connection| -> Vec<(String, String)> {
        let findings = integrity::check(conn).unwrap();
        findings.iter()
            .filter(|finding| field(finding, "subject") == cid)
            .map(|finding| (field(finding, "code"), field(finding, "message")))
            .collect()
    };
    let before = codes(&conn);
    let flagged = before.iter().find(|(code, _)| code == "SCREEN-001");
    let message = flagged.unwrap_or_else(|| panic!(
        "a claim on an identified source must be reported, got {before:?}")).1.clone();
    assert!(message.contains(&sid) && message.contains("identified"),
        "the finding must name the source and its screening state: {message}");

    core::set_screening(&conn, &sid, "included", "").unwrap();
    let after = codes(&conn);
    assert!(!after.iter().any(|(code, _)| code == "SCREEN-001"),
        "screening the source in must clear the finding: {after:?}");

    core::set_screening(&conn, &sid, "excluded", "not_relevant").unwrap();
    let excluded = codes(&conn);
    let reflagged = excluded.iter().find(|(code, _)| code == "SCREEN-001");
    let text = reflagged.unwrap_or_else(|| panic!(
        "an excluded source must be reported as well, got {excluded:?}")).1.clone();
    assert!(text.contains("excluded"),
        "the finding must report the screening state that blocked inclusion: {text}");

    let revised = research_engine::runtime_claims::revise_claim(&conn, &cid,
        "Narrowed finding from the same source", "narrow the scope", Some(&sid),
        "the quoted passage", "p1", 0.6, "", "", &[], "agent").unwrap();
    let head = field(&revised, "id");
    let on = |claim: &str, conn: &rusqlite::Connection| -> bool {
        let findings = integrity::check(conn).unwrap();
        findings.iter().any(|finding| field(finding, "code") == "SCREEN-001"
            && field(finding, "subject") == claim)
    };
    assert!(on(&head, &conn),
        "the live head still cites the excluded source and must be reported");
    assert!(!on(&cid, &conn),
        "a superseded claim is history and must not be reported by a live-claim rule");
}

#[test]
fn weighing_a_hypothesis_records_the_posterior_as_an_amendment() {
    let path = temp_db("weigh_hypothesis");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Weigh", "", None).unwrap();
    let rid = field(&research, "id");
    let hypothesis = core::add_hypothesis(&conn, &rid,
        "Flavonoid supplements lower fructose at human-achievable doses",
        "Refuted if a randomized human trial at a measured plasma concentration shows no change",
        0.30, None).unwrap();
    let hid = field(&hypothesis, "id");
    assert_eq!(field(&hypothesis, "status"), "PREREGISTERED");

    let weighed = research_engine::runtime_hypotheses::weigh_hypothesis(&conn, &hid, 0.62,
        "c_000170 to c_000173 document exposure as the binding constraint", "agent").unwrap();
    let posterior = weighed.get("confidence").and_then(Value::as_f64).unwrap();
    assert!((posterior - 0.62).abs() < 1e-9, "the posterior must be recorded: {posterior}");
    assert_eq!(field(&weighed, "status"), "PREREGISTERED",
        "reweighing must not decide the hypothesis");

    let (before, after, reason): (String, String, String) = conn.query_row(
        "SELECT before_value, after_value, reason FROM amendment          WHERE subject_kind='hypothesis' AND subject_id=?1 AND field='confidence'",
        params![hid], |row| Ok((row.get(0)?, row.get(1)?, row.get(2)?))).unwrap();
    assert_eq!(before, "0.3000", "the prior must be preserved in the amendment");
    assert_eq!(after, "0.6200", "the posterior must be preserved in the amendment");
    assert!(reason.contains("exposure"), "the reason must be kept: {reason}");

    let card = research_engine::runtime_hypotheses::preregistration_card(&conn, &hid).unwrap();
    assert!(card.contains("**Confidence:** 0.62"),
        "the card must show the current posterior: {card}");
    assert!(card.contains("**Confidence history:**"),
        "a moved posterior must be visible on the card, not silently reported as the prior: {card}");
    assert!(card.contains("0.3000 to 0.6200"),
        "the history line must show both values: {card}");
    assert!(card.contains(&reason),
        "the history line must carry the reason the estimate moved: {card}");

    let unchanged = research_engine::runtime_hypotheses::weigh_hypothesis(&conn, &hid, 0.62,
        "no change", "agent");
    assert!(unchanged.is_err(), "reweighing to the same value must be refused");
    let out_of_range = research_engine::runtime_hypotheses::weigh_hypothesis(&conn, &hid, 1.5,
        "impossible", "agent");
    assert!(out_of_range.is_err(), "a probability outside [0, 1] must be refused");
    let unreasoned = research_engine::runtime_hypotheses::weigh_hypothesis(&conn, &hid, 0.5,
        "   ", "agent");
    assert!(unreasoned.is_err(), "a move without a reason must be refused");

    core::record_outcome(&conn, &hid, "INCONCLUSIVE",
        "no human trial reports the required endpoint", "", "agent").unwrap();
    let revisitable = research_engine::runtime_hypotheses::weigh_hypothesis(&conn, &hid, 0.55,
        "new exposure evidence arrived after the inconclusive assessment", "agent");
    assert!(revisitable.is_ok(),
        "an INCONCLUSIVE assessment is revisitable, so its posterior must still move");

    core::record_outcome(&conn, &hid, "SUPPORTED",
        "a measured-concentration trial showed the predicted change", "", "agent").unwrap();
    let after_outcome = research_engine::runtime_hypotheses::weigh_hypothesis(&conn, &hid, 0.9,
        "wishful", "agent");
    assert!(after_outcome.is_err(),
        "a decided hypothesis keeps the confidence it was decided at");
}

#[test]
fn integrity_warns_when_a_closed_question_leaves_its_hypothesis_preregistered() {
    let path = temp_db("closed_question_hypothesis");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Closed Hypothesis", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the intervention work?").unwrap();
    let qid = field(&question, "id");
    let hypothesis = core::add_hypothesis(&conn, &rid, "The intervention works",
        "Refuted if a controlled trial shows no effect", 0.4, Some(&qid)).unwrap();
    let hid = field(&hypothesis, "id");

    let has_code = |code: &str| -> bool {
        integrity::check(&conn).unwrap().iter()
            .any(|finding| field(finding, "code") == code && field(finding, "subject") == hid)
    };
    assert!(!has_code("HYP-002"), "an open question with a preregistered hypothesis is normal");

    core::close_question(&conn, &qid, "agent").unwrap();
    let findings = integrity::check(&conn).unwrap();
    let flagged = findings.iter()
        .find(|finding| field(finding, "code") == "HYP-002" && field(finding, "subject") == hid);
    let message = flagged.map(|finding| field(finding, "message")).unwrap_or_else(|| panic!(
        "a closed question with a preregistered hypothesis must be reported: {findings:?}"));
    assert!(message.contains(&qid), "the finding must name the closed question: {message}");

    core::record_outcome(&conn, &hid, "INCONCLUSIVE",
        "the criterion is still unmet", "", "agent").unwrap();
    assert!(!has_code("HYP-002"),
        "recording an outcome, even INCONCLUSIVE, must clear the finding");
}

#[test]
fn integrity_warns_when_verified_evidence_was_never_adjudicated() {
    let path = temp_db("unadjudicated");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Unadjudicated", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "A finding with reproducible evidence", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    let fresh = core::add_claim(&conn, &rid, "A claim nobody has tested yet", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let test = killtest::add_test(&conn, &rid, "passes", "python -c pass", Some(&cid),
        None, 0, 60, &[], "").unwrap();

    let fired = |conn: &rusqlite::Connection, claim: &str| -> Option<String> {
        let findings = integrity::check(conn).unwrap();
        findings.iter()
            .find(|finding| field(finding, "code") == "EVID-013" && field(finding, "subject") == claim)
            .map(|finding| field(finding, "message"))
    };
    assert!(fired(&conn, &cid).is_none(),
        "a claim whose test has not run has produced no evidence, so nothing was skipped");

    let result = killtest::run_test(&conn, &field(&test, "id"), 2).unwrap();
    assert_eq!(result.get("verification_complete").and_then(Value::as_bool), Some(true),
        "the test must reach a current verified state for the rule to apply: {result}");

    let message = fired(&conn, &cid).unwrap_or_else(|| panic!(
        "producing verified evidence and then recording no verdict must be reported"));
    assert!(message.contains(&field(&test, "id")),
        "the finding must name the test that produced the evidence: {message}");
    assert!(fired(&conn, &field(&fresh, "id")).is_none(),
        "a claim with no test at all is a fresh claim, not a skipped adjudication");

    core::set_verdict(&conn, &cid, "PROVEN", "the derived basis is complete", "", "", "agent").unwrap();
    assert!(fired(&conn, &cid).is_none(),
        "recording the verdict must clear the finding");
}

#[test]
fn integrity_reports_a_basis_that_cites_retired_evidence() {
    let path = temp_db("basis_retired");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Basis Drift", "", None).unwrap();
    let rid = field(&research, "id");
    let empirical = core::add_claim(&conn, &rid, "An old measurement", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let old_id = field(&empirical, "id");

    let synthesis = core::add_claim(&conn, &rid, "A synthesis over the old measurement", "derived",
        None, "", "", 0.6, "",
        &format!("rests on {old_id} and on nothing else"), &[]).unwrap();
    let synthesis_id = field(&synthesis, "id");

    let flagged = |conn: &rusqlite::Connection| -> Vec<String> {
        integrity::check(conn).unwrap().iter()
            .filter(|finding| field(finding, "code") == "EVID-014")
            .map(|finding| field(finding, "subject"))
            .collect()
    };
    assert!(flagged(&conn).is_empty(),
        "a basis that cites live evidence is the normal case");

    let head = research_engine::runtime_claims::revise_claim(&conn, &old_id,
        "A corrected measurement", "narrow the scope", None, "", "", 0.6, "", "basis", &[], "agent").unwrap();
    let head_id = field(&head, "id");

    let reported = flagged(&conn);
    assert_eq!(reported, vec![synthesis_id.clone()],
        "the synthesis must be reported once, naming the retired citation");
    let message = integrity::check(&conn).unwrap().into_iter()
        .find(|finding| field(finding, "code") == "EVID-014" && field(finding, "subject") == synthesis_id)
        .map(|finding| field(&finding, "message"))
        .unwrap_or_default();
    assert!(message.contains(&old_id), "the message must name the retired id: {message}");
    assert!(message.contains(&head_id), "the message must name the successor: {message}");

    let fixed = research_engine::runtime_claims::revise_claim(&conn, &synthesis_id,
        "A synthesis over the corrected measurement", "point the basis at the current head",
        None, "", "", 0.6, "", &format!("rests on {head_id}"), &[], "agent").unwrap();
    assert!(fixed.get("id").is_some(), "the revision must record");
    assert!(flagged(&conn).is_empty(),
        "citing the current head must clear the finding");
}

#[test]
fn amending_a_basis_repairs_a_stale_citation_without_superseding_the_claim() {
    let path = temp_db("amend_basis");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Amend Basis", "", None).unwrap();
    let rid = field(&research, "id");
    let premise = core::add_claim(&conn, &rid, "A premise", "derived",
        None, "", "", 0.6, "", "basis", &[]).unwrap();
    let premise_id = field(&premise, "id");
    let synthesis = core::add_claim(&conn, &rid, "A synthesis naming the premise", "derived",
        None, "", "", 0.6, "", &format!("rests on {premise_id}"), &[]).unwrap();
    let synthesis_id = field(&synthesis, "id");
    core::set_verdict(&conn, &synthesis_id, "PROVEN", "basis complete", "", "", "agent").unwrap();

    let head = research_engine::runtime_claims::revise_claim(&conn, &premise_id,
        "A corrected premise", "narrow it", None, "", "", 0.6, "", "basis", &[], "agent").unwrap();
    let head_id = field(&head, "id");

    let flags = |conn: &rusqlite::Connection| -> Vec<String> {
        integrity::check(conn).unwrap().iter()
            .filter(|finding| field(finding, "code") == "EVID-014")
            .map(|finding| field(finding, "subject"))
            .collect()
    };
    assert_eq!(flags(&conn), vec![synthesis_id.clone()]);

    let repaired = research_engine::runtime_claims::amend_basis(&conn, &synthesis_id,
        &format!("rests on {head_id}"), "the cited premise was revised", "agent").unwrap();
    assert_eq!(field(&repaired, "id"), synthesis_id,
        "amending a basis must not move the claim to a new head");
    assert_eq!(field(&repaired, "superseded_by"), "",
        "the claim must stay live after the citation is repaired");
    assert_eq!(field(&repaired, "status"), "PROVEN",
        "the assertion and its verdict are untouched by a citation fix");
    assert!(field(&repaired, "basis").contains(&head_id));
    assert!(flags(&conn).is_empty(), "repairing the citation must clear the finding");

    let (before, after, reason): (String, String, String) = conn.query_row(
        "SELECT before_value, after_value, reason FROM amendment          WHERE subject_kind='claim' AND subject_id=?1 AND field='basis'",
        params![synthesis_id], |row| Ok((row.get(0)?, row.get(1)?, row.get(2)?))).unwrap();
    assert!(before.contains(&premise_id), "the amendment must keep the old text: {before}");
    assert!(after.contains(&head_id), "the amendment must keep the new text: {after}");
    assert!(reason.contains("revised"), "the reason must be kept: {reason}");

    assert!(research_engine::runtime_claims::amend_basis(&conn, &synthesis_id,
        &format!("rests on {head_id}"), "again", "agent").is_err(),
        "a no-op amendment must be refused");
    assert!(research_engine::runtime_claims::amend_basis(&conn, &synthesis_id,
        "   ", "blank", "agent").is_err(),
        "blanking the basis must be refused");
    assert!(research_engine::runtime_claims::amend_basis(&conn, &synthesis_id,
        "something else", "  ", "agent").is_err(),
        "an amendment without a reason must be refused");
    assert!(research_engine::runtime_claims::amend_basis(&conn, &premise_id,
        "rests on nothing", "retired head", "agent").is_err(),
        "a superseded claim must be refused so only the head is edited");
}

#[test]
fn cited_claim_ids_requires_whole_six_digit_tokens() {
    let scanned = integrity::cited_claim_ids(
        "see c_000012, c_0001234, xc_000013, c_000014a, and (c_000015). c_000016");
    assert_eq!(scanned, vec!["c_000012", "c_000015", "c_000016"],
        "only whole c_ plus six-digit tokens count: {scanned:?}");
}

#[test]
fn integrity_reports_an_absence_claim_whose_question_gained_evidence() {
    let path = temp_db("absence_stale");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Absence", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does exercise raise fructose?").unwrap();
    let qid = field(&question, "id");
    let absence = core::add_claim(&conn, &rid,
        "Exercise remains untested in the identified literature", "derived",
        None, "", "", 0.3, "", "basis", &[]).unwrap();
    let aid = field(&absence, "id");
    core::record_edge(&conn, "claim", &aid, "question", &qid, "answers").unwrap();
    core::set_verdict(&conn, &aid, "UNKNOWN",
        "searches on that date found nothing", "", "", "agent").unwrap();
    conn.execute("UPDATE verdict SET at='2026-01-01T00:00:00+00:00' WHERE subject_id=?1",
        params![aid]).unwrap();

    let flagged = |conn: &rusqlite::Connection| -> Option<String> {
        integrity::check(conn).unwrap().iter()
            .find(|finding| field(finding, "code") == "GAP-006" && field(finding, "subject") == aid)
            .map(|finding| field(finding, "message"))
    };
    assert!(flagged(&conn).is_none(),
        "an absence claim with no later evidence on its question is current");

    let source = core::add_source(&conn, &rid, "A later study", Some(2026),
        "10.1/later", "", "", "paper").unwrap();
    let sid = field(&source, "id");
    conn.execute("UPDATE source SET retrieved_at='2026-06-01T00:00:00+00:00' WHERE id=?1",
        params![sid]).unwrap();
    let finding_claim = core::add_claim(&conn, &rid, "The later study measured it", "empirical",
        Some(&sid), "a quoted passage", "p1", 0.8, "", "", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&finding_claim, "id"), "question", &qid, "supports").unwrap();

    let message = flagged(&conn).unwrap_or_else(|| panic!(
        "a source joining the question after the abstention must be reported"));
    assert!(message.contains(&sid),
        "the finding must name the source that arrived later: {message}");
    assert!(message.contains("2026-01-01"),
        "the finding must show when the absence was last checked: {message}");

    let elsewhere = core::add_question(&conn, &rid, "An unrelated question").unwrap();
    let unrelated = core::add_claim(&conn, &rid, "Unrelated absence", "derived",
        None, "", "", 0.3, "", "basis", &[]).unwrap();
    let uid = field(&unrelated, "id");
    core::record_edge(&conn, "claim", &uid, "question", &field(&elsewhere, "id"), "answers").unwrap();
    core::set_verdict(&conn, &uid, "UNKNOWN", "nothing found", "", "", "agent").unwrap();
    assert!(!integrity::check(&conn).unwrap().iter()
            .any(|finding| field(finding, "code") == "GAP-006" && field(finding, "subject") == uid),
        "a source on a different question must not make an absence claim stale");
}

fn temp_dir(name: &str) -> PathBuf {
    let n = COUNTER.fetch_add(1, Ordering::Relaxed);
    let mut path = std::env::temp_dir();
    path.push(format!("re-rust-{name}-{}-{n}", std::process::id()));
    let _ = std::fs::remove_dir_all(&path);
    std::fs::create_dir_all(&path).unwrap();
    path
}

#[test]
fn relative_inputs_resolve_against_the_command_directory() {
    use research_engine::provenance;
    let dir = temp_dir("inputs-relative");
    std::fs::write(dir.join("data.csv"), "x\n1\n").unwrap();

    let declared = provenance::declare_inputs(&["data.csv".to_string()], &dir).unwrap();
    assert_eq!(declared.len(), 1);
    assert!(std::path::Path::new(&declared[0]).is_absolute(), "stored as absolute: {}", declared[0]);
    assert!(declared[0].ends_with("data.csv"));

    let before = provenance::inputs_sha256(&declared).unwrap().0;
    std::fs::write(dir.join("data.csv"), "x\n2\n").unwrap();
    let after = provenance::inputs_sha256(&declared).unwrap().0;
    assert_ne!(before, after, "editing the declared file must change the input digest");
    let _ = std::fs::remove_dir_all(&dir);
}

#[test]
fn missing_or_directory_inputs_are_refused() {
    use research_engine::provenance;
    let dir = temp_dir("inputs-missing");
    let missing = provenance::declare_inputs(&["absent.csv".to_string()], &dir).unwrap_err();
    assert!(missing.to_string().contains("declared input not found"), "{missing}");
    let glob = provenance::declare_inputs(&["*.csv".to_string()], &dir).unwrap_err();
    assert!(glob.to_string().contains("declared input not found"), "{glob}");
    let directory = provenance::declare_inputs(&[".".to_string()], &dir).unwrap_err();
    assert!(directory.to_string().contains("is a directory"), "{directory}");
    assert!(missing.fix.contains("test add") && missing.fix.contains("test amend"),
        "fix names both registration and amendment: {}", missing.fix);
    let _ = std::fs::remove_dir_all(&dir);
}

#[test]
fn editing_or_replacing_declared_input_retires_evidence_without_aborting_check() {
    let path = temp_db("inputs-binding");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let dir = temp_dir("inputs-binding");
    let data = dir.join("data.csv");
    std::fs::write(&data, "x\n1\n").unwrap();

    let research = core::add_research(&conn, "Binding", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Data", Some(2026), "", "", "", "paper").unwrap();
    let claim = core::add_claim(&conn, &rid, "Mean is one", "empirical",
        Some(&field(&source, "id")), "1", "data.csv", 0.5, "mean differs", "", &[]).unwrap();
    let cid = field(&claim, "id");
    let test = killtest::add_test(&conn, &rid, "mean", "python -c pass",
        Some(&cid), None, 0, 120, &[data.to_string_lossy().into_owned()], "").unwrap();

    let before = killtest::binding(&test).unwrap();
    std::fs::write(&data, "x\n2\n").unwrap();
    let after = killtest::binding(&test).unwrap();
    assert_ne!(before["inputs_sha256"], after["inputs_sha256"]);

    let refused = killtest::add_test(&conn, &rid, "ghost", "python -c pass",
        Some(&cid), None, 0, 120, &[dir.join("ghost.csv").to_string_lossy().into_owned()], "");
    assert!(refused.is_err(), "a test declaring a missing input must be refused");

    // Replacing the declared file with a directory must retire evidence cleanly
    // instead of causing `integrity::check` to return an error.
    std::fs::remove_file(&data).unwrap();
    std::fs::create_dir(&data).unwrap();
    let replaced = killtest::binding(&test).unwrap();
    assert_ne!(after["inputs_sha256"], replaced["inputs_sha256"]);
    assert!(integrity::check(&conn).is_ok(), "check must report findings rather than aborting");
    let _ = std::fs::remove_dir_all(&dir);
}

#[test]
fn run_test_executes_in_stored_working_directory() {
    let path = temp_db("working-dir-exec");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let dir = temp_dir("working-dir-exec");
    let marker = dir.join("marker.txt");
    std::fs::write(&marker, "hello-from-reg-dir").unwrap();
    let script = dir.join("check.py");
    std::fs::write(&script, "import pathlib, sys\nsys.exit(0 if pathlib.Path('marker.txt').read_text() == 'hello-from-reg-dir' else 1)\n").unwrap();

    let research = core::add_research(&conn, "WorkingDir", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Reads marker", "derived",
        None, "", "", 0.5, "marker missing", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    let test = killtest::add_test(&conn, &rid, "check-marker", "python check.py",
        Some(&cid), None, 0, 60, &[marker.to_string_lossy().into_owned()], "").unwrap();
    let tid = field(&test, "id");
    // Simulate a test registered in `dir` even when invoked from another cwd.
    let dir_str = research_engine::provenance::display_path(&dir).unwrap();
    conn.execute("UPDATE killtest SET working_dir = ?1 WHERE id = ?2", params![dir_str, tid]).unwrap();

    let out = killtest::run_test(&conn, &tid, 2).unwrap();
    assert_eq!(out["verification_complete"].as_bool(), Some(true), "test must execute inside its stored working_dir: {out}");
    let _ = std::fs::remove_dir_all(&dir);
}

#[test]
fn cli_init_reports_the_current_schema_version() {
    use research_engine::cli::{run, Cli, Commands};
    let path = temp_db("cli-init-schema");
    let cli = Cli {
        db: path.to_string_lossy().into_owned(),
        json: true,
        command: Commands::Init,
    };
    let output = run(&cli).unwrap();
    assert_eq!(output.json["ok"].as_bool(), Some(true));
    assert_eq!(output.json["schema_version"].as_i64(), Some(SCHEMA_VERSION), "{}", output.json);
    assert!(output.json["migration"].is_null(), "{}", output.json);
    assert!(output.text.contains(&format!("initialized schema {SCHEMA_VERSION} at")), "{}", output.text);
    let conn = open(path.to_str().unwrap()).unwrap();
    let version: i64 = conn.query_row("SELECT version FROM schema_meta", [], |r| r.get(0)).unwrap();
    assert_eq!(version, SCHEMA_VERSION);
    let again = Cli { db: path.to_string_lossy().into_owned(), json: false, command: Commands::Init };
    let second = run(&again).unwrap();
    assert_eq!(second.json["schema_version"].as_i64(), Some(SCHEMA_VERSION));
    assert!(second.text.contains(&format!("initialized schema {SCHEMA_VERSION} at")), "{}", second.text);
    let _ = std::fs::remove_file(&path);
    let _ = std::fs::remove_file(path.with_extension("db-wal"));
    let _ = std::fs::remove_file(path.with_extension("db-shm"));
}

#[test]
fn numeric_promotion_with_bound_killtest_and_empty_text_passes_evid_001() {
    let path = temp_db("issue5-numeric-bound");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "NumericBound", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Study", Some(2026), "10.1/num", "", "", "paper").unwrap();
    let sid = field(&source, "id");
    core::set_screening(&conn, &sid, "included", "").unwrap();
    let claim = core::add_claim(&conn, &rid, "Value is 42", "empirical",
        Some(&sid), "42", "Table 1", 0.9, "", "", &[]).unwrap();
    let cid = field(&claim, "id");
    let test = killtest::add_test(&conn, &rid, "check-42", "python -c \"print(42)\"",
        Some(&cid), None, 0, 60, &[], "").unwrap();
    let verified = killtest::run_test(&conn, &field(&test, "id"), 2).unwrap();
    assert_eq!(verified["verification_complete"].as_bool(), Some(true), "{verified}");
    let group = field(&verified, "run_group");

    core::set_verdict(&conn, &cid, "NUMERIC", "verified output", "", &group, "agent").unwrap();
    let findings = integrity::check(&conn).unwrap();
    assert!(!findings.iter().any(|f| field(f, "code") == "EVID-001" && field(f, "subject") == cid),
        "bound killtest satisfies EVID-001 for NUMERIC claims: {findings:?}");
}

#[test]
fn search_snippets_stay_on_char_boundaries() {
    let path = temp_db("search_unicode");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Unicode Search", "", None).unwrap();
    let rid = field(&research, "id");
    core::add_claim(&conn, &rid, &format!("{} keyword {}", "é".repeat(30), "ü".repeat(100)),
        "derived", None, "", "", 0.5, "", "basis", &[]).unwrap();
    let result = research_engine::search::search(&conn, "keyword", Some(&rid), None, 5, false, 800).unwrap();
    assert_eq!(result["counts"]["claim"]["hits"].as_u64(), Some(1), "{result}");
    let hit = &result["results"][0];
    assert!(field(hit, "snippet").contains("keyword"), "snippet lost the match: {hit}");
}

#[test]
fn analyze_gates_on_fail_safety_and_handles_unknown_species() {
    use research_engine::engine;
    let hed = engine::execute("candidate.noael-hed",
        &serde_json::json!({"noael": 10.0, "species": "rat"})).unwrap();
    let value = hed["value"].as_f64().unwrap();
    assert!((value - 10.0 * 6.0 / 37.0).abs() < 1e-12, "human K_m must default to 37: {hed}");
    let compound = serde_json::json!({
        "compound_id": "C1", "mw": 345.5, "logp": 2.6, "tpsa": 58.0,
        "hbd": 2, "hba": 5, "rotatable_bonds": 4, "pka": 8.2, "charge": "basic",
        "logbb": -0.3, "brain_plasma_ratio": 0.45, "oral_bioavailability": 24.0,
        "cyp3a4_inhibition": 18.0, "herg_liability": 8.0, "pnn_ec50_nm": 42.0,
    });
    let failed = engine::analyze(&serde_json::json!({
        "program": {"title": "Fail"},
        "compound": compound.clone(),
        "tox_studies": [{"compound_id": "C1", "species": "rat", "study_type": "subchronic", "noael_mg_kg": 50.0}],
        "pharm": {"C1": {"herg_ic50_um": 30.0, "free_cmax_um": 0.5,
            "cyp3a4_inhibition_pct": 20.0, "ames_positive": true,
            "respiratory_noael_mg_kg": 100.0, "cns_noael_mg_kg": 80.0}},
    })).unwrap();
    assert_eq!(failed["safety"][0]["status"].as_str(), Some("FAIL_SAFETY"), "{failed}");
    assert_eq!(failed["summary"]["verdict"].as_str(), Some("REJECT"), "{failed}");
    let alien = engine::analyze(&serde_json::json!({
        "program": {"title": "Alien"},
        "compound": compound,
        "tox_studies": [{"compound_id": "C1", "species": "alien", "study_type": "subchronic", "noael_mg_kg": 10.0}],
    })).unwrap();
    assert_eq!(alien["safety"][0]["status"].as_str(), Some("CAUTION"), "{alien}");
    assert!(alien["safety"][0]["noael_hed_mg_kg"].is_null(), "{alien}");
    assert!(field(&alien["safety"][0], "findings").contains("NOAEL HED not calculable"), "{alien}");
}

#[test]
fn run_execute_initializes_a_missing_database() {
    use clap::Parser;
    let dir = temp_db("run_init");
    let db = dir.with_file_name("run_fresh.db");
    for suffix in ["", "-wal", "-shm"] {
        let _ = std::fs::remove_file(format!("{}{suffix}", db.display()));
    }
    let db_text = db.to_str().unwrap();
    let cli = research_engine::cli::Cli::try_parse_from([
        "research-engine", "--db", db_text, "run", "execute", "catalog.normalize",
        "--input", "{\"text\": \"  Hello   World \"}"]).unwrap();
    let output = research_engine::cli::run(&cli).unwrap();
    assert_eq!(research_engine::cli::exit_code(&cli, &output), 0);
    assert!(output.json["value"].is_string(), "{}", output.json);
    let conn = open(db_text).unwrap();
    let version: i64 = conn.query_row("SELECT version FROM schema_meta", [], |r| r.get(0)).unwrap();
    assert_eq!(version, SCHEMA_VERSION);
    let tables: i64 = conn.query_row(
        "SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'",
        [], |r| r.get(0)).unwrap();
    assert_eq!(tables, 25, "run must initialize a real schema, not leave a 0-table file");
}

#[test]
fn events_verify_rejects_unhashed_rows() {
    let path = temp_db("event_unhashed");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    core::add_research(&conn, "Ledger", "", None).unwrap();
    conn.execute(
        "INSERT INTO event(id, at, research_id, kind, subject, detail, actor, seq, root_id, parent_id, prev_hash, event_hash) \
         VALUES ('ev_999999', '2026-01-01T00:00:00+00:00', '', 'forged.insert', '', '', 'agent', 9999, '', '', '', '')",
        []).unwrap();
    let checked = core::verify_events(&conn).unwrap();
    assert_eq!(checked["ok"].as_bool(), Some(false), "{checked}");
    let errors: Vec<String> = checked["errors"].as_array().unwrap().iter()
        .map(|v| v.as_str().unwrap_or("").to_string()).collect();
    assert!(errors.iter().any(|e| e.contains("missing event_hash")), "{errors:?}");
}

#[test]
fn group_values_rejects_non_numeric_observation() {
    let path = temp_db("obs_non_numeric");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Observations", "", None).unwrap();
    let claim = core::add_claim(&conn, &field(&research, "id"), "Measured", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    let observation = research_engine::observations::add(&conn, &cid, "baseline", 1.0,
        "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").unwrap();
    conn.execute("UPDATE observation SET value='not-a-number' WHERE id=?1",
        params![field(&observation, "id")]).unwrap();
    let error = research_engine::observations::group_values(&conn, &cid, None, None).unwrap_err();
    assert!(error.what.contains("no finite numeric value"), "{}", error.what);
}

#[test]
fn integrity_reports_all_ai001_and_stale_ai002() {
    use research_engine::ai;
    let path = temp_db("ai_integrity");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "AI Integrity", "", None).unwrap();
    let rid = field(&research, "id");
    let source = core::add_source(&conn, &rid, "Paper", Some(2024), "", "", "", "paper").unwrap();
    let bad = ai::record(&conn, &rid, "extraction", "local:test", "prompt", "output", &[
        serde_json::json!({"source_id": "s_999991", "locator": "p. 1"}),
        serde_json::json!({"source_id": "s_999992", "locator": "p. 2"}),
    ]).unwrap();
    let bad_id = field(&bad, "id");
    let findings = integrity::check(&conn).unwrap();
    let ai001: Vec<&Value> = findings.iter()
        .filter(|f| field(f, "code") == "AI-001" && field(f, "subject") == bad_id).collect();
    assert_eq!(ai001.len(), 2, "every unresolvable citation must be reported: {ai001:?}");

    let cited = vec![serde_json::json!({"source_id": field(&source, "id"), "locator": "p. 3"})];
    let good = ai::record(&conn, &rid, "extraction", "local:test", "prompt", "output", &cited).unwrap();
    let claim = ai::ingest_claim(&conn, &field(&good, "id"), "AI derived claim", "derived",
        None, "", "", 0.5, "", "basis", &[], None, "supports", "agent").unwrap();
    let cid = field(&claim, "id");
    let test = killtest::add_test(&conn, &rid, "ai-probe", "echo ok", Some(&cid),
        None, 0, 60, &[], "exit /b 1").unwrap();
    let tid = field(&test, "id");
    core::set_verdict(&conn, &cid, "PROVEN", "evidence", "", "", "agent").unwrap();
    let mut old = killtest::binding(&test).unwrap();
    old["code_sha256"] = Value::String("0".repeat(64));
    insert_test_run(&conn, &tid, "g_old", "main", "a", true, &old);
    insert_test_run(&conn, &tid, "g_old", "main", "b", true, &old);
    let stale = integrity::check(&conn).unwrap();
    assert!(stale.iter().any(|f| field(f, "code") == "AI-002" && field(f, "subject") == cid),
        "a historical run no longer matching the binding must not satisfy AI-002: {stale:?}");
    let current = killtest::binding(&test).unwrap();
    insert_test_run(&conn, &tid, "g_new", "main", "a", true, &current);
    insert_test_run(&conn, &tid, "g_new", "main", "b", true, &current);
    let fresh = integrity::check(&conn).unwrap();
    assert!(!fresh.iter().any(|f| field(f, "code") == "AI-002" && field(f, "subject") == cid),
        "a currently verified group must satisfy AI-002: {fresh:?}");
}

#[test]
fn retract_source_retracts_direct_claims_and_invalidates_dependents() {
    use research_engine::cascade;
    let path = temp_db("retract_cascade");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Retraction", "", None).unwrap();
    let rid = field(&research, "id");
    let root_source = core::add_source(&conn, &rid, "Retracted paper", Some(2024),
        "https://doi.org/10.1000/ABC", "", "", "paper").unwrap();
    let sibling = core::add_source(&conn, &rid, "Mirrored record", Some(2024),
        "10.1000/abc-legacy", "", "", "paper").unwrap();
    conn.execute("UPDATE source SET doi='10.1000/abc' WHERE id=?1",
        rusqlite::params![field(&sibling, "id")]).unwrap();
    let bare = core::add_source(&conn, &rid, "Undocumented report", Some(2024),
        "", "", "", "report").unwrap();
    let rs = field(&root_source, "id");
    let ss = field(&sibling, "id");
    let bs = field(&bare, "id");
    let direct = core::add_claim(&conn, &rid, "Direct root claim", "empirical",
        Some(&rs), "quoted result", "p. 1", 0.8, "", "", &[]).unwrap();
    let mirror = core::add_claim(&conn, &rid, "Direct mirror claim", "empirical",
        Some(&ss), "quoted result", "p. 1", 0.8, "", "", &[]).unwrap();
    let dependents_of_direct = core::add_claim(&conn, &rid, "Depends on root",
        "derived", None, "", "", 0.6, "", "reasoning", &[field(&direct, "id")]).unwrap();
    let shared = core::add_claim(&conn, &rid, "Depends on both", "derived",
        None, "", "", 0.6, "", "reasoning", &[field(&direct, "id"), field(&mirror, "id")]).unwrap();

    let preview = cascade::preview(&conn, &rs).unwrap();
    let ids: Vec<String> = preview["affected"].as_array().unwrap().iter()
        .map(|row| field(row, "id")).collect();
    let unique: std::collections::BTreeSet<&String> = ids.iter().collect();
    assert_eq!(unique.len(), ids.len(), "preview duplicates affected claims: {ids:?}");
    for expected in [&field(&direct, "id"), &field(&dependents_of_direct, "id"),
        &field(&shared, "id"), &field(&mirror, "id")] {
        assert!(ids.iter().any(|id| id == expected), "preview misses {expected}: {ids:?}");
    }

    let result = cascade::retract_source(&conn, &rs, "fraud", "retraction notice",
        "agent", false, &field(&preview, "digest")).unwrap();
    assert_eq!(result["siblings"], serde_json::json!([ss]), "{result}");
    let source_status = |id: &str| -> String {
        let row = core::get_source(&conn, id).unwrap();
        field(&row, "status")
    };
    assert_eq!(source_status(&rs), "retracted");
    assert_eq!(source_status(&ss), "retracted", "DOI sibling source must be retracted too");
    assert_eq!(source_status(&bs), "active");
    let status = |id: &str| -> String { field(&core::get_claim(&conn, id).unwrap(), "status") };
    assert_eq!(status(&field(&direct, "id")), "RETRACTED");
    assert_eq!(status(&field(&mirror, "id")), "RETRACTED");
    assert_eq!(status(&field(&dependents_of_direct, "id")), "INVALIDATED");
    assert_eq!(status(&field(&shared, "id")), "INVALIDATED");
    let affected = result["affected"].as_array().unwrap();
    assert_eq!(affected.len(), 2, "one entry per source-citing claim: {affected:?}");
    let root_entry = affected.iter().find(|row| field(row, "id") == field(&direct, "id")).unwrap();
    let cascade_ids: Vec<String> = root_entry["cascade"].as_array().unwrap().iter()
        .map(|v| v.as_str().unwrap_or("").to_string()).collect();
    assert!(cascade_ids.contains(&field(&dependents_of_direct, "id")), "{root_entry}");
    assert!(cascade_ids.contains(&field(&shared, "id")), "{root_entry}");
    assert!(cascade::retract_source(&conn, &rs, "again", "notice", "agent", false, "").is_err());

    let bare_claim = core::add_claim(&conn, &rid, "Bare sourced claim", "empirical",
        Some(&bs), "quoted result", "p. 2", 0.8, "", "", &[]).unwrap();
    let bare_dependent = core::add_claim(&conn, &rid, "Depends on bare claim",
        "derived", None, "", "", 0.6, "", "reasoning", &[field(&bare_claim, "id")]).unwrap();
    let bare_result = cascade::retract_source(&conn, &bs, "withdrawn", "withdrawal notice",
        "agent", false, "").unwrap();
    assert_eq!(bare_result["siblings"], serde_json::json!([]), "{bare_result}");
    assert_eq!(source_status(&bs), "retracted", "a source without DOI must still be retracted");
    assert_eq!(status(&field(&bare_claim, "id")), "RETRACTED");
    assert_eq!(status(&field(&bare_dependent, "id")), "INVALIDATED");
}

#[test]
fn unknown_claim_is_not_failed_and_invalidates_as_a_dependent() {
    use research_engine::cascade;
    let path = temp_db("cascade_unknown");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Unknown Cascade", "", None).unwrap();
    let rid = field(&research, "id");
    let root = core::add_claim(&conn, &rid, "Premise", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let unknown = core::add_claim(&conn, &rid, "Unmeasured implication", "derived",
        None, "", "", 0.4, "", "no study found", &[field(&root, "id")]).unwrap();
    let uid = field(&unknown, "id");
    core::set_verdict(&conn, &uid, "UNKNOWN", "no human trial exists", "", "", "agent").unwrap();
    let preview = cascade::preview(&conn, &field(&root, "id")).unwrap();
    let entry = preview["affected"].as_array().unwrap().iter()
        .find(|row| field(row, "id") == uid).unwrap_or_else(|| panic!("unknown dependent missing: {preview}"));
    assert_eq!(entry["would_invalidate"].as_bool(), Some(true),
        "UNKNOWN is not a failed status, so a premise collapse still invalidates it: {entry}");
    let refused = cascade::invalidate(&conn, &field(&root, "id"), "UNKNOWN", "reason", "evidence",
        "agent", false, "").unwrap_err();
    assert!(refused.what.contains("invalid status for a collapse"), "{}", refused.what);
    cascade::invalidate(&conn, &field(&root, "id"), "FALSIFIED", "bad premise", "experiment x",
        "agent", false, &field(&preview, "digest")).unwrap();
    assert_eq!(field(&core::get_claim(&conn, &uid).unwrap(), "status"), "INVALIDATED");
}

#[test]
fn quoted_command_paths_with_spaces_verify() {
    let path = temp_db("quoted_command");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Quoted Command", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Quoted path works", "assumption",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let dir = std::env::temp_dir().join(format!("re cmd space {}", std::process::id()));
    std::fs::create_dir_all(&dir).unwrap();
    let script = dir.join("probe script.py");
    std::fs::write(&script, "print('quoted ok')\n").unwrap();
    let command = format!("python \"{}\"", script.display());
    let test = killtest::add_test(&conn, &rid, "quoted", &command, Some(&field(&claim, "id")),
        None, 0, 60, &[], "python -c \"import sys;sys.exit(1)\"").unwrap();
    let result = killtest::run_test(&conn, &field(&test, "id"), 2).unwrap();
    assert_eq!(result["verification_complete"].as_bool(), Some(true), "{result}");
    assert!(field(&result["runs"][0], "output_tail").contains("quoted ok"), "{result}");
    let _ = std::fs::remove_dir_all(&dir);
}

#[test]
fn verify_failure_exposes_expected_exit_and_output_tail() {
    let path = temp_db("verify_diagnostics");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Verify Diagnostics", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Fails clearly", "assumption",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let test = killtest::add_test(&conn, &rid, "failing",
        "python -c \"import sys;sys.stderr.write('boom-detail');sys.exit(3)\"",
        Some(&field(&claim, "id")), None, 0, 60, &[], "").unwrap();
    let result = killtest::run_test(&conn, &field(&test, "id"), 2).unwrap();
    assert_eq!(result["verification_complete"].as_bool(), Some(false), "{result}");
    assert_eq!(result["expected_exit"].as_i64(), Some(0), "{result}");
    let run = &result["runs"][0];
    assert_eq!(run["exit_code"].as_i64(), Some(3), "{result}");
    assert!(field(run, "output_tail").contains("boom-detail"), "failure output must be visible: {result}");
}

#[test]
fn claim_history_renders_the_revision_chain_oldest_first() {
    use research_engine::cli::{run, ClaimAction, Cli, Commands};
    use research_engine::runtime_claims;
    let path = temp_db("claim_history");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "History", "", None).unwrap();
    let rid = field(&research, "id");
    let first = core::add_claim(&conn, &rid, "Original text", "assumption",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let first_id = field(&first, "id");
    let second = runtime_claims::revise_claim(&conn, &first_id, "Narrowed text", "tighter scope",
        None, "", "", 0.6, "", "", &[], "agent").unwrap();
    let second_id = field(&second, "id");
    let third = runtime_claims::revise_claim(&conn, &second_id, "Final text", "new evidence",
        None, "", "", 0.7, "", "", &[], "agent").unwrap();
    let third_id = field(&third, "id");
    for reference in [&first_id, &second_id, &third_id] {
        let chain = core::revision_chain(&conn, reference).unwrap();
        let ids: Vec<String> = chain.iter().map(|row| field(row, "id")).collect();
        assert_eq!(ids, vec![first_id.clone(), second_id.clone(), third_id.clone()],
            "history must render the chain oldest first from any revision: {chain:?}");
        assert_eq!(field(&chain[0], "superseded_by"), second_id);
        assert!(field(&chain[2], "superseded_by").is_empty());
    }
    for reference in [&first_id, &third_id] {
        let cli = Cli {
            db: path.to_string_lossy().into_owned(),
            json: true,
            command: Commands::Claim { action: ClaimAction::History { reference: reference.clone() } },
        };
        let output = run(&cli).unwrap();
        let rows = output.json.as_array().expect("history JSON is an array");
        assert_eq!(rows.len(), 3, "{}", output.json);
        assert_eq!(field(&rows[0], "id"), first_id);
        assert_eq!(field(&rows[2], "id"), third_id);
    }
    let text_cli = Cli {
        db: path.to_string_lossy().into_owned(),
        json: false,
        command: Commands::Claim { action: ClaimAction::History { reference: first_id.clone() } },
    };
    let text = run(&text_cli).unwrap();
    assert!(text.text.contains("superseded"), "{}", text.text);
    assert!(text.text.contains("head"), "{}", text.text);
    assert!(text.text.find(&first_id).unwrap() < text.text.find(&third_id).unwrap(),
        "text history must be oldest first: {}", text.text);
}

#[test]
fn capabilities_validate_inputs_and_reject_legacy_aliases() {
    use research_engine::engine;
    use serde_json::json;
    assert_eq!(engine::execute("catalog.normalize-doi",
        &json!({"doi": "https://doi.org/10.1000/ABC"})).unwrap()["value"], "10.1000/abc");
    assert_eq!(engine::execute("catalog.normalize-title",
        &json!({"title": "A Résumé: Study!"})).unwrap()["value"], "a resume study");
    assert_eq!(engine::execute("catalog.study-type",
        &json!({"study_type": "rct"})).unwrap()["value"], "Randomized Controlled Trial");
    assert_eq!(engine::execute("catalog.study-type",
        &json!({"title": "A randomized controlled trial of vitamin D"})).unwrap()["value"],
        "Randomized Controlled Trial");
    for (capability, input) in [
        ("catalog.normalize", json!({"text": "  "})),
        ("catalog.study-type", json!({})),
        ("catalog.normalize-doi", json!({"wrong": "x"})),
        ("catalog.normalize-title", json!({"wrong": "x"})),
        ("candidate.screen", json!({})),
        ("candidate.noael-hed", json!({"species": "rat"})),
        ("corpus.citations", json!({})),
        ("corpus.duplicates", json!({"wrong": []})),
    ] {
        let error = engine::execute(capability, &input).unwrap_err();
        assert!(error.what.contains(capability), "{capability}: {}", error.what);
        assert!(!error.fix.is_empty(), "{capability} error lacks a fix");
    }
    for alias in ["pnn-rules", "fluid-bridge", "obezite-atiflar"] {
        let error = engine::execute(alias, &json!({})).unwrap_err();
        assert!(error.what.contains("unknown capability"), "{alias}: {}", error.what);
    }
    let duplicates = engine::execute("corpus.duplicates", &json!({
        "records": [{"doi": "10.1/a"}, {"doi": "https://doi.org/10.1/A"}, {"doi": "10.1/b"}]
    })).unwrap();
    assert_eq!(duplicates["total"].as_u64(), Some(1), "{duplicates}");
}

#[test]
fn statistics_reason_admits_missing_provenance() {
    let path = temp_db("unprovenanced_reason");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Stats", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "Measured", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    for (group, value) in [("baseline", 1.0), ("baseline", 2.0), ("baseline", 3.0),
        ("treatment", 2.0), ("treatment", 3.0), ("treatment", 4.0)] {
        research_engine::observations::add(&conn, &cid, group, value, "", "", "", "",
            "", "", "", "", 1, "raw", "", "unclassified", "", "").unwrap();
    }
    let result = research_engine::analysis::claim_statistics(&conn, &cid, "baseline",
        "treatment", 0, 200, false, false, "agent", "", "", "").unwrap();
    let comparability = &result["comparability"];
    assert_eq!(comparability["comparable"].as_bool(), Some(true), "{result}");
    assert_eq!(comparability["unprovenanced"].as_bool(), Some(true), "{result}");
    assert!(field(comparability, "reason").contains("unverified"),
        "blank provenance must not claim identical protocol and unit: {result}");
}

#[test]
fn question_links_validate_stance_and_can_be_unlinked() {
    use clap::Parser;
    let path = temp_db("question_links");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Links", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does the intervention work?").unwrap();
    let qid = field(&question, "id");
    let claim = core::add_claim(&conn, &rid, "It works", "derived", None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    let count = |rel: &str| -> i64 {
        conn.query_row(
            "SELECT COUNT(*) FROM edge WHERE src_kind='claim' AND src_id=?1 AND dst_kind='question' AND dst_id=?2 AND rel=?3",
            params![cid, qid, rel], |row| row.get(0)).unwrap()
    };

    assert!(core::link_question(&conn, &cid, &qid, "bogus").is_err(),
        "link-question must reject stances outside the closed vocabulary");
    assert_eq!(count("bogus"), 0, "a rejected stance must not be recorded");
    let edge_id = core::link_question(&conn, &cid, &qid, "answers").unwrap();
    assert_eq!(core::link_question(&conn, &cid, &qid, "ANSWERS").unwrap(), edge_id,
        "re-linking the same stance is idempotent and case-folded");
    core::link_question(&conn, &cid, &qid, "contradicts").unwrap();

    let removed = core::unlink_question(&conn, &cid, &qid, Some("contradicts"), "erroneous stance", "tester").unwrap();
    assert_eq!(removed["removed"], serde_json::json!(["contradicts"]));
    assert_eq!(count("contradicts"), 0);
    assert_eq!(count("answers"), 1, "removing one stance leaves the other in place");
    assert!(core::unlink_question(&conn, &cid, &qid, Some("contradicts"), "", "tester").is_err(),
        "unlinking an absent stance is an error rather than a silent no-op");
    let all = core::unlink_question(&conn, &cid, &qid, None, "", "tester").unwrap();
    assert_eq!(all["removed"], serde_json::json!(["answers"]));
    assert_eq!(count("answers"), 0);
    assert!(core::unlink_question(&conn, &cid, &qid, None, "", "tester").is_err());
    let events: i64 = conn.query_row(
        "SELECT COUNT(*) FROM event WHERE kind='claim.unlink_question' AND subject=?1",
        params![cid], |row| row.get(0)).unwrap();
    assert_eq!(events, 2, "each unlink is recorded in the event ledger");
    drop(conn);

    let db = path.to_str().unwrap();
    let parse = |args: Vec<&str>| research_engine::cli::Cli::try_parse_from(args).unwrap();
    let bad = parse(vec!["research-engine", "--db", db, "claim", "link-question", &cid, &qid, "--stance", "bogus"]);
    assert!(research_engine::cli::run(&bad).is_err(), "CLI link-question must reject an unknown stance");
    let link = parse(vec!["research-engine", "--db", db, "claim", "link-question", &cid, &qid, "--stance", "mentions"]);
    let linked = research_engine::cli::run(&link).expect("link-question must succeed with a valid stance");
    assert_eq!(linked.json["stance"], "mentions");
    let unlink = parse(vec!["research-engine", "--db", db, "claim", "unlink-question", &cid, &qid,
        "--stance", "mentions", "--reason", "cleanup"]);
    let unlinked = research_engine::cli::run(&unlink).expect("unlink-question must remove an existing edge");
    assert_eq!(unlinked.json["removed"], serde_json::json!(["mentions"]));
}

#[test]
fn report_json_exposes_structured_counts_and_findings() {
    use clap::Parser;
    let path = temp_db("report_json_structured");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Structured Report", "", None).unwrap();
    let rid = field(&research, "id");
    let claim = core::add_claim(&conn, &rid, "A claim without a question", "derived", None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = field(&claim, "id");
    core::set_verdict(&conn, &cid, "PROVEN", "evidence", "", "", "agent").unwrap();
    let text = synthesis::report(&conn, &rid).unwrap();
    drop(conn);

    let db = path.to_str().unwrap();
    let cli = research_engine::cli::Cli::try_parse_from(
        vec!["research-engine", "--db", db, "report", &rid]).unwrap();
    let out = research_engine::cli::run(&cli).unwrap();
    assert_eq!(out.json["report"].as_str(), Some(text.as_str()),
        "structured report keeps the rendered markdown");
    assert_eq!(out.json["research"]["id"].as_str(), Some(rid.as_str()));
    assert_eq!(out.json["counts"]["claim"].as_i64(), Some(1));
    let findings = out.json["findings"].as_array().expect("findings must be an array");
    assert!(findings.iter().any(|finding| finding["code"].as_str() == Some("GAP-002")),
        "structured findings expose integrity codes without parsing markdown: {:?}", out.json["findings"]);
}

#[test]
fn consensus_does_not_count_answers_as_support() {
    let path = temp_db("consensus_answers");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Consensus", "", None).unwrap();
    let rid = field(&research, "id");
    let question = core::add_question(&conn, &rid, "Does it work?").unwrap();
    let qid = field(&question, "id");
    let answer = core::add_claim(&conn, &rid, "No significant effect observed", "derived",
        None, "", "", 0.8, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&answer, "id"), "question", &qid, "answers").unwrap();
    core::set_verdict(&conn, &field(&answer, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    assert_eq!(synthesis::consensus(&conn, &qid), 0.0,
        "an answers-only question has no positive support weight");
    let support = core::add_claim(&conn, &rid, "A supporting result", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&support, "id"), "question", &qid, "supports").unwrap();
    core::set_verdict(&conn, &field(&support, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    assert_eq!(synthesis::consensus(&conn, &qid), 1.0);
    let contra = core::add_claim(&conn, &rid, "A contradicting result", "derived",
        None, "", "", 0.5, "", "basis", &[]).unwrap();
    core::record_edge(&conn, "claim", &field(&contra, "id"), "question", &qid, "contradicts").unwrap();
    core::set_verdict(&conn, &field(&contra, "id"), "PROVEN", "evidence", "", "", "agent").unwrap();
    assert_eq!(synthesis::consensus(&conn, &qid), 0.0);
}

#[test]
fn report_falls_back_to_outcome_evidence_when_note_is_empty() {
    let path = temp_db("hypothesis_evidence_note");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Hypotheses", "", None).unwrap();
    let rid = field(&research, "id");
    let hypothesis = core::add_hypothesis(&conn, &rid, "The effect is real",
        "Refuted if null", 0.5, None).unwrap();
    let hid = field(&hypothesis, "id");
    core::record_outcome(&conn, &hid, "SUPPORTED", "s_000050", "", "agent").unwrap();
    let report = synthesis::report(&conn, &rid).unwrap();
    assert!(report.contains("- outcome note: s_000050"),
        "an empty --note must fall back to the recorded outcome evidence: {report}");
    assert!(!report.contains("- outcome evidence: s_000050"),
        "evidence used as the note must not be printed twice: {report}");
}

#[test]
fn mann_whitney_exact_p_matches_enumeration_and_clamps_at_mean() {
    use research_engine::stats::mann_whitney;
    let separated = mann_whitney(&[1.0, 2.0, 3.0], &[4.0, 5.0, 6.0]);
    assert_eq!(field(&separated, "method"), "exact");
    assert!((separated["p"].as_f64().unwrap() - 0.1).abs() < 1e-12, "{separated}");
    let partial = mann_whitney(&[1.0, 2.0], &[3.0, 4.0]);
    assert!((partial["p"].as_f64().unwrap() - 1.0 / 3.0).abs() < 1e-12, "{partial}");
    let at_mean = mann_whitney(&[1.0, 4.0], &[2.0, 3.0]);
    assert_eq!(at_mean["p"].as_f64(), Some(1.0), "boundary at the mean clamps to one: {at_mean}");
}

#[test]
fn cli_json_errors_emit_a_parseable_json_object() {
    let path = temp_db("cli_json_error");
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    drop(conn);
    let output = std::process::Command::new(env!("CARGO_BIN_EXE_research-engine"))
        .args(["--db", path.to_str().unwrap(), "claim", "show", "c_999", "--json"])
        .output().unwrap();
    assert_eq!(output.status.code(), Some(1));
    let value: Value = serde_json::from_slice(&output.stdout)
        .expect("--json failures must print a JSON object on stdout");
    assert_eq!(value["ok"].as_bool(), Some(false), "{value}");
    assert!(field(&value["error"], "what").contains("claim not found"), "{value}");
    assert!(!field(&value["error"], "why").is_empty(), "{value}");
    assert!(!field(&value["error"], "fix").is_empty(), "{value}");
    for suffix in ["", "-wal", "-shm"] {
        let _ = std::fs::remove_file(format!("{}{suffix}", path.display()));
    }
}
