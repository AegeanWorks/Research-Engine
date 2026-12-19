use std::collections::BTreeMap;

use rusqlite::Connection;
use serde_json::{json, Value};

use research_engine::lattice_repo as repo;
use research_engine::studio_web;

fn temp_path(label: &str) -> std::path::PathBuf {
    let path = std::env::temp_dir().join(format!("re-audit-fixes-{}-{label}.db", std::process::id()));
    for suffix in ["", "-wal", "-shm"] {
        let _ = std::fs::remove_file(format!("{}{}", path.to_string_lossy(), suffix));
    }
    path
}

fn research_db(label: &str) -> (std::path::PathBuf, Connection) {
    use research_engine::db::{initialize, open};
    let path = temp_path(label);
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    (path, conn)
}

fn web_json(conn: &Connection, method: &str, path: &str, body: Option<&str>) -> (i64, Value) {
    let response = studio_web::dispatch_web_request(conn, method, path, body).unwrap();
    let status = response.get("status").and_then(Value::as_i64).unwrap_or(0);
    let parsed = response.get("body").and_then(Value::as_str)
        .and_then(|text| serde_json::from_str(text).ok()).unwrap_or(Value::Null);
    (status, parsed)
}

fn meta(title: &str, year: &str, extra: &[(&str, &str)]) -> BTreeMap<String, String> {
    let mut map = BTreeMap::new();
    for (key, value) in [("title", title), ("year", year), ("authors", "Ada Lovelace"),
        ("abstract", "Sleep memory consolidation improved recall."), ("tags", "sleep, memory"),
        ("study_type", "Experimental Study")] {
        map.insert(key.to_string(), value.to_string());
    }
    for (key, value) in extra {
        map.insert(key.to_string(), value.to_string());
    }
    map
}

