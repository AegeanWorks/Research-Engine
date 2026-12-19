use research_engine::engine;
use research_engine::series;
use serde_json::json;

fn parse(chunks: &[&str], field: Option<usize>, delimiter: Option<&str>) -> research_engine::Result<Vec<f64>> {
    let owned: Vec<String> = chunks.iter().map(|s| s.to_string()).collect();
    series::parse_numbers(&owned, field, delimiter)
}

#[test]
fn series_parse_numbers_forms_and_errors() {
    assert_eq!(parse(&["1, 2", "3\n4"], None, None).unwrap(), vec![1.0, 2.0, 3.0, 4.0]);
    assert_eq!(parse(&[".5 +2 1e3"], None, None).unwrap(), vec![0.5, 2.0, 1000.0]);
    assert_eq!(parse(&["1 oops 3"], None, None).unwrap_err().what, "'oops' is not a number.");
    for token in ["nan", "inf", "-inf", "Infinity"] {
        assert!(parse(&[token], None, None).unwrap_err().what.contains("not a finite number"), "{token}");
    }
    assert!(parse(&["", "  ", ","], None, None).is_err());
    let lines = ["host1 42 active\n", "host2 99 idle\n", "host3 15 active\n"];
    assert_eq!(parse(&lines, Some(2), None).unwrap(), vec![42.0, 99.0, 15.0]);
    assert_eq!(parse(&["10|20|30"], None, Some("|")).unwrap(), vec![10.0, 20.0, 30.0]);
    let csv = ["2026-10-24,GET,/api,200,45.5\n", "2026-10-24,POST,/login,200,120.2\n"];
    assert_eq!(parse(&csv, Some(5), Some(",")).unwrap(), vec![45.5, 120.2]);
    assert!(parse(&["only_one_col\n"], Some(2), None).unwrap_err().what.contains("fewer than 2 columns"));
    assert!(parse(&["10 20"], Some(0), None).unwrap_err().what.contains("must be 1 or greater"));
    assert!(parse(&["10 20"], None, Some("")).unwrap_err().what.contains("cannot be empty"));
}

#[test]
fn series_percentile_and_summary_contract() {
    let one_to_ten: Vec<f64> = (1..=10).map(|n| n as f64).collect();
    assert_eq!(series::percentile(&one_to_ten, 0.9).unwrap(), 9.0);
    assert_eq!(series::percentile(&[4.0], 0.9).unwrap(), 4.0);
    assert!(series::percentile(&[1.0], 0.0).is_err());
    assert!(series::percentile(&[], 0.9).is_err());

    let odd = series::summarize(&[2.0, 4.0, 6.0], None).unwrap();
    assert_eq!((odd.count, odd.total, odd.minimum, odd.maximum, odd.mean, odd.median, odd.p90),
               (3, 12.0, 2.0, 6.0, 4.0, 4.0, 6.0));
    assert!((odd.stdev - (8.0_f64 / 3.0).sqrt()).abs() < 1e-12);
    assert_eq!(series::summarize(&[1.0, 2.0, 3.0, 4.0], None).unwrap().median, 2.5);
    assert!((series::summarize(&[1.0, 2.0, 3.0], None).unwrap().stdev - 0.816496580927726).abs() < 1e-12);
    assert_eq!(series::summarize(&[5.0, 5.0, 5.0], None).unwrap().stdev, 0.0);
    let extreme = series::summarize(&[1e308, -1e308], None).unwrap();
    assert_eq!((extreme.total, extreme.mean, extreme.median, extreme.stdev, extreme.maximum),
               (0.0, 0.0, 0.0, 1e308, 1e308));
    assert_eq!(series::summarize(&[1e308, 0.0], None).unwrap().median, 5e307);
    assert!(series::summarize(&[1e308, 1e308], None).unwrap_err().what.contains("sum exceeds"));
    let dict = series::summarize(&[2.0, 3.0, 5.0, 8.0], None).unwrap().as_dict();
    assert_eq!(dict.as_object().unwrap().len(), 8);
    assert_eq!(dict["count"], json!(4));
    assert_eq!(dict["sum"], json!(18.0));
    assert_eq!(dict["median"], json!(4.0));
    let vals: Vec<f64> = (1..=100).map(|n| n as f64).collect();
    let custom = series::summarize(&vals, Some(&[50.0, 95.0, 99.0])).unwrap();
    let dict = custom.as_dict();
    assert_eq!(dict["percentiles"], json!({"50": 50.0, "95": 95.0, "99": 99.0}));
    for key in ["count", "sum", "min", "max", "mean", "median", "p90", "stdev"] {
        assert!(dict.get(key).is_some(), "{key}");
    }
    assert!(series::summarize(&[1.0, 2.0], Some(&[0.0])).is_err());
    assert!(series::summarize(&[1.0, 2.0], Some(&[105.0])).is_err());
    let empty = series::summarize(&[1.0, 2.0], Some(&[])).unwrap().as_dict();
    assert!(empty.get("percentiles").is_none() && empty.get("p90").is_some());
    assert!(series::summarize(&[], None).is_err());
    assert!(series::summarize(&[1.0, f64::NAN], None).is_err());
}

#[test]
fn series_histogram_and_boxplot_contract() {
    let ten: Vec<f64> = (0..10).map(|n| n as f64).collect();
    let hist = series::build_histogram(&ten, 5).unwrap();
    assert_eq!(hist.edges.len(), 6);
    assert_eq!((hist.edges[0], hist.edges[5]), (0.0, 9.0));
    assert_eq!(hist.counts, vec![2, 2, 2, 2, 2]);
    let two = series::build_histogram(&[0.0, 10.0], 2).unwrap();
    assert_eq!(two.edges, vec![0.0, 5.0, 10.0]);
    assert_eq!(two.counts, vec![1, 1]);
    assert_eq!(series::build_histogram(&[0.0, 5.0, 10.0], 2).unwrap().counts, vec![1, 2]);
    let flat = series::build_histogram(&[5.0, 5.0, 5.0], 4).unwrap();
    assert_eq!(flat.edges, vec![5.0, 5.0]);
    assert_eq!(flat.counts, vec![3]);
    let negative = series::build_histogram(&[-3.0, -2.0, -1.0, 0.0], 3).unwrap();
    assert_eq!(negative.edges, vec![-3.0, -2.0, -1.0, 0.0]);
    assert_eq!(negative.counts, vec![1, 1, 2]);
    let extreme = series::build_histogram(&[1e308, -1e308], 2).unwrap();
    assert_eq!(extreme.counts, vec![1, 1]);
    assert!(extreme.edges.iter().all(|edge| edge.is_finite()));
    assert!(series::build_histogram(&[1.0], 0).is_err());
    assert!(series::build_histogram(&[1.0], 101).is_err());
    assert!(series::build_histogram(&[], 10).is_err());
    assert!(series::build_histogram(&[1.0, f64::INFINITY], 10).is_err());

    let box_vals: Vec<f64> = (1..=100).map(|n| n as f64).collect();
    let boxplot = series::build_boxplot(&box_vals).unwrap();
    assert_eq!((boxplot.minimum, boxplot.q1, boxplot.median, boxplot.q3, boxplot.maximum),
               (1.0, 25.0, 50.5, 75.0, 100.0));
    let box_flat = series::build_boxplot(&[5.0, 5.0, 5.0]).unwrap();
    assert_eq!((box_flat.minimum, box_flat.q1, box_flat.median, box_flat.q3, box_flat.maximum),
               (5.0, 5.0, 5.0, 5.0, 5.0));
    assert!(series::build_boxplot(&[]).is_err());
    assert!(series::build_boxplot(&[1.0, f64::NAN]).is_err());
}