#[test]
fn until_only_windows_bind_sequential_placeholders() {
    use research_engine::{analysis, core, observations};
    let (_path, conn) = research_db("until-only");
    let research = core::add_research(&conn, "Window", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let claim = core::add_claim(&conn, &rid, "Window effect", "derived", None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = claim["id"].as_str().unwrap().to_string();
    for (group, value, day) in [("baseline", 1.0, "2026-01-01"), ("baseline", 2.0, "2026-01-02"),
        ("treatment", 2.0, "2026-01-01"), ("treatment", 3.0, "2026-01-02")] {
        let row = observations::add(&conn, &cid, group, value, "", "", "", "", "", "", "", "",
            1, "raw", "", "unclassified", "", "").unwrap();
        conn.execute("UPDATE observation SET at=?1 WHERE id=?2",
            rusqlite::params![format!("{day}T00:00:00+00:00"), row["id"].as_str().unwrap()]).unwrap();
    }
    let stats = analysis::claim_statistics(&conn, &cid, "baseline", "treatment", 7, 200,
        true, true, "tester", "", "", "2030-01-01").unwrap();
    assert_eq!(stats["baseline"]["n"], json!(2));
    assert_eq!(stats["treatment"]["n"], json!(2));
    assert_eq!(stats["window"]["until"], json!("2030-01-01T23:59:59+00:00"));
    assert!(stats["comparability"].get("comparable").is_some(), "{stats}");
    let paired = analysis::paired_statistics(&conn, &cid, "baseline", "treatment", "", "2030-01-01", "tester").unwrap();
    assert_eq!(paired["paired_n"], json!(2));
    assert!(paired["window"]["until"].as_str().unwrap().starts_with("2030-01-01"));
    let trend = analysis::claim_trend(&conn, &cid, "treatment", "tester", "", "2030-01-01").unwrap();
    assert_eq!(trend["n"], json!(2));
}

#[test]
fn normalize_p_value_rejects_unbounded_exponents() {
    use research_engine::forensics::normalize_p_value;
    assert_eq!(normalize_p_value("1e-2147483648"), "1e-2147483648");
    assert_eq!(normalize_p_value("1e-1000000000"), "1e-1000000000");
    assert_eq!(normalize_p_value("5.8e-4"), "0.00058");
    assert_eq!(normalize_p_value("5.8e+2"), "580.0");
    let bounded = normalize_p_value("1e-1000");
    assert!(bounded.starts_with("0.") && bounded.ends_with('1'), "{}", bounded.chars().count());
}

#[test]
fn record_outcome_cannot_overwrite_a_decided_hypothesis() {
    use research_engine::core;
    let (_path, conn) = research_db("outcome");
    let research = core::add_research(&conn, "Outcome", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let hypothesis = core::add_hypothesis(&conn, &rid, "Sleep improves recall", "recall improves", 0.6, None).unwrap();
    let hid = hypothesis["id"].as_str().unwrap().to_string();
    core::record_outcome(&conn, &hid, "INCONCLUSIVE", "pilot only", "revisit later", "tester").unwrap();
    let supported = core::record_outcome(&conn, &hid, "SUPPORTED", "trial data", "replicated", "tester").unwrap();
    assert_eq!(supported["status"], json!("SUPPORTED"));
    let error = core::record_outcome(&conn, &hid, "REFUTED", "other data", "flip", "tester").unwrap_err();
    assert!(error.what.contains("already has decided outcome"), "{}", error.what);
    let error = core::record_outcome(&conn, &hid, "SUPPORTED", "more", "again", "tester").unwrap_err();
    assert!(error.what.contains("already has decided outcome"), "{}", error.what);
}

#[test]
fn source_retraction_guard_and_audit_trail() {
    use research_engine::{cascade, core};
    let (_path, conn) = research_db("retract");
    let research = core::add_research(&conn, "Retract", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let source = core::add_source(&conn, &rid, "Paper A", Some(2024), "", "", "", "paper").unwrap();
    let sid = source["id"].as_str().unwrap().to_string();
    let claim = core::add_claim(&conn, &rid, "Finding A", "empirical", Some(&sid), "quote text", "p. 1",
        0.8, "", "", &[]).unwrap();
    let cid = claim["id"].as_str().unwrap().to_string();

    let refused = core::set_source_status(&conn, &sid, "retracted", "fraud").unwrap_err();
    assert!(refused.fix.contains("source retract"), "{}", refused.fix);
    assert_eq!(core::get_source(&conn, &sid).unwrap()["status"], json!("active"));

    // Non-retracting status changes are recorded as events.
    core::set_source_status(&conn, &sid, "expression_of_concern", "investigating").unwrap();
    let events: i64 = conn.query_row("SELECT COUNT(*) FROM event WHERE kind='source.status' AND subject=?1",
        rusqlite::params![sid], |row| row.get(0)).unwrap();
    assert_eq!(events, 1);

    cascade::retract_source(&conn, &sid, "fabricated data", "audit.txt", "tester", false, "").unwrap();
    assert_eq!(core::get_source(&conn, &sid).unwrap()["status"], json!("retracted"));
    assert_eq!(core::get_claim(&conn, &cid).unwrap()["status"], json!("RETRACTED"));
    let events: i64 = conn.query_row("SELECT COUNT(*) FROM event WHERE kind='source.status' AND subject=?1",
        rusqlite::params![sid], |row| row.get(0)).unwrap();
    assert_eq!(events, 2);
    let invalidation: (String, String) = conn.query_row(
        "SELECT root_kind, root_id FROM invalidation WHERE root_id=?1", rusqlite::params![sid],
        |row| Ok((row.get(0)?, row.get(1)?))).unwrap();
    assert_eq!(invalidation, ("source".to_string(), sid.clone()));
    let ledger = core::verify_events(&conn).unwrap();
    assert_eq!(ledger["ok"], json!(true), "{ledger}");
}

#[test]
fn screening_events_are_recorded() {
    use research_engine::core;
    let (_path, conn) = research_db("screening-events");
    let research = core::add_research(&conn, "Screening", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let source = core::add_source(&conn, &rid, "Paper B", Some(2024), "", "", "", "paper").unwrap();
    let sid = source["id"].as_str().unwrap().to_string();
    core::set_screening(&conn, &sid, "screened_out", "not_relevant").unwrap();
    let detail: String = conn.query_row("SELECT detail FROM event WHERE kind='source.screening' AND subject=?1",
        rusqlite::params![sid], |row| row.get(0)).unwrap();
    assert!(detail.contains("screened_out (not_relevant)"), "{detail}");
}

#[test]
fn dangling_revision_links_are_reported() {
    use research_engine::{core, integrity};
    let (_path, conn) = research_db("rev-link");
    let research = core::add_research(&conn, "Revision", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let claim = core::add_claim(&conn, &rid, "Base claim", "assumption", None, "", "", 0.5, "", "assumption", &[]).unwrap();
    let cid = claim["id"].as_str().unwrap().to_string();
    let clean = integrity::check(&conn).unwrap();
    assert!(!clean.iter().any(|f| f["code"] == json!("REV-003")), "{clean:?}");
    conn.execute("UPDATE claim SET superseded_by='c_999999' WHERE id=?1", rusqlite::params![cid]).unwrap();
    let findings = integrity::check(&conn).unwrap();
    assert!(findings.iter().any(|f| f["code"] == json!("REV-003") && f["severity"] == json!("error")
        && f["subject"] == json!(cid)), "{findings:?}");
}

#[test]
fn ai_ingest_claim_is_atomic_and_validates_stance() {
    use research_engine::{ai, core};
    let (_path, conn) = research_db("ai-ingest");
    let research = core::add_research(&conn, "AI", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let source = core::add_source(&conn, &rid, "Paper", Some(2024), "", "", "", "paper").unwrap();
    let sid = source["id"].as_str().unwrap().to_string();
    let question = core::add_question(&conn, &rid, "Does sleep improve recall?").unwrap();
    let qid = question["id"].as_str().unwrap().to_string();
    let cited = vec![json!({"source_id": sid, "locator": "p. 1"})];
    let artifact = ai::record(&conn, &rid, "extraction", "local:test", "prompt", "output", &cited).unwrap();
    let aid = artifact["id"].as_str().unwrap().to_string();

    let error = ai::ingest_claim(&conn, &aid, "Sleep improves recall", "empirical", Some(&sid),
        "quote", "p. 1", 0.8, "", "", &[], Some(&qid), "bogus-stance", "agent").unwrap_err();
    assert!(error.what.contains("unknown question stance"), "{}", error.what);
    let count: i64 = conn.query_row("SELECT COUNT(*) FROM claim", [], |row| row.get(0)).unwrap();
    assert_eq!(count, 0, "a rejected stance must not leave an orphan claim");

    let claim = ai::ingest_claim(&conn, &aid, "Sleep improves recall", "empirical", Some(&sid),
        "quote", "p. 1", 0.8, "", "", &[], Some(&qid), "supports", "agent").unwrap();
    let cid = claim["id"].as_str().unwrap().to_string();
    let linked: i64 = conn.query_row(
        "SELECT COUNT(*) FROM edge WHERE src_kind='claim' AND src_id=?1 AND dst_kind='question' AND dst_id=?2 AND rel='supports'",
        rusqlite::params![cid, qid], |row| row.get(0)).unwrap();
    assert_eq!(linked, 1);
    let stored: String = conn.query_row("SELECT claim_id FROM ai_artifact WHERE id=?1",
        rusqlite::params![aid], |row| row.get(0)).unwrap();
    assert_eq!(stored, cid);

    // A failed cross-program link rolls the claim insert back with the link.
    let other = core::add_research(&conn, "Other", "", None).unwrap();
    let other_rid = other["id"].as_str().unwrap().to_string();
    let other_question = core::add_question(&conn, &other_rid, "Other question?").unwrap();
    let other_qid = other_question["id"].as_str().unwrap().to_string();
    let before: i64 = conn.query_row("SELECT COUNT(*) FROM claim", [], |row| row.get(0)).unwrap();
    let error = ai::ingest_claim(&conn, &aid, "Second claim", "empirical", Some(&sid), "quote", "p. 1",
        0.5, "", "", &[], Some(&other_qid), "answers", "agent").unwrap_err();
    assert!(error.what.contains("another research program"), "{}", error.what);
    let after: i64 = conn.query_row("SELECT COUNT(*) FROM claim", [], |row| row.get(0)).unwrap();
    assert_eq!(before, after, "a failed link must roll back the claim");
}

#[test]
fn studio_web_filters_routes_and_prisma() {
    let path = temp_path("studio-web");
    let conn = repo::open(path.to_str().unwrap()).unwrap();
    let (p1, _) = repo::add_paper(&conn, &meta("Sleep Memory Consolidation", "2023", &[])).unwrap();
    let (p2, _) = repo::add_paper(&conn, &meta("Sleep Memory Deprivation", "2024", &[])).unwrap();
    let p1_id = p1["id"].as_str().unwrap().to_string();
    let p2_id = p2["id"].as_str().unwrap().to_string();
    let q = repo::add_question(&conn, "Does sleep improve memory?").unwrap();
    let qid = q["id"].as_str().unwrap().to_string();
    let c1 = repo::add_claim(&conn, &p1_id, "Sleep memory improves recall", "Sleep memory improves recall.",
        "abstract:s1", "supports", 0.9).unwrap();
    let _c2 = repo::add_claim(&conn, &p2_id, "Sleep memory fails to retain", "Sleep memory fails to retain.",
        "abstract:s1", "contradicts", 0.4).unwrap();
    let c1_id = c1["id"].as_str().unwrap().to_string();
    repo::add_edge(&conn, &format!("claim:{c1_id}"), &format!("question:{qid}"), "supports", "").unwrap();
    repo::add_edge(&conn, &format!("paper:{p1_id}"), &format!("claim:{c1_id}"), "mentions", "").unwrap();

    // `+` decodes to a space and filters (stance, confidence, year) are honored.
    let (status, found) = web_json(&conn, "GET",
        "/api/search?q=sleep+memory&stance=supports&min_confidence=0.8&year=2023", None);
    assert_eq!(status, 200);
    assert_eq!(found["claims"].as_array().unwrap().len(), 1, "{found}");
    assert_eq!(found["claims"][0]["id"], json!(c1_id));
    assert_eq!(found["papers"].as_array().unwrap().len(), 1, "{found}");
    let (status, _) = web_json(&conn, "GET", "/api/search?q=sleep&min_confidence=abc", None);
    assert_ne!(status, 200);

    // Filtered BibTeX export only includes matching papers.
    let bib = studio_web::dispatch_web_request(&conn, "GET", "/api/export-bibtex?year=2023", None).unwrap();
    let bib_body = bib["body"].as_str().unwrap();
    assert!(bib_body.contains("Sleep Memory Consolidation"), "{bib_body}");
    assert!(!bib_body.contains("Sleep Memory Deprivation"), "{bib_body}");
    let escape = studio_web::dispatch_web_request(&conn, "GET", "/api/export-bibtex", None).unwrap();
    assert!(escape["body"].as_str().unwrap().contains("Sleep Memory Deprivation"));

    // Subgraph and path traversal routes answer the UI.
    let (status, sub) = web_json(&conn, "GET",
        &format!("/api/subgraph?ref=paper:{p1_id}&depth=2"), None);
    assert_eq!(status, 200);
    let refs: Vec<String> = sub["nodes"].as_array().unwrap().iter()
        .map(|n| n["ref"].as_str().unwrap().to_string()).collect();
    assert!(refs.contains(&format!("paper:{p1_id}")), "{refs:?}");
    assert!(refs.contains(&format!("claim:{c1_id}")), "{refs:?}");
    assert!(refs.contains(&format!("question:{qid}")), "{refs:?}");
    assert_eq!(sub["edges"].as_array().unwrap().len(), 2, "{sub}");
    let (status, thread) = web_json(&conn, "GET",
        &format!("/api/path?src=paper:{p1_id}&dst=question:{qid}"), None);
    assert_eq!(status, 200);
    assert_eq!(thread["found"], json!(true), "{thread}");
    assert_eq!(thread["length"], json!(2));
    let (status, missing) = web_json(&conn, "GET", "/api/path?src=paper:p_999999&dst=question:q_000001", None);
    assert_eq!(status, 400);
    assert!(missing["error"].as_str().unwrap().contains("does not exist"));

    // Screening + PRISMA flow.
    let (status, decision) = web_json(&conn, "POST", "/api/screen",
        Some(&json!({"paper_id": p2_id, "status": "screened_out"}).to_string()));
    assert_eq!(status, 200, "{decision}");
    assert_eq!(decision["decision"]["reason"], json!("other"));
    let (status, prisma) = web_json(&conn, "GET", "/api/prisma", None);
    assert_eq!(status, 200);
    assert_eq!(prisma["flow"]["identified"], json!(2), "{prisma}");
    assert_eq!(prisma["flow"]["screened_out"], json!(1));
    assert_eq!(prisma["flow"]["included"], json!(1));
    assert!(prisma["svg"].as_str().unwrap().starts_with("<svg"));
    assert!(prisma["markdown"].as_str().unwrap().contains("PRISMA 2020"));
}

#[test]
fn snapshot_exports_use_claim_text_and_escape_values() {
    use research_engine::lattice_snapshots as snaps;
    let path = temp_path("snapshots");
    let conn = repo::open(path.to_str().unwrap()).unwrap();
    let (paper, _) = repo::add_paper(&conn, &meta("Bad {Title}\nwith \"quotes\" & <tags>", "2023", &[])).unwrap();
    let pid = paper["id"].as_str().unwrap().to_string();
    let claim = repo::add_claim(&conn, &pid, "Claim <script>alert(1)</script>", "quote", "p.1", "supports", 0.5).unwrap();
    let cid = claim["id"].as_str().unwrap().to_string();

    let cytoscape = snaps::cytoscape_data(&conn).unwrap();
    let nodes = cytoscape["elements"]["nodes"].as_array().unwrap();
    let claim_node = nodes.iter().find(|n| n["data"]["type"] == json!("claim")).unwrap();
    assert_eq!(claim_node["data"]["label"], json!("Claim <script>alert(1)</script>"), "{claim_node}");
    assert_eq!(claim_node["data"]["id"], json!(format!("claim:{cid}")));

    let graphml = snaps::graphml_string(&conn).unwrap();
    assert!(graphml.contains("Claim &lt;script&gt;alert(1)&lt;/script&gt;"), "{graphml}");
    assert!(graphml.contains("&quot;quotes&quot; &amp; &lt;tags&gt;"), "{graphml}");
    assert!(!graphml.contains(">Claim <script>"), "{graphml}");

    let bib = snaps::format_bibtex(&conn).unwrap();
    assert!(bib.contains("Bad \\{Title\\} with \"quotes\" & <tags>"), "{bib}");
    assert!(!bib.contains("\n  title = {Bad {Title}"), "{bib}");
    let opens = bib.matches('@').count();
    assert_eq!(opens, 1, "{bib}");
}

#[test]
fn studio_mcp_implements_advertised_walk_and_screening_tools() {
    use research_engine::studio_mcp;
    let path = temp_path("studio-mcp");
    let conn = repo::open(path.to_str().unwrap()).unwrap();
    let (p1, _) = repo::add_paper(&conn, &meta("Sleep Memory Consolidation", "2023", &[])).unwrap();
    let (p2, _) = repo::add_paper(&conn, &meta("Sleep Memory Deprivation", "2024", &[])).unwrap();
    let p1_id = p1["id"].as_str().unwrap().to_string();
    let p2_id = p2["id"].as_str().unwrap().to_string();
    let q = repo::add_question(&conn, "Does sleep improve memory?").unwrap();
    let qid = q["id"].as_str().unwrap().to_string();
    let c1 = repo::add_claim(&conn, &p1_id, "Sleep memory improves recall", "Sleep memory improves recall.",
        "abstract:s1", "supports", 0.9).unwrap();
    let c2 = repo::add_claim(&conn, &p2_id, "Sleep memory fails to retain", "Sleep memory fails to retain.",
        "abstract:s1", "contradicts", 0.4).unwrap();
    let c1_id = c1["id"].as_str().unwrap().to_string();
    let c2_id = c2["id"].as_str().unwrap().to_string();
    repo::add_edge(&conn, &format!("claim:{c1_id}"), &format!("question:{qid}"), "supports", "").unwrap();
    repo::add_edge(&conn, &format!("paper:{p1_id}"), &format!("claim:{c1_id}"), "mentions", "").unwrap();

    let found = studio_mcp::dispatch(&conn, "search",
        &json!({"query": "sleep memory", "stance": "supports", "min_confidence": 0.8, "year": 2023})).unwrap();
    assert_eq!(found["claims"].as_array().unwrap().len(), 1, "{found}");
    assert_eq!(found["claims"][0]["ref"], json!(format!("claim:{c1_id}")));

    let neighbors = studio_mcp::dispatch(&conn, "neighbors",
        &json!({"ref": format!("paper:{p1_id}"), "kind": "mentions"})).unwrap();
    assert_eq!(neighbors.as_array().unwrap().len(), 1, "{neighbors}");
    assert_eq!(neighbors[0]["kind"], json!("mentions"));

    let sub = studio_mcp::dispatch(&conn, "subgraph", &json!({"ref": format!("paper:{p1_id}"), "depth": 2})).unwrap();
    assert_eq!(sub["root"], json!(format!("paper:{p1_id}")));
    assert_eq!(sub["nodes"].as_array().unwrap().len(), 3, "{sub}");

    let thread = studio_mcp::dispatch(&conn, "find_path",
        &json!({"src": format!("paper:{p1_id}"), "dst": format!("question:{qid}"), "max_depth": 3})).unwrap();
    assert_eq!(thread["found"], json!(true), "{thread}");
    assert_eq!(thread["length"], json!(2));

    let updated = studio_mcp::dispatch(&conn, "set_question_status",
        &json!({"question": qid, "status": "answered"})).unwrap();
    assert_eq!(updated["question"]["status"], json!("answered"));

    let screened = studio_mcp::dispatch(&conn, "screen_paper",
        &json!({"paper_id": p2_id, "status": "excluded", "reason": "wrong population"})).unwrap();
    assert_eq!(screened["decision"]["reason"], json!("wrong population"));
    let flow = studio_mcp::dispatch(&conn, "get_prisma_flow", &json!({"format": "svg"})).unwrap();
    assert_eq!(flow["flow"]["excluded"], json!(1), "{flow}");
    assert!(flow["svg"].as_str().unwrap().contains("<svg"));
    let markdown = studio_mcp::dispatch(&conn, "get_prisma_flow", &json!({"format": "markdown"})).unwrap();
    assert!(markdown["markdown"].as_str().unwrap().contains("PRISMA"));

    let keystones = studio_mcp::dispatch(&conn, "analyze_graph", &json!({"limit": 2})).unwrap();
    assert!(!keystones["keystone"]["papers"].as_array().unwrap().is_empty(), "{keystones}");

    let export_path = temp_path("mcp-export").with_extension("bib");
    let exported = studio_mcp::dispatch(&conn, "export_snapshot",
        &json!({"path": export_path.to_string_lossy()})).unwrap();
    assert_eq!(exported["format"], json!("bibtex"), "{exported}");
    assert!(std::fs::read_to_string(&export_path).unwrap().contains("Sleep Memory Consolidation"));
    let _ = std::fs::remove_file(&export_path);
    let _ = c2_id;
}

#[test]
fn studio_html_avoids_inline_string_literal_injection() {
    use research_engine::studio_web_html::WEB_HTML;
    assert!(WEB_HTML.contains("function jsq(value)"), "missing jsq helper");
    // No handler may interpolate escaped user text directly inside a quoted JS string.
    assert!(!WEB_HTML.contains("'${esc("), "escaped value still interpolated inside a single-quoted JS literal");
    assert!(WEB_HTML.contains("jsq(q.id)"), "synthesize button should use jsq");
    assert!(WEB_HTML.contains("replace(/'/g, '&#39;')"), "esc should escape single quotes");
}

#[test]
fn arxiv_parser_survives_multibyte_dates_and_short_years() {
    use research_engine::lattice_providers::parse_arxiv;
    let payload = r#"<feed xmlns="http://www.w3.org/2005/Atom">
      <entry><title>Unicode Date Paper</title><id>http://arxiv.org/abs/2401.00001</id>
      <published>äåäå-01-01T00:00:00Z</published><summary>Abstract.</summary>
      <author><name>A One</name></author></entry>
      <entry><title>Short Date Paper</title><id>http://arxiv.org/abs/2401.00002</id>
      <published>20</published><summary>Abstract.</summary>
      <author><name>B Two</name></author></entry>
    </feed>"#;
    let records = parse_arxiv(payload, 10);
    assert_eq!(records.len(), 2, "{records:?}");
    assert_eq!(records[0]["year"], json!(""));
    assert_eq!(records[1]["year"], json!(""));
    assert_eq!(records[0]["title"], json!("Unicode Date Paper"));
}

#[test]
fn lattice_search_matches_punctuated_single_term_queries() {
    let path = temp_path("punct-search");
    let conn = repo::open(path.to_str().unwrap()).unwrap();
    let (_paper, _) = repo::add_paper(&conn, &meta("Sleep Memory Consolidation", "2023", &[])).unwrap();
    let found = repo::search(&conn, "consolidation,", 20).unwrap();
    assert_eq!(found["papers"].as_array().unwrap().len(), 1, "{found}");
    let empty = repo::search(&conn, "   ", 20).unwrap_err();
    assert!(empty.what.contains("needs a query"));
}

fn paired_fixture(conn: &Connection, label: &str) {
    use research_engine::{core, observations, protocols};
    let research = core::add_research(conn, label, "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let claim = core::add_claim(conn, &rid, "Paired policy effect", "derived", None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = claim["id"].as_str().unwrap().to_string();
    protocols::register(conn, "proto_a", "measure a", false, false, "", "", "agent").unwrap();
    protocols::register(conn, "proto_b", "measure b", false, false, "", "", "agent").unwrap();
    let add = |group: &str, value: f64, day: &str, protocol: &str| {
        let row = observations::add(conn, &cid, group, value, "", "script", "i1", "d1",
            "automated", "r1", "v1", protocol, 1, "raw", "ms", "independent", "", "").unwrap();
        conn.execute("UPDATE observation SET at=?1 WHERE id=?2",
            rusqlite::params![format!("{day}T00:00:00+00:00"), row["id"].as_str().unwrap()]).unwrap();
    };
    add("baseline", 1.0, "2026-01-01", "proto_a");
    add("baseline", 2.0, "2026-01-02", "proto_a");
    add("treatment", 2.0, "2026-01-01", "proto_b");
    add("treatment", 3.0, "2026-01-02", "proto_b");
    let _ = cid;
}

#[test]
fn paired_requires_comparable_provenance_unless_allowed() {
    use research_engine::analysis;
    let (_path, conn) = research_db("paired-policy");
    paired_fixture(&conn, "Paired policy");
    let cid: String = conn.query_row("SELECT id FROM claim LIMIT 1", [], |row| row.get(0)).unwrap();
    let error = analysis::paired_statistics(&conn, &cid, "baseline", "treatment", "", "", "tester").unwrap_err();
    assert!(error.what.contains("not comparable") && error.what.contains("proto_a"), "{}", error.what);
    let allowed = analysis::paired_statistics_with_policy(&conn, &cid, "baseline", "treatment",
        "", "", true, false, "tester").unwrap();
    assert_eq!(allowed["paired_n"], json!(2), "{allowed}");
    assert_eq!(allowed["comparability"]["comparable"], json!(false), "{allowed}");
    let warnings = allowed["warnings"].as_array().unwrap();
    assert!(warnings.iter().any(|w| w.as_str().unwrap_or("").contains("incomparable paired comparison allowed")),
        "{warnings:?}");
}

#[test]
fn paired_rejects_non_finite_stored_values() {
    use research_engine::analysis;
    let (_path, conn) = research_db("paired-nonfinite");
    paired_fixture(&conn, "Paired finite");
    let cid: String = conn.query_row("SELECT id FROM claim LIMIT 1", [], |row| row.get(0)).unwrap();
    let target: String = conn.query_row(
        "SELECT id FROM observation WHERE claim_id=?1 AND group_label='treatment' AND at LIKE '2026-01-01%'",
        rusqlite::params![cid], |row| row.get(0)).unwrap();
    conn.execute("UPDATE observation SET value=9e999 WHERE id=?1", rusqlite::params![target]).unwrap();
    let error = analysis::paired_statistics_with_policy(&conn, &cid, "baseline", "treatment",
        "", "", true, false, "tester").unwrap_err();
    assert!(error.what.contains("no finite numeric value"), "{}", error.what);
}

#[test]
fn statcheck_chi_square_df1_never_doubles_p() {
    use research_engine::forensics::*;
    let mismatch = check_test_statistic("chi2", "3.8416", "0.10", 1.0, None, "=", false, "")
        .expect("p=0.10 is impossible for chi2=3.8416, df=1 (true p~0.05)");
    assert_eq!(mismatch.code, "STATCHECK_P_MISMATCH");
    assert!(check_test_statistic("chi2", "3.8416", "0.05", 1.0, None, "=", false, "").is_none());
    assert!(check_test_statistic("chi2", "3.8416", "0.025", 1.0, None, "=", true, "").is_none());
    // df=1 one-tailed claims a halved p, never a doubled one.
    assert!(check_test_statistic("chi2", "3.8416", "0.10", 1.0, None, "=", true, "").is_some());
}

#[test]
fn sign_flip_monte_carlo_is_smoothed_and_never_zero() {
    use research_engine::stats::*;
    let diffs: Vec<f64> = (1..=25).map(|index| index as f64 / 10.0).collect();
    let p = sign_flip_p_value(&diffs, 20, 10000);
    assert!(p > 0.0 && p <= 0.001, "expected smoothed tiny p, got {p}");
    assert_eq!(p, sign_flip_p_value(&diffs, 20, 10000), "Monte Carlo must be deterministic");
    let steps = p * 10001.0;
    assert!((steps - steps.round()).abs() < 1e-6, "p must lie on the (extreme+1)/(m+1) grid: {p}");
    let p_one = sign_flip_one_sided(&diffs, 20, 10000);
    assert!(p_one > 0.0 && p_one <= 1.0, "{p_one}");
    assert_eq!(p_one, sign_flip_one_sided(&diffs, 20, 10000));
}

#[test]
fn migration_event_is_hash_chained() {
    use research_engine::{core, db::initialize};
    let path = temp_path("migrate-hash");
    let conn = research_engine::db::open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    core::record_event(&conn, "", "test.event", "x", "seed", "tester").unwrap();
    conn.execute("UPDATE schema_meta SET version=14", []).unwrap();
    let migrated = initialize(&conn).unwrap();
    assert_eq!(migrated.as_deref(), Some("schema 14 -> 15"));
    let (hash, seq, prev): (String, i64, String) = conn.query_row(
        "SELECT event_hash, seq, prev_hash FROM event WHERE kind='db.migrate' ORDER BY seq DESC LIMIT 1",
        [], |row| Ok((row.get(0)?, row.get(1)?, row.get(2)?))).unwrap();
    assert_eq!(hash.len(), 64, "migration event must carry a SHA-256 hash: {hash:?}");
    assert!(seq >= 2, "migration event must be sequenced: {seq}");
    assert!(!prev.is_empty(), "migration event must link to the previous hashed event");
    let ledger = core::verify_events(&conn).unwrap();
    assert_eq!(ledger["ok"], json!(true), "{ledger}");
}

#[test]
fn record_event_restarts_chain_after_grandfathered_row() {
    use research_engine::{core, integrity};
    let (_path, conn) = research_db("legacy-chain");
    conn.execute(
        "INSERT INTO event(id, at, research_id, kind, subject, detail, actor) VALUES ('ev_legacy','2026-01-01T00:00:00+00:00','','legacy.seed','','','engine')",
        []).unwrap();
    core::record_event(&conn, "", "test.event", "x", "after legacy", "tester").unwrap();
    let (prev_hash, parent_id, root_id, seq): (String, String, String, i64) = conn.query_row(
        "SELECT prev_hash, parent_id, root_id, seq FROM event WHERE kind='test.event' ORDER BY seq DESC LIMIT 1",
        [], |row| Ok((row.get(0)?, row.get(1)?, row.get(2)?, row.get(3)?))).unwrap();
    assert_eq!(prev_hash, "", "chain must restart after a pre-hash row");
    assert_eq!(parent_id, "ev_legacy");
    assert_eq!(root_id, "ev_legacy");
    assert_eq!(seq, 1);
    let findings = integrity::check(&conn).unwrap();
    assert!(!findings.iter().any(|f| f["code"] == json!("LEDGER-001")), "{findings:?}");
}

#[test]
fn import_rejects_non_object_json_lines() {
    use research_engine::core::parse_import_records;
    let error = parse_import_records("{\"title\":\"A\"}\n42\n").unwrap_err();
    assert!(error.what.contains("line 2 is not a JSON object"), "{}", error.what);
    let error = parse_import_records("42\n{\"title\":\"A\"}\n").unwrap_err();
    assert!(error.what.contains("line 1 is not a JSON object"), "{}", error.what);
    let error = parse_import_records("[42]").unwrap_err();
    assert!(error.what.contains("record 1 is not a JSON object"), "{}", error.what);
    let error = parse_import_records("{\"entries\":[42]}").unwrap_err();
    assert!(error.what.contains("entry 1 is not a JSON object"), "{}", error.what);
}

#[test]
fn contradictions_never_pair_answers_as_support() {
    use research_engine::{core, synthesis};
    let (_path, conn) = research_db("contradiction-answers");
    let research = core::add_research(&conn, "Contradictions", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let question = core::add_question(&conn, &rid, "Does sleep training help memory?").unwrap();
    let qid = question["id"].as_str().unwrap().to_string();
    let answer = core::add_claim(&conn, &rid,
        "Sleep training improves memory consolidation in adults", "derived", None, "", "", 0.7, "", "basis", &[]).unwrap();
    let answer_id = answer["id"].as_str().unwrap().to_string();
    let against = core::add_claim(&conn, &rid,
        "Sleep training fails to improve memory consolidation in adults", "derived", None, "", "", 0.7, "", "basis", &[]).unwrap();
    let against_id = against["id"].as_str().unwrap().to_string();
    core::set_verdict(&conn, &answer_id, "PROVEN", "evidence", "", "", "agent").unwrap();
    core::set_verdict(&conn, &against_id, "PROVEN", "evidence", "", "", "agent").unwrap();
    core::record_edge(&conn, "claim", &answer_id, "question", &qid, "answers").unwrap();
    core::record_edge(&conn, "claim", &against_id, "question", &qid, "contradicts").unwrap();
    let report = synthesis::report(&conn, &rid).unwrap();
    assert!(!report.contains(&format!("{answer_id} vs {against_id}")),
        "answers carries no polarity and must not form a contradiction pair: {report}");

    let support = core::add_claim(&conn, &rid,
        "Sleep training improves memory consolidation in older adults", "derived", None, "", "", 0.7, "", "basis", &[]).unwrap();
    let support_id = support["id"].as_str().unwrap().to_string();
    core::set_verdict(&conn, &support_id, "PROVEN", "evidence", "", "", "agent").unwrap();
    core::record_edge(&conn, "claim", &support_id, "question", &qid, "supports").unwrap();
    let report = synthesis::report(&conn, &rid).unwrap();
    assert!(report.contains(&format!("{support_id} vs {against_id}")),
        "explicit supports still form a pair: {report}");
    assert!(!report.contains(&format!("{answer_id} vs {against_id}")),
        "answers must still be excluded: {report}");
}

#[test]
fn export_verify_folds_record_count_into_ok() {
    use research_engine::{bundle, core};
    let (_path, conn) = research_db("export-count");
    let research = core::add_research(&conn, "Export", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    core::add_claim(&conn, &rid, "Exported claim", "derived", None, "", "", 0.5, "", "basis", &[]).unwrap();
    let out = temp_path("export-count-out").with_extension("jsonl");
    bundle::export_jsonl(&conn, &out, None).unwrap();
    let clean = bundle::verify_export(&out).unwrap();
    assert_eq!(clean["ok"], json!(true), "{clean}");
    let text = std::fs::read_to_string(&out).unwrap();
    let mut lines: Vec<String> = text.lines().map(|line| line.to_string()).collect();
    let mut meta: Value = serde_json::from_str(&lines[0]).unwrap();
    meta["records"] = json!(999);
    lines[0] = serde_json::to_string(&meta).unwrap();
    std::fs::write(&out, lines.join("\n") + "\n").unwrap();
    let tampered = bundle::verify_export(&out).unwrap();
    assert_eq!(tampered["digest_match"], json!(true), "{tampered}");
    assert_eq!(tampered["counts_match"], json!(false), "{tampered}");
    assert_eq!(tampered["ok"], json!(false), "a record-count lie must fail the intact check: {tampered}");
    let _ = std::fs::remove_file(&out);
}

#[test]
fn integrated_report_shows_safety_status_and_findings() {
    use research_engine::engine;
    let analysis = json!({
        "program": "Candidate",
        "summary": {"verdict": "REJECT", "passes": 0, "failures": 0, "unknowns": 0, "safety_findings": 1},
        "design": [],
        "safety": [{"compound_id": "C1", "status": "FAIL_SAFETY", "findings": "hERG margin 4.0x below the 10x fail threshold"}]
    });
    let report = engine::render_report(&analysis);
    assert!(report.contains("C1: FAIL_SAFETY - hERG margin 4.0x below the 10x fail threshold"), "{report}");
}