#[test]
fn series_charts_match_gauge_golden_output() {
    let rising: Vec<f64> = (0..8).map(|n| n as f64).collect();
    assert_eq!(series::sparkline(&rising, 20, false).unwrap(), "\u{2581}\u{2582}\u{2583}\u{2584}\u{2585}\u{2586}\u{2587}\u{2588}");
    assert_eq!(series::sparkline(&[5.0, 5.0, 5.0], 10, false).unwrap(), "\u{2585}\u{2585}\u{2585}");
    assert_eq!(series::sparkline(&[5.0, 5.0, 5.0], 10, true).unwrap(), "+++");
    assert_eq!(series::sparkline(&[0.0, 10.0], 4, false).unwrap(), "\u{2581}\u{2588}");
    assert_eq!(series::sparkline(&(0..100).map(|n| n as f64).collect::<Vec<_>>(), 20, false).unwrap().chars().count(), 20);
    assert_eq!(series::sparkline(&[1e308, -1e308], 2, false).unwrap(), "\u{2588}\u{2581}");
    assert_eq!(series::bar_chart(&[1e308, -1e308], 11, true).unwrap(),
               " 1e+308       |#####\n-1e+308  #####|");
    assert!(series::sparkline(&[], 10, false).is_err());

    assert_eq!(series::resample(&[0.0, 1.0, 2.0, 3.0, 4.0], 2).unwrap(), vec![0.5, 3.0]);
    assert_eq!(series::resample(&[1.0, 2.0, 3.0], 5).unwrap(), vec![1.0, 2.0, 3.0]);
    assert_eq!(series::resample(&[1e308, 1e308], 1).unwrap(), vec![1e308]);
    assert_eq!(series::resample(&[1e308, 0.0], 1).unwrap(), vec![5e307]);
    assert!(series::resample(&[1.0], 0).is_err());

    assert_eq!(series::bar_chart(&[1.0, 2.0, 3.0], 10, true).unwrap(),
               "1  |###\n2  |######\n3  |#########");
    assert_eq!(series::bar_chart(&[-1.0, 0.0, 2.0], 11, true).unwrap(),
               "-1  ###|\n 0     |\n 2     |#######");
    assert_eq!(series::bar_chart(&[0.0, 0.0], 5, true).unwrap(), "0    |\n0    |");
    assert!(series::bar_chart(&[], 10, true).is_err());
    assert!(series::bar_chart(&[1.0], 1, true).is_err());

    let table = series::stats_table(&series::summarize(&[2.0, 3.0, 5.0, 8.0], None).unwrap());
    assert_eq!(table, "count   4\nsum     18\nmin     2\nmax     8\nmean    4.5\nmedian  4\np90     8\nstdev   2.29129");
    assert_eq!(series::format_number(-0.0), "0");
    assert_eq!(series::format_number(1e20), "1e+20");
    assert_eq!(series::format_number(0.816496580927726), "0.816497");
    let vals: Vec<f64> = (1..=100).map(|n| n as f64).collect();
    let custom_table = series::stats_table(&series::summarize(&vals, Some(&[50.0, 95.0, 99.0])).unwrap());
    assert!(custom_table.contains("p50") && custom_table.contains("p95") && custom_table.contains("p99"));
    assert!(!custom_table.contains("p90"));
    assert!(series::stats_table(&series::summarize(&[1.0, 2.0], Some(&[])).unwrap()).contains("p90"));

    let rendered_hist = series::render_histogram(&series::build_histogram(&[0.0, 1.0, 1.0, 1.0], 2).unwrap(), 10, true).unwrap();
    assert_eq!(rendered_hist, "[0, 0.5)  ###         1\n[0.5, 1]  ##########  3");
    let flat_hist = series::render_histogram(&series::build_histogram(&[5.0, 5.0, 5.0], 4).unwrap(), 5, true).unwrap();
    assert_eq!(flat_hist, "[5]  #####  3");
    let empty_bins = series::render_histogram(&series::build_histogram(&[0.0, 9.0], 3).unwrap(), 6, true).unwrap();
    assert_eq!(empty_bins, "[0, 3)  ######  1\n[3, 6)          0\n[6, 9]  ######  1");
    assert!(series::render_histogram(&series::build_histogram(&[1.0, 1.0, 2.0], 2).unwrap(), 4, false).unwrap().contains('\u{2588}'));
    assert!(series::render_histogram(&series::build_histogram(&[1.0, 2.0], 2).unwrap(), 1, true).is_err());
    let wide = series::render_histogram(&series::build_histogram(&[1e16, 1e16 + 2.0, 1e16 + 4.0], 5).unwrap(), 6, true).unwrap();
    let labels: Vec<&str> = wide.lines().map(|line| line.split("  ").next().unwrap().trim()).collect();
    let unique: std::collections::HashSet<&str> = labels.iter().copied().collect();
    assert_eq!(labels.len(), unique.len());
    assert!(wide.contains("10000000000000002"), "{wide}");

    let box_vals: Vec<f64> = (0..=100).map(|n| n as f64).collect();
    let ascii_box = series::render_box(&series::build_boxplot(&box_vals).unwrap(), 21, true).unwrap();
    let lines: Vec<&str> = ascii_box.lines().collect();
    assert_eq!(lines.len(), 2);
    assert_eq!(lines[0], "|----[====|====]----|");
    assert!(lines[1].contains("min: 0") && lines[1].contains("q1: 25") && lines[1].contains("med: 50")
        && lines[1].contains("q3: 75") && lines[1].contains("max: 100"));
    let unicode_box = series::render_box(&series::build_boxplot(&box_vals).unwrap(), 21, false).unwrap();
    assert_eq!(unicode_box.lines().next().unwrap(),
               "\u{251c}\u{2500}\u{2500}\u{2500}\u{2500}[\u{2550}\u{2550}\u{2550}\u{2550}\u{2502}\u{2550}\u{2550}\u{2550}\u{2550}]\u{2500}\u{2500}\u{2500}\u{2500}\u{2524}");
    let flat_box = series::render_box(&series::build_boxplot(&[42.0, 42.0, 42.0]).unwrap(), 20, true).unwrap();
    assert!(flat_box.contains("[42]"));
    let collapsed = series::render_box(&series::build_boxplot(&[0.0, 0.0, 0.0, 0.0, 10.0]).unwrap(), 21, true).unwrap();
    assert_eq!(collapsed.lines().next().unwrap(), "[]------------------|");
    let top_med = series::render_box(&series::build_boxplot(&[0.0, 100.0, 100.0]).unwrap(), 21, true).unwrap();
    assert_eq!(top_med.lines().next().unwrap(), "[===================]");
    assert!(series::render_box(&series::build_boxplot(&[1.0, 2.0]).unwrap(), 4, true).is_err());
}

#[test]
fn series_capabilities_run_through_engine() {
    let summary = engine::execute("series.summary", &json!({"values": [2, 3, 5, 8]})).unwrap();
    assert_eq!(summary["summary"]["count"], json!(4));
    assert_eq!(summary["summary"]["median"], json!(4.0));
    assert_eq!(summary["table"], json!("count   4\nsum     18\nmin     2\nmax     8\nmean    4.5\nmedian  4\np90     8\nstdev   2.29129"));
    let hist = engine::execute("series.histogram", &json!({"text": "0 1 1 1", "bins": 2, "width": 10, "ascii_only": true})).unwrap();
    assert_eq!(hist["edges"], json!([0.0, 0.5, 1.0]));
    assert_eq!(hist["counts"], json!([1, 3]));
    assert!(hist["rendered"].as_str().unwrap().contains("[0.5, 1]"));
    let boxplot = engine::execute("series.boxplot", &json!({"values": [1, 2, 3, 4, 5]})).unwrap();
    assert_eq!(boxplot["median"], json!(3.0));
    let spark = engine::execute("series.sparkline", &json!({"values": [0, 1, 2, 3, 4, 5, 6, 7], "width": 8})).unwrap();
    assert_eq!(spark["rendered"], json!("\u{2581}\u{2582}\u{2583}\u{2584}\u{2585}\u{2586}\u{2587}\u{2588}"));
    let bars = engine::execute("series.bars", &json!({"values": [1, 2, 3], "width": 10, "ascii_only": true})).unwrap();
    assert_eq!(bars["rendered"], json!("1  |###\n2  |######\n3  |#########"));
    assert!(engine::execute("series.summary", &json!({"values": []})).is_err());
    assert!(engine::execute("series.summary", &json!({})).is_err());
}

fn table_json(id: &str, file: &str, headers: &[&str], rows: &[Vec<String>]) -> serde_json::Value {
    serde_json::json!({
        "table_id": id, "source_file": file,
        "headers": headers,
        "rows": rows,
    })
}

#[test]
fn forensics_parse_and_context_guard() {
    use research_engine::forensics::{assess_table_context, normalize_p_value, parse_exact_number};
    let a = parse_exact_number("2.50").unwrap();
    let b = parse_exact_number("2.5").unwrap();
    assert_eq!((a.decimals, a.scaled), (2, 250));
    assert_eq!((b.decimals, b.scaled), (1, 25));
    assert!(parse_exact_number("NaN").is_none());
    assert!(parse_exact_number("N/A").is_none());
    assert!(parse_exact_number("1e-4").is_none());
    assert_eq!(parse_exact_number("1,234.50").unwrap().scaled, 123450);
    assert_eq!(normalize_p_value("5.8 \u{00D7} 10\u{207B}\u{2074}"), "0.00058");
    assert_eq!(normalize_p_value("5.8 \u{00D7} 10^-4"), "0.00058");
    assert_eq!(normalize_p_value("5.8e-4"), "0.00058");
    assert_eq!(normalize_p_value("0.05"), "0.05");
    let disclosed = assess_table_context(
        "Table 2: Simulated Monte Carlo runs (seed=42)",
        "Values were generated synthetically.", "");
    assert_eq!(disclosed["status"], json!("SIMULATION_DISCLOSED"));
    assert_eq!(disclosed["disclosed_seeds"], json!([42]));
    let measured = assess_table_context(
        "Table 1: Electron microscopy particle diameter measurements (nm)",
        "Samples were collected from 48 biological replicates.", "");
    assert_eq!(measured["status"], json!("MEASURED_CLAIMED"));
    assert_eq!(measured["disclosed_seeds"], json!([]));
    let toy = assess_table_context("Table 3: Toy example data", "", "");
    assert_eq!(toy["status"], json!("TOY_ILLUSTRATIVE"));
}

#[test]
fn forensics_grim_and_grimmer_contract() {
    use research_engine::forensics::*;
    let hit = check_grim("3.45", 30, 1, "Table 1:Row 2", true).unwrap();
    assert_eq!(hit.code, "GRIM_IMPOSSIBLE");
    assert_eq!(hit.tier, VERIFIED_ANOMALY);
    assert!(hit.public_eligible);
    let rescued = check_grim("3.46", 30, 1, "Table 1:Row 3", true).unwrap();
    assert_eq!(rescued.code, "GRIM_TRUNCATION_RESCUE");
    assert_eq!(rescued.tier, NEEDS_HUMAN_REVIEW);
    assert!(!rescued.public_eligible);
    assert!(check_grim("3.47", 30, 1, "", true).is_none());
    let pct = check_grim_percentage("23.5%", 83, "Table 1:Pct", true).unwrap();
    assert_eq!(pct.tier, VERIFIED_ANOMALY);
    let unconfirmed = check_grim("3.45", 30, 1, "", false).unwrap();
    assert_eq!(unconfirmed.tier, NEEDS_HUMAN_REVIEW);

    let g1 = check_grimmer("3.47", "0.05", 30, "Table 2:Group A", true).unwrap();
    assert_eq!(g1.code, "GRIMMER_G1_INTEGRALITY");
    assert_eq!(g1.tier, VERIFIED_ANOMALY);
    let se = check_grimmer("3.47", "0.35", 30, "Table 2:Group B", true).unwrap();
    assert_eq!(se.code, "GRIMMER_SE_MISLABEL_RESCUE");
    assert_eq!(se.tier, NEEDS_HUMAN_REVIEW);
    let n1 = check_grimmer("5.00", "0.25", 1, "", true).unwrap();
    assert_eq!(n1.code, "GRIMMER_N1_POSITIVE_SD");
    let neg = check_grimmer("5.00", "-0.25", 10, "", true).unwrap();
    assert_eq!(neg.code, "IMPOSSIBLE_NEGATIVE_SD");
    assert!(check_grimmer("3.47", "0.05", 0, "", true).is_none());
}

#[test]
fn forensics_statcheck_contract() {
    use research_engine::forensics::*;
    let imp = check_test_statistic("F", "-2.40", "0.012", 2.0, Some(40.0), "=", false, "").unwrap();
    assert_eq!(imp.code, "IMPOSSIBLE_VALUE");
    assert_eq!(imp.tier, VERIFIED_ANOMALY);
    let gross = check_test_statistic("t", "0.50", "0.0001", 28.0, None, "=", false, "").unwrap();
    assert_eq!(gross.code, "STATCHECK_P_MISMATCH");
    assert_eq!(gross.tier, VERIFIED_ANOMALY);
    assert!(check_test_statistic("t", "2.05", "0.050", 28.0, None, "=", false, "").is_none());
    let floor = check_test_statistic("chi2", "33.756", "0.001", 4.0, None, "=", false, "").unwrap();
    assert_eq!(floor.code, "STATCHECK_P_MISMATCH");
    assert_eq!(floor.tier, NEEDS_HUMAN_REVIEW);
    assert!(!floor.public_eligible);
    let false_sig = check_test_statistic("chi2", "0.100", "0.001", 4.0, None, "=", false, "").unwrap();
    assert_eq!(false_sig.tier, VERIFIED_ANOMALY);
    assert!(false_sig.public_eligible);
    assert!(check_test_statistic("t", "4.92", "5.8 \u{00D7} 10\u{207B}\u{2074}", 8.0, None, "=", false, "").is_none());
    assert!(check_test_statistic("t", "4.92", "5.8e-4", 8.0, None, "=", false, "").is_none());
    assert!(check_test_statistic("z", "1.96", "0.05", 0.0, None, "<", false, "").is_none());
    let less = check_test_statistic("t", "0.10", "0.05", 20.0, None, "<", false, "").unwrap();
    assert_eq!(less.code, "STATCHECK_P_MISMATCH");
}

#[test]
fn forensics_duplicate_blocks_contract() {
    use research_engine::forensics::*;
    let base = [12.34, 15.67, 18.91, 21.05, 14.22, 19.88, 23.41, 16.79, 20.11, 13.55];
    let rows: Vec<Vec<String>> = base.iter().enumerate()
        .map(|(i, v)| vec![format!("{v:.2}"), format!("{:.2}", v + 2.5), (i % 2).to_string()])
        .collect();
    let table = table_json("Table_3", "t3.csv", &["ctrl", "treated", "flag"], &rows);
    let hits = detect_duplicate_blocks(&[table]).unwrap();
    assert_eq!(hits.len(), 1);
    assert_eq!(hits[0].code, "DUP_OFFSET");
    assert_eq!(hits[0].tier, VERIFIED_ANOMALY);

    // sequential index columns skipped
    let vals_b = [4.01, 9.73, 2.56, 7.14, 6.09, 3.42, 8.85, 5.37, 1.98, 7.66];
    let r1: Vec<Vec<String>> = base.iter().enumerate().map(|(i, v)| vec![(i + 1).to_string(), format!("M{i}"), format!("{v:.2}")]).collect();
    let r2: Vec<Vec<String>> = vals_b.iter().enumerate().map(|(i, v)| vec![(i + 1).to_string(), format!("M{i}"), format!("{v:.2}")]).collect();
    let t1 = table_json("Table 1", "PMC1.xml", &["NO", "Metabolite", "MW"], &r1);
    let t2 = table_json("Table 2", "PMC1.xml", &["NO", "Metabolite", "hERG"], &r2);
    assert!(detect_duplicate_blocks(&[t1, t2]).unwrap().is_empty());

    // dotted index headers skipped
    let dotted_rows: Vec<Vec<String>> = base.iter().zip(vals_b.iter()).enumerate()
        .map(|(i, (a, b))| vec![(i + 1).to_string(), (i + 2).to_string(), format!("{a:.2}"), format!("{b:.2}")]).collect();
    let dotted = table_json("Table 1", "t1.csv", &["No.", "No.", "Val A", "Val B"], &dotted_rows);
    assert!(detect_duplicate_blocks(&[dotted]).unwrap().is_empty());

    // cross-table identical headers downgrade to review; within-table stays verified
    let pop = [3.47, 29.59, 0.14, 286.82, 0.08, 5.15, 31.94, 6.19];
    let p1_rows: Vec<Vec<String>> = pop.iter().enumerate().map(|(i, v)| vec![format!("C{i}"), format!("{v:.2}"), (2000 + i * 1000).to_string()]).collect();
    let p2_rows: Vec<Vec<String>> = pop.iter().enumerate().map(|(i, v)| vec![format!("C{i}"), format!("{v:.2}"), format!("{:.2}", 1.0 + i as f64 * 0.1)]).collect();
    let p1 = table_json("Table 1", "PMC1.xml", &["Country", "Population aged 50 + , millions", "GDP"], &p1_rows);
    let p2 = table_json("Table 2", "PMC1.xml", &["Country", "Population aged 50 + , millions", "Prevalence"], &p2_rows);
    let cross = detect_duplicate_blocks(&[p1, p2]).unwrap();
    assert_eq!(cross.len(), 1);
    assert_eq!(cross[0].code, "DUP_IDENTICAL");
    assert_eq!(cross[0].tier, NEEDS_HUMAN_REVIEW);
    assert!(!cross[0].public_eligible);
    let within_rows: Vec<Vec<String>> = base.iter().map(|v| vec![format!("{v:.2}"), format!("{v:.2}")]).collect();
    let within = table_json("Table 1", "t1.csv", &["Experiment A", "Experiment B"], &within_rows);
    let inside = detect_duplicate_blocks(&[within]).unwrap();
    assert_eq!(inside.len(), 1);
    assert_eq!(inside[0].code, "DUP_IDENTICAL");
    assert_eq!(inside[0].tier, VERIFIED_ANOMALY);

    // raw vs correlation cross-table different headers downgrade
    let raw_rows: Vec<Vec<String>> = base.iter().map(|v| vec![format!("{v:.2}")]).collect();
    let t_raw = table_json("raw", "raw.csv", &["24hr"], &raw_rows.clone());
    let t_corr = table_json("correlation", "corr.csv", &["24hr GP"], &raw_rows.clone());
    let diff_headers = detect_duplicate_blocks(&[t_raw, t_corr]).unwrap();
    assert_eq!(diff_headers.len(), 1);
    assert_eq!(diff_headers[0].tier, NEEDS_HUMAN_REVIEW);

    // xlsx cross-sheet copies skipped
    let t_x1 = table_json("workbook:raw", "supp.xlsx", &["24hr"], &raw_rows.clone());
    let t_x2 = table_json("workbook:correlation", "supp.xlsx", &["24hr GP"], &raw_rows);
    assert!(detect_duplicate_blocks(&[t_x1, t_x2]).unwrap().is_empty());

    // error and axis columns skipped
    let errs = [0.000515481, 0.000720542, 0.000470933, 0.00053033, 0.0000544472, 0.000138688, 0.00014155, 0.000260215, 0.000323855, 0.0000947523];
    let err_rows: Vec<Vec<String>> = errs.iter().enumerate().map(|(i, e)| {
        let t = 0.3 * (i as f64 + 1.0);
        vec![format!("{t:.1}"), format!("{e:.9}"), format!("{e:.9}"), format!("{:.6}", t * 0.325839 + 289.902248)]
    }).collect();
    let err_table = table_json("Fig. 3b", "supp.xlsx", &["time/s", "YF_err", "HA_err", "Field/mT"], &err_rows);
    assert!(detect_duplicate_blocks(&[err_table]).unwrap().is_empty());

    // constant and regular grid skipped; identical data columns still detected
    let sweep: Vec<String> = (0..10).map(|i| format!("{:.1}", 10.0 + 0.5 * i as f64)).collect();
    let grid_rows: Vec<Vec<String>> = (0..10).map(|i| vec![
        sweep[i].clone(), sweep[i].clone(), "5.5".to_string(), "5.5".to_string(),
        format!("{:.2}", base[i]), format!("{:.2}", base[i]),
    ]).collect();
    let grid_table = table_json("T1", "t1.csv", &["Sweep", "Sweep copy", "Fixed A", "Fixed B", "Data A", "Data B"], &grid_rows);
    let grid_hits = detect_duplicate_blocks(&[grid_table]).unwrap();
    assert_eq!(grid_hits.len(), 1);
    assert_eq!(grid_hits[0].code, "DUP_IDENTICAL");
}

#[test]
fn forensic_capabilities_run_through_engine() {
    let grim = engine::execute("audit.grim", &json!({"mean": "3.45", "n": 30})).unwrap();
    assert_eq!(grim["finding"]["code"], json!("GRIM_IMPOSSIBLE"));
    let pct = engine::execute("audit.grim-percentage", &json!({"percentage": "23.5%", "n": 83})).unwrap();
    assert_eq!(pct["finding"]["tier"], json!("VERIFIED_ANOMALY"));
    let grimmer = engine::execute("audit.grimmer", &json!({"mean": "3.47", "sd": "0.35", "n": 30})).unwrap();
    assert_eq!(grimmer["finding"]["code"], json!("GRIMMER_SE_MISLABEL_RESCUE"));
    let stat = engine::execute("audit.statcheck", &json!({"stat_type": "F", "stat": "-2.40", "p": "0.012", "df1": 2, "df2": 40})).unwrap();
    assert_eq!(stat["finding"]["code"], json!("IMPOSSIBLE_VALUE"));
    let context = engine::execute("audit.context", &json!({"table_caption": "Table 2: Simulated Monte Carlo (seed=42)", "surrounding_text": "synthetic"})).unwrap();
    assert_eq!(context["status"], json!("SIMULATION_DISCLOSED"));
    let duplicate = engine::execute("audit.duplicates", &json!({"tables": [{
        "table_id": "T", "source_file": "t.csv", "headers": ["a", "b"],
        "rows": [["12.34","12.34"],["15.67","15.67"],["18.91","18.91"],["21.05","21.05"],["14.22","14.22"],["19.88","19.88"],["23.41","23.41"],["16.79","16.79"],["20.11","20.11"],["13.55","13.55"]]
    }]})).unwrap();
    assert_eq!(duplicate["findings"][0]["code"], json!("DUP_IDENTICAL"));
    assert!(engine::execute("audit.grim", &json!({"mean": "3.45"})).is_err());
}

#[test]
fn article_writer_seed_and_jsonl_both_import() {
    use research_engine::core;
    use research_engine::db::{initialize, open};
    let path = std::env::temp_dir().join(format!("re-integration-writer-{}.db", std::process::id()));
    let _ = std::fs::remove_file(&path);
    let _ = std::fs::remove_file(path.with_extension("db-wal"));
    let _ = std::fs::remove_file(path.with_extension("db-shm"));
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Seed Import", "", None).unwrap();
    let rid = research["id"].as_str().unwrap().to_string();
    let seed = json!({
        "schema": "https://aegeanworks.org/schemas/article-citations/1",
        "kind": "article-citations/1",
        "article": {"slug": "demo"},
        "manifest": {"entry_count": 2},
        "entries": [
            {"key": "alpha2024", "type": "article", "title": "Seed Alpha", "authors": "A One",
             "year": 2024, "doi": "10.1000/seed-alpha", "venue": "Journal", "pmid": "12345678"},
            {"key": "beta2023", "type": "inproceedings", "title": "Seed Beta", "authors": "B Two",
             "year": 2023, "doi": "10.1000/seed-beta", "venue": "Proceedings"}
        ]
    });
    let records = core::parse_import_records(&seed.to_string()).unwrap();
    assert_eq!(records.len(), 2);
    assert_eq!(records[0]["kind"], json!("paper"));
    assert_eq!(records[0]["tags"], json!("pmid:12345678"));
    assert_eq!(records[1]["kind"], json!("paper"));
    let summary = core::import_sources(&conn, &rid, &records, None, true).unwrap();
    assert_eq!(summary["added"].as_i64(), Some(2), "{summary}");
    let sources = core::list_sources(&conn, Some(&rid)).unwrap();
    assert_eq!(sources.len(), 2);
    assert!(sources.iter().any(|row| row["title"] == json!("Seed Alpha")
        && row["kind"] == json!("paper") && row["tags"] == json!("pmid:12345678")));

    // JSONL and a single pretty-printed object stay supported.
    let jsonl = "{\"title\": \"Line One\", \"year\": 2020}\n\n{\"title\": \"Line Two\", \"year\": 2021}\n";
    assert_eq!(core::parse_import_records(jsonl).unwrap().len(), 2);
    let single = core::parse_import_records(&json!({"title": "Single", "year": 2022, "type": "book"}).to_string()).unwrap();
    assert_eq!(single.len(), 1);
    assert_eq!(single[0]["kind"], json!("book"));
    let malformed = core::parse_import_records("{not json\n").unwrap_err();
    assert!(malformed.what.contains("line 1 is not JSON"), "{}", malformed.what);
}

#[test]
fn paired_statistics_match_modelduck_contract() {
    use research_engine::stats::*;
    let close = |a: f64, b: f64| assert!((a - b).abs() < 1e-9, "{a} != {b}");
    assert_eq!(wilson(20, 21, None), json!({"low": 77.3, "high": 99.2}));
    assert_eq!(wilson(0, 10, None), json!({"low": 0.0, "high": 27.8}));
    assert_eq!(wilson(0, 0, None), json!({"low": 0.0, "high": 0.0}));

    close(mcnemar_exact(0, 0), 1.0);
    close((mcnemar_exact(0, 6) * 10000.0).round() / 10000.0, 0.0313);
    close(mcnemar_exact(6, 0), mcnemar_exact(0, 6));
    close((mcnemar_exact(2, 8) * 10000.0).round() / 10000.0, 0.1094);
    close(mcnemar_one_sided(5, 0), 0.03125);
    close(mcnemar_one_sided(5, 1), 7.0 / 64.0);
    close(mcnemar_one_sided(7, 1), 9.0 / 256.0);
    close(mcnemar_one_sided(1, 0), 0.5);
    close(mcnemar_one_sided(0, 5), 1.0);
    close(mcnemar_one_sided(0, 0), 1.0);

    close(sign_flip_p_value(&[], 20, 10000), 1.0);
    close(sign_flip_p_value(&[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, -1.0, -1.0], 20, 10000),
          mcnemar_exact(2, 6));
    close((sign_flip_p_value(&[1.0; 6], 20, 10000) * 10000.0).round() / 10000.0, 0.0313);
    close((sign_flip_p_value(&[-0.33; 5], 20, 10000) * 10000.0).round() / 10000.0, 0.0625);
    let fractions = sign_flip_p_value(&[1.0, 1.0, 1.0, 0.33, 0.33], 20, 10000);
    close((fractions * 10000.0).round() / 10000.0, 0.0625);
    assert!(fractions < mcnemar_exact(0, 3));

    let grouped: Vec<f64> = (0..18).map(|index| if index % 3 == 0 { 0.1 } else if index % 3 == 1 { -0.2 } else { 0.3 }).collect();
    let grouped_p = sign_flip_p_value(&grouped, 20, 10000);
    assert!(grouped_p > 0.0 && grouped_p <= 1.0);

    // Reference single-array subset enumeration must agree on mixed magnitudes.
    let family: Vec<f64> = (0..12).map(|index| {
        (if index % 2 == 1 { 1.0 } else { -1.0 }) / 3.0 + if index % 4 == 0 { 0.01 } else { 0.0 }
    }).collect();
    let n = family.len();
    let total: usize = 1 << n;
    let all: f64 = family.iter().sum();
    let observed = all.abs();
    let mut extreme = 0usize;
    for mask in 0..total {
        let mut sum = 0.0;
        for (bit, value) in family.iter().enumerate() {
            if mask & (1 << bit) != 0 { sum += value; }
        }
        if (2.0 * sum - all).abs() >= observed - 1e-12 { extreme += 1; }
    }
    let reference = extreme as f64 / total as f64;
    assert!((sign_flip_p_value(&family, 20, 10000) - reference).abs() < 1e-12);

    let diffs: Vec<f64> = (0..25).map(|index| if index % 3 == 0 { -0.5 } else { 0.25 }).collect();
    let first = sign_flip_p_value(&diffs, 20, 10000);
    assert_eq!(sign_flip_p_value(&diffs, 20, 10000), first);
    assert!((0.0..=1.0).contains(&first));

    close(sign_flip_one_sided(&[-1.0, -1.0, -1.0, -1.0, -1.0], 20, 10000), 0.03125);
    close(sign_flip_one_sided(&[-3.0, -1.0], 20, 10000), 0.25);
    close(sign_flip_one_sided(&[-2.0, -1.0, 1.0], 20, 10000), 0.375);
    close(sign_flip_one_sided(&[2.0, 1.0, 1.0], 20, 10000), 1.0);
    close(sign_flip_one_sided(&[], 20, 10000), 1.0);
}

#[test]
fn analysis_paired_endpoint_pairs_by_matched_day() {
    use research_engine::analysis;
    use research_engine::core;
    use research_engine::db::{initialize, open};
    use research_engine::observations;
    let path = std::env::temp_dir().join(format!("re-integration-paired-{}.db", std::process::id()));
    let _ = std::fs::remove_file(&path);
    let _ = std::fs::remove_file(path.with_extension("db-wal"));
    let _ = std::fs::remove_file(path.with_extension("db-shm"));
    let conn = open(path.to_str().unwrap()).unwrap();
    initialize(&conn).unwrap();
    let research = core::add_research(&conn, "Paired", "", None).unwrap();
    let rid = research["id"].as_str().unwrap();
    let claim = core::add_claim(&conn, rid, "Paired effect", "derived", None, "", "", 0.5, "", "basis", &[]).unwrap();
    let cid = claim["id"].as_str().unwrap().to_string();
    let baseline = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0];
    let treatment = [0.0, 0.0, 0.0, 1.0, 1.0, 1.0];
    let mut ids: Vec<(&str, String)> = Vec::new();
    for (index, value) in baseline.iter().enumerate() {
        let row = observations::add(&conn, &cid, "baseline", *value, "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").unwrap();
        let id = row["id"].as_str().unwrap().to_string();
        conn.execute("UPDATE observation SET at=?1 WHERE id=?2",
            rusqlite::params![format!("2026-01-0{}T00:00:00+00:00", index + 1), id]).unwrap();
        ids.push(("baseline", id));
    }
    for (index, value) in treatment.iter().enumerate() {
        let row = observations::add(&conn, &cid, "treatment", *value, "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").unwrap();
        let id = row["id"].as_str().unwrap().to_string();
        conn.execute("UPDATE observation SET at=?1 WHERE id=?2",
            rusqlite::params![format!("2026-01-0{}T00:00:00+00:00", index + 1), id]).unwrap();
        ids.push(("treatment", id));
    }
    let result = analysis::paired_statistics(&conn, &cid, "baseline", "treatment", "", "", "tester").unwrap();
    assert_eq!(result["paired_n"], json!(6));
    assert_eq!(result["pairs"].as_array().unwrap().len(), 6);
    assert_eq!(result["pairs"][0]["day"], json!("2026-01-01"));
    assert_eq!(result["pairs"][0]["difference"], json!(-1.0));
    assert_eq!(result["sign_flip"]["exact"], json!(true));
    assert!((result["sign_flip"]["p_two_sided"].as_f64().unwrap() - 0.25).abs() < 1e-12);
    assert!((result["sign_flip"]["p_one_sided"].as_f64().unwrap() - 0.125).abs() < 1e-12);
    assert_eq!(result["mcnemar"]["regressed"], json!(3));
    assert_eq!(result["mcnemar"]["improved"], json!(0));
    assert!((result["mcnemar"]["p_two_sided"].as_f64().unwrap() - 0.25).abs() < 1e-12);
    assert_eq!(result["binary"]["baseline"]["passed"], json!(6));
    assert_eq!(result["binary"]["treatment"]["passed"], json!(3));
    assert_eq!(result["binary"]["baseline"]["ci95"], json!({"low": 61.0, "high": 100.0}));

    let extra = observations::add(&conn, &cid, "baseline", 1.0, "", "", "", "", "", "", "", "", 1, "raw", "", "unclassified", "", "").unwrap();
    conn.execute("UPDATE observation SET at='2026-01-07T00:00:00+00:00' WHERE id=?1",
        rusqlite::params![extra["id"].as_str().unwrap()]).unwrap();
    let error = analysis::paired_statistics(&conn, &cid, "baseline", "treatment", "", "", "tester").unwrap_err();
    assert!(error.what.contains("do not cover the same matched days"), "{}", error.what);
    let same = analysis::paired_statistics(&conn, &cid, "baseline", "baseline", "", "", "tester").unwrap_err();
    assert!(same.what.contains("cannot pair group"));
    let _ = ids;
}
