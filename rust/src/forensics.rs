//! Forensic numerics: exact-decimal parsing, context guard, GRIM/GRIMMER,
//! rounding-aware statcheck, and duplicate numeric block detection.
//!
//! The findings are deterministic diagnostics with a proof transcript; a
//! mathematical inconsistency indicates an error, never intent.

use regex::Regex;
use serde_json::{json, Value};

use crate::error::{EngineError, Result};

pub const VERIFIED_ANOMALY: &str = "VERIFIED_ANOMALY";
pub const NEEDS_HUMAN_REVIEW: &str = "NEEDS_HUMAN_REVIEW";
pub const INCONCLUSIVE: &str = "INCONCLUSIVE";
const CAVEAT: &str = "Mathematical inconsistency indicates an error; it does not by itself establish intent.";

fn invalid(message: String) -> EngineError {
    EngineError::new(message.clone(), "the forensic numeric input is missing, non-finite or malformed.", "fix the input fields and retry; see `audit.*` in rust/README.md.")
}

#[derive(Debug, Clone)]
pub struct ParsedNumber {
    pub raw: String,
    pub scaled: i128,
    pub decimals: usize,
}

impl ParsedNumber {
    pub fn to_f64(&self) -> f64 {
        self.scaled as f64 / 10f64.powi(self.decimals as i32)
    }
}

/// Parse a raw string into an exact decimal preserving trailing zeros.
/// Rejects scientific notation, NaN, infinities and non-numeric text.
pub fn parse_exact_number(raw: &str) -> Option<ParsedNumber> {
    let cleaned = raw.trim().replace(',', "");
    if cleaned.is_empty() {
        return None;
    }
    let pattern = Regex::new(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$").ok()?;
    if !pattern.is_match(&cleaned) {
        return None;
    }
    let (negative, body) = match cleaned.strip_prefix('-') {
        Some(rest) => (true, rest),
        None => (false, cleaned.strip_prefix('+').unwrap_or(&cleaned)),
    };
    let (integer, fraction) = match body.split_once('.') {
        Some((integer, fraction)) => (integer, fraction),
        None => (body, ""),
    };
    let digits = format!("{integer}{fraction}");
    if digits.is_empty() || !digits.bytes().all(|b| b.is_ascii_digit()) {
        return None;
    }
    let decimals = fraction.len();
    let magnitude: i128 = digits.parse().ok()?;
    let scaled = if negative { -magnitude } else { magnitude };
    Some(ParsedNumber { raw: cleaned, scaled, decimals })
}

fn pow10(exponent: usize) -> Option<i128> {
    let mut value: i128 = 1;
    for _ in 0..exponent {
        value = value.checked_mul(10)?;
    }
    Some(value)
}

fn scaled_at(value: &ParsedNumber, max_decimals: usize) -> Option<i128> {
    value.scaled.checked_mul(pow10(max_decimals - value.decimals)?)
}

fn format_scaled(scaled: i128, decimals: usize) -> String {
    let negative = scaled < 0;
    let digits = scaled.abs().to_string();
    let mut text = if decimals == 0 {
        digits
    } else if digits.len() <= decimals {
        format!("0.{}{}", "0".repeat(decimals - digits.len()), digits)
    } else {
        let split = digits.len() - decimals;
        format!("{}.{}", &digits[..split], &digits[split..])
    };
    if negative && scaled != 0 {
        text.insert(0, '-');
    }
    text
}

fn superscript_translate(text: &str) -> String {
    text.chars().map(|c| match c {
        '\u{2070}' => '0', '\u{00B9}' => '1', '\u{00B2}' => '2', '\u{00B3}' => '3', '\u{2074}' => '4',
        '\u{2075}' => '5', '\u{2076}' => '6', '\u{2077}' => '7', '\u{2078}' => '8', '\u{2079}' => '9',
        '\u{207B}' => '-', '\u{207A}' => '+', other => other,
    }).collect()
}

/// Normalize plain or scientific-notation p-values (e.g. `5.8 × 10⁻⁴`) to a decimal string.
pub fn normalize_p_value(raw: &str) -> String {
    let text = raw.trim().replace('\u{2212}', "-").replace('\u{2013}', "-");
    let compact = text.replace(' ', "");
    let pattern = Regex::new(r"^([+-]?(?:\d+(?:\.\d+)?|\.\d+))(?:[eE]([+-]?\d+)|(?:\u{00D7}|x|\*)10(?:\s*(?:\^|\*\*)?\s*)?(.+))$").ok();
    let Some(regex) = pattern else { return text; };
    let Some(captures) = regex.captures(&compact) else { return text; };
    let mantissa = captures.get(1).map(|m| m.as_str()).unwrap_or("");
    let exponent_raw = captures.get(2).or_else(|| captures.get(3)).map(|m| m.as_str()).unwrap_or("");
    let exponent_text = superscript_translate(exponent_raw);
    let trimmed = exponent_text.trim_start_matches('^').trim_start_matches('*').trim_start_matches('+');
    if trimmed.is_empty() {
        return text;
    }
    let exponent: i32 = match trimmed.parse() {
        Ok(value) => value,
        Err(_) => return text,
    };
    let Some(parsed) = parse_exact_number(mantissa) else { return text; };
    if exponent >= 0 {
        let Some(scale) = pow10(exponent as usize) else { return text; };
        let Some(scaled) = parsed.scaled.checked_mul(scale) else { return text; };
        return format_scaled(scaled, parsed.decimals);
    }
    // A hostile exponent such as `1e-2147483648` must not overflow the
    // negation or allocate gigabytes of zero padding; leave such inputs as
    // the original text when they exceed a sane decimal precision.
    const MAX_NEGATIVE_EXPONENT: i32 = 1000;
    let Some(magnitude) = exponent.checked_neg() else { return text; };
    if magnitude > MAX_NEGATIVE_EXPONENT {
        return text;
    }
    let scale_places = parsed.decimals + magnitude as usize;
    format_scaled(parsed.scaled, scale_places)
}

#[derive(Debug, Clone)]
pub struct Finding {
    pub detector: String,
    pub code: String,
    pub tier: &'static str,
    pub summary: String,
    pub location: String,
    pub log10_fp: Option<f64>,
    pub reported_values: Vec<String>,
    pub proof: Value,
    pub public_eligible: bool,
}

impl Finding {
    fn new(detector: &str, code: &str, tier: &'static str, summary: String, location: &str) -> Self {
        Finding {
            detector: detector.to_string(),
            code: code.to_string(),
            tier,
            summary,
            location: location.to_string(),
            log10_fp: None,
            reported_values: Vec::new(),
            proof: json!({}),
            public_eligible: tier == VERIFIED_ANOMALY,
        }
    }

    pub fn to_json(&self) -> Value {
        let log10 = match self.log10_fp {
            Some(value) if value.is_finite() => json!(value),
            Some(_) => json!("-inf"),
            None => Value::Null,
        };
        json!({
            "detector": self.detector,
            "code": self.code,
            "tier": self.tier,
            "summary": self.summary,
            "location": self.location,
            "log10_fp": log10,
            "reported_values": self.reported_values,
            "proof": self.proof,
            "caveat": CAVEAT,
            "public_eligible": self.public_eligible,
        })
    }
}

fn floor_div(numerator: i128, denominator: i128) -> i128 {
    numerator.div_euclid(denominator)
}

fn ceil_div(numerator: i128, denominator: i128) -> i128 {
    -((-numerator).div_euclid(denominator))
}

fn candidate_sums(mean_int: i128, decimals: usize, n: i128, granularity: i128) -> Option<(Vec<i128>, bool)> {
    let q = pow10(decimals)?;
    let denominator = 2 * q * granularity;
    let low = 2 * n * mean_int - n;
    let high = 2 * n * mean_int + n;
    let k_low = ceil_div(low, denominator);
    let k_high = floor_div(high, denominator);
    if k_high - k_low > 1_000_000 {
        return None;
    }
    let mut candidates = Vec::new();
    for k in k_low..=k_high {
        candidates.push(granularity * k);
    }
    let boundary_only = candidates.len() == 1
        && (2 * q * candidates[0] - 2 * n * mean_int).abs() == n;
    Some((candidates, boundary_only))
}

fn truncation_sums(mean_int: i128, decimals: usize, n: i128, granularity: i128) -> Option<Vec<i128>> {
    let q = pow10(decimals)?;
    let denominator = q * granularity;
    let low = n * mean_int;
    let high = n * (mean_int + 1);
    let k_low = ceil_div(low, denominator);
    let k_high = floor_div(high, denominator);
    if k_high - k_low > 1_000_000 {
        return None;
    }
    let mut candidates = Vec::new();
    for k in k_low..=k_high {
        if k * denominator < high {
            candidates.push(granularity * k);
        }
    }
    Some(candidates)
}

/// Exact GRIM test on a reported mean string and integer sample size `n`.
pub fn check_grim(mean_raw: &str, n: i64, granularity: i64, location: &str, n_explicit: bool) -> Option<Finding> {
    if n <= 0 || granularity <= 0 {
        return None;
    }
    let parsed = parse_exact_number(mean_raw)?;
    if parsed.decimals > 5 {
        return None;
    }
    let n = n as i128;
    let granularity = granularity as i128;
    let (candidates, boundary_only) = candidate_sums(parsed.scaled, parsed.decimals, n, granularity)?;
    if boundary_only {
        let mut finding = Finding::new("GRIM", "GRIM_EDGE", INCONCLUSIVE,
            format!("Mean {} (n={}) lies on a rounding-halfway tie.", parsed.raw, n), location);
        finding.reported_values = vec![parsed.raw.clone(), format!("n={n}")];
        finding.proof = json!({"mean": parsed.raw, "n": n, "granularity": granularity, "candidates": candidates});
        return Some(finding);
    }
    if !candidates.is_empty() {
        return None;
    }
    let trunc_candidates = truncation_sums(parsed.scaled, parsed.decimals, n, granularity)?;
    if !trunc_candidates.is_empty() {
        let mut finding = Finding::new("GRIM", "GRIM_TRUNCATION_RESCUE", NEEDS_HUMAN_REVIEW,
            format!("Mean {} (n={}) is not attainable under nearest rounding, but is attainable under floor truncation.",
                parsed.raw, n), location);
        finding.reported_values = vec![parsed.raw.clone(), format!("n={n}")];
        finding.proof = json!({"mean": parsed.raw, "n": n, "granularity": granularity, "truncation_sums": trunc_candidates});
        return Some(finding);
    }
    let tier = if n_explicit { VERIFIED_ANOMALY } else { NEEDS_HUMAN_REVIEW };
    let mut finding = Finding::new("GRIM", "GRIM_IMPOSSIBLE", tier,
        format!("Reported mean {} is not attainable for integer sample size n={} (granularity={}).",
            parsed.raw, n, granularity), location);
    finding.log10_fp = Some(f64::NEG_INFINITY);
    finding.reported_values = vec![parsed.raw.clone(), format!("n={n}")];
    finding.proof = json!({"mean": parsed.raw, "decimals": parsed.decimals, "n": n, "granularity": granularity,
        "nearest_sums": [], "truncation_sums": []});
    finding.public_eligible = tier == VERIFIED_ANOMALY;
    Some(finding)
}

/// Exact GRIM test on a reported percentage of integer sample size `n`.
pub fn check_grim_percentage(pct_raw: &str, n: i64, location: &str, n_explicit: bool) -> Option<Finding> {
    if n <= 0 {
        return None;
    }
    let parsed = parse_exact_number(pct_raw.trim().trim_end_matches('%'))?;
    if parsed.decimals > 5 {
        return None;
    }
    let n = n as i128;
    let q = pow10(parsed.decimals)?;
    let denominator = 200 * q;
    let low = 2 * n * parsed.scaled - n;
    let high = 2 * n * parsed.scaled + n;
    let k_low = ceil_div(low, denominator);
    let k_high = floor_div(high, denominator);
    let candidates_exist = (k_low..=k_high).any(|k| (0..=n).contains(&k));
    if candidates_exist {
        return None;
    }
    let tier = if n_explicit { VERIFIED_ANOMALY } else { NEEDS_HUMAN_REVIEW };
    let mut finding = Finding::new("GRIM_PCT", "GRIM_PCT_IMPOSSIBLE", tier,
        format!("Reported percentage {}% is not attainable for integer denominator n={}.", parsed.raw, n), location);
    finding.log10_fp = Some(f64::NEG_INFINITY);
    finding.reported_values = vec![format!("{}%", parsed.raw), format!("n={n}")];
    finding.proof = json!({"percentage": parsed.raw, "decimals": parsed.decimals, "n": n, "candidates": []});
    finding.public_eligible = tier == VERIFIED_ANOMALY;
    Some(finding)
}

#[derive(Clone, Copy, Debug)]
struct Frac {
    num: i128,
    den: i128,
}

fn gcd(mut a: i128, mut b: i128) -> i128 {
    a = a.abs();
    b = b.abs();
    while b != 0 {
        let tmp = a % b;
        a = b;
        b = tmp;
    }
    if a == 0 { 1 } else { a }
}

impl Frac {
    fn new(num: i128, den: i128) -> Self {
        let mut num = num;
        let mut den = den;
        if den < 0 {
            num = -num;
            den = -den;
        }
        let g = gcd(num, den);
        Frac { num: num / g, den: den / g }
    }

    fn from_int(value: i128) -> Self {
        Frac { num: value, den: 1 }
    }

    fn add(self, other: Self) -> Self {
        Frac::new(self.num * other.den + other.num * self.den, self.den * other.den)
    }

    fn sub(self, other: Self) -> Self {
        Frac::new(self.num * other.den - other.num * self.den, self.den * other.den)
    }

    fn mul(self, other: Self) -> Self {
        Frac::new(self.num * other.num, self.den * other.den)
    }

    fn lt(self, other: Self) -> bool {
        self.num * other.den < other.num * self.den
    }

    fn to_json(self) -> Value {
        if self.den == 1 { json!(self.num) } else { json!(format!("{}/{}", self.num, self.den)) }
    }
}

fn ceil_frac(value: Frac) -> i128 {
    ceil_div(value.num, value.den)
}

fn floor_frac(value: Frac) -> i128 {
    floor_div(value.num, value.den)
}

fn isqrt(value: i128) -> i128 {
    if value <= 0 { return 0; }
    let mut root = (value as f64).sqrt() as i128;
    while (root + 1) * (root + 1) <= value { root += 1; }
    while root * root > value { root -= 1; }
    root
}

fn grimmer_sum_feasible(candidate_sum: i128, n: i128, w_lo: Frac, w_hi: Frac) -> (bool, &'static str, Value) {
    let r = candidate_sum.rem_euclid(n);
    let r_sq_over_n = Frac::new(r * r, n);
    if n == 2 {
        let lo = ceil_frac(Frac::from_int(2).mul(w_lo)).max(0);
        let hi = floor_frac(Frac::from_int(2).mul(w_hi));
        for value in lo..=hi {
            let root = isqrt(value);
            if root * root == value && root % 2 == r % 2 {
                return (true, "PASS", json!({"two_w": value}));
            }
        }
        return (false, "GRIMMER_N2_NOT_SQUARE", json!({"w_lo": w_lo.to_json(), "w_hi": w_hi.to_json()}));
    }
    let m_lo = ceil_frac(w_lo.add(r_sq_over_n));
    let m_hi = floor_frac(w_hi.add(r_sq_over_n));
    if m_lo > m_hi {
        return (false, "GRIMMER_G1_INTEGRALITY", json!({"w_lo": w_lo.to_json(), "w_hi": w_hi.to_json(), "r": r}));
    }
    let min_w = Frac::new(r * (n - r), n);
    let mut valid_m = Vec::new();
    let mut failed_g2 = false;
    let mut failed_g3 = false;
    for m in m_lo..=m_hi {
        let w_m = Frac::from_int(m).sub(r_sq_over_n);
        if w_m.lt(min_w) {
            failed_g2 = true;
            continue;
        }
        if m % 2 != r % 2 {
            failed_g3 = true;
            continue;
        }
        valid_m.push(m);
    }
    if !valid_m.is_empty() {
        let capped: Vec<i128> = valid_m.into_iter().take(10).collect();
        return (true, "PASS", json!({"valid_m": capped}));
    }
    if failed_g2 && !failed_g3 {
        return (false, "GRIMMER_G2_MIN_DISPERSION", json!({"min_w": min_w.to_json(), "w_hi": w_hi.to_json(), "r": r}));
    }
    (false, "GRIMMER_G3_PARITY", json!({"m_range": [m_lo, m_hi], "r": r}))
}

fn sd_w_interval(sd_int: i128, decimals: usize, n: i128) -> Option<(Frac, Frac)> {
    let q = pow10(decimals)?;
    let sd_lo = Frac::new((2 * sd_int - 1).max(0), 2 * q);
    let sd_hi = Frac::new(2 * sd_int + 1, 2 * q);
    let factor = Frac::from_int(n - 1);
    Some((factor.mul(sd_lo).mul(sd_lo), factor.mul(sd_hi).mul(sd_hi)))
}

/// Exact GRIMMER SD-consistency test with SE and variance rescue checks.
///
/// GRIMMER needs candidate sums consistent with the reported mean; when the
/// mean itself is GRIM-inconsistent there are none, so this returns `None`.
/// Run `check_grim` (capability `audit.grim`) first to flag that mean.
pub fn check_grimmer(mean_raw: &str, sd_raw: &str, n: i64, location: &str, n_explicit: bool) -> Option<Finding> {
    if n <= 0 {
        return None;
    }
    let mean_p = parse_exact_number(mean_raw)?;
    let sd_p = parse_exact_number(sd_raw)?;
    if mean_p.decimals > 5 || sd_p.decimals > 5 {
        return None;
    }
    let n = n as i128;
    if sd_p.scaled < 0 {
        let mut finding = Finding::new("GRIMMER", "IMPOSSIBLE_NEGATIVE_SD", VERIFIED_ANOMALY,
            format!("Reported SD {} is negative, which is mathematically impossible.", sd_p.raw), location);
        finding.log10_fp = Some(f64::NEG_INFINITY);
        finding.reported_values = vec![mean_p.raw.clone(), sd_p.raw.clone(), format!("n={n}")];
        finding.proof = json!({"mean": mean_p.raw, "sd": sd_p.raw, "n": n});
        finding.public_eligible = true;
        return Some(finding);
    }
    if n == 1 && sd_p.scaled > 0 {
        let mut finding = Finding::new("GRIMMER", "GRIMMER_N1_POSITIVE_SD", VERIFIED_ANOMALY,
            format!("Reported positive SD {} with n=1 is mathematically undefined.", sd_p.raw), location);
        finding.log10_fp = Some(f64::NEG_INFINITY);
        finding.reported_values = vec![mean_p.raw.clone(), sd_p.raw.clone(), "n=1".to_string()];
        finding.proof = json!({"mean": mean_p.raw, "sd": sd_p.raw, "n": 1});
        finding.public_eligible = true;
        return Some(finding);
    }
    if n == 1 {
        return None;
    }
    let (candidates, boundary_only) = candidate_sums(mean_p.scaled, mean_p.decimals, n, 1)?;
    if candidates.is_empty() || boundary_only {
        return None;
    }
    let (w_lo, w_hi) = sd_w_interval(sd_p.scaled, sd_p.decimals, n)?;
    let mut failure_codes: Vec<&'static str> = Vec::new();
    let mut failure_details: Vec<Value> = Vec::new();
    for cand_sum in &candidates {
        let (ok, code, detail) = grimmer_sum_feasible(*cand_sum, n, w_lo, w_hi);
        if ok {
            return None;
        }
        failure_codes.push(code);
        let mut entry = detail;
        if let Some(object) = entry.as_object_mut() {
            object.insert("sum".to_string(), json!(cand_sum));
            object.insert("code".to_string(), json!(code));
        }
        failure_details.push(entry);
    }
    let q = pow10(sd_p.decimals)?;
    let half_lo = Frac::new((2 * sd_p.scaled - 1).max(0), 2 * q);
    let half_hi = Frac::new(2 * sd_p.scaled + 1, 2 * q);
    // Rescue 1: SE mislabelled as SD (SD = SE * sqrt(n)).
    let se_as_sd = sd_p.to_f64() * (n as f64).sqrt();
    let factor = Frac::from_int(n * (n - 1));
    let w_se_lo = factor.mul(half_lo).mul(half_lo);
    let w_se_hi = factor.mul(half_hi).mul(half_hi);
    if candidates.iter().any(|s| grimmer_sum_feasible(*s, n, w_se_lo, w_se_hi).0) {
        let mut finding = Finding::new("GRIMMER", "GRIMMER_SE_MISLABEL_RESCUE", NEEDS_HUMAN_REVIEW,
            format!("Reported SD {} (mean={}, n={}) fails GRIMMER as SD but is consistent if mislabelled as SE (implied SD\u{2248}{:.3}).",
                sd_p.raw, mean_p.raw, n, se_as_sd), location);
        finding.reported_values = vec![mean_p.raw.clone(), sd_p.raw.clone(), format!("n={n}")];
        finding.proof = json!({"mean": mean_p.raw, "sd": sd_p.raw, "n": n, "failures": failure_details});
        return Some(finding);
    }
    // Rescue 2: Variance mislabelled as SD (W = (n - 1) * var).
    let factor_var = Frac::from_int(n - 1);
    let w_var_lo = factor_var.mul(half_lo);
    let w_var_hi = factor_var.mul(half_hi);
    if candidates.iter().any(|s| grimmer_sum_feasible(*s, n, w_var_lo, w_var_hi).0) {
        let mut finding = Finding::new("GRIMMER", "GRIMMER_VAR_MISLABEL_RESCUE", NEEDS_HUMAN_REVIEW,
            format!("Reported SD {} (mean={}, n={}) fails GRIMMER as SD but is consistent if mislabelled as variance.",
                sd_p.raw, mean_p.raw, n), location);
        finding.reported_values = vec![mean_p.raw.clone(), sd_p.raw.clone(), format!("n={n}")];
        finding.proof = json!({"mean": mean_p.raw, "sd": sd_p.raw, "n": n, "failures": failure_details});
        return Some(finding);
    }
    let tier = if n_explicit { VERIFIED_ANOMALY } else { NEEDS_HUMAN_REVIEW };
    let code = failure_codes.first().copied().unwrap_or("GRIMMER_G1_INTEGRALITY");
    let mut finding = Finding::new("GRIMMER", code, tier,
        format!("Reported SD {} is mathematically inconsistent with mean {} for integer data of size n={} ({}).",
            sd_p.raw, mean_p.raw, n, code), location);
    finding.log10_fp = Some(f64::NEG_INFINITY);
    finding.reported_values = vec![mean_p.raw.clone(), sd_p.raw.clone(), format!("n={n}")];
    finding.proof = json!({"mean": mean_p.raw, "sd": sd_p.raw, "n": n, "candidate_sums": candidates, "failures": failure_details});
    finding.public_eligible = tier == VERIFIED_ANOMALY;
    Some(finding)
}

fn recompute_p_values(stat_type: &str, stat_val: f64, df1: f64, df2: Option<f64>, one_tailed: bool) -> Vec<f64> {
    let mut results = Vec::new();
    match stat_type {
        "t" => {
            let p_two = crate::stats::t_two_sided_p(stat_val.abs(), df1);
            results.push(p_two);
            if one_tailed { results.push(p_two / 2.0); }
        }
        "f" => {
            if let Some(df2) = df2 {
                results.push(crate::stats::f_sf(stat_val, df1, df2));
            }
        }
        "chi2" => {
            let p_up = crate::stats::chi2_sf(stat_val, df1);
            results.push(p_up);
            // For df=1, chi2_sf is already the two-sided p (Z^2). A directional
            // one-tailed report halves it; it is never doubled.
            if one_tailed && (df1 - 1.0).abs() < 1e-9 { results.push(p_up / 2.0); }
        }
        "r" => {
            if stat_val.abs() < 1.0 {
                let t_val = stat_val * (df1 / (1.0 - stat_val * stat_val)).sqrt();
                let p_two = crate::stats::t_two_sided_p(t_val.abs(), df1);
                results.push(p_two);
                if one_tailed { results.push(p_two / 2.0); }
            }
        }
        "z" => {
            let p_two = crate::stats::normal_two_sided_p(stat_val.abs());
            results.push(p_two);
            if one_tailed { results.push(p_two / 2.0); }
        }
        _ => {}
    }
    results
}

/// Check a reported test statistic and p-value for mathematical impossibility or gross mismatch.
#[allow(clippy::too_many_arguments)]
pub fn check_test_statistic(
    stat_type: &str,
    stat_raw: &str,
    p_raw: &str,
    df1: f64,
    df2: Option<f64>,
    p_operator: &str,
    one_tailed_allowed: bool,
    location: &str,
) -> Option<Finding> {
    let st = stat_type.to_lowercase();
    let stat_p = parse_exact_number(stat_raw)?;
    let normalized_p = normalize_p_value(p_raw);
    let p_parsed = parse_exact_number(&normalized_p)?;
    let stat_val = stat_p.to_f64();
    let p_val = p_parsed.to_f64();
    let mut impossible_reason = String::new();
    if !(0.0..=1.0).contains(&p_val) {
        impossible_reason = format!("p={p_raw} outside [0, 1]");
    } else if st == "f" && (stat_val < 0.0 || df1 <= 0.0 || df2.is_none() || df2.unwrap_or(0.0) <= 0.0) {
        impossible_reason = format!("invalid F-test domain (F={stat_raw}, df1={df1}, df2={:?})", df2);
    } else if st == "chi2" && (stat_val < 0.0 || df1 <= 0.0) {
        impossible_reason = format!("invalid chi2 domain (chi2={stat_raw}, df={df1})");
    } else if st == "r" && (stat_val.abs() > 1.0 || df1 <= 0.0) {
        impossible_reason = format!("invalid correlation domain (r={stat_raw}, df={df1})");
    } else if st == "t" && df1 <= 0.0 {
        impossible_reason = format!("invalid t-test df={df1}");
    }
    if !impossible_reason.is_empty() {
        let mut finding = Finding::new("STATCHECK", "IMPOSSIBLE_VALUE", VERIFIED_ANOMALY,
            format!("Reported test statistic is mathematically impossible: {impossible_reason}."), location);
        finding.log10_fp = Some(f64::NEG_INFINITY);
        finding.reported_values = vec![format!("{st}={stat_raw}"), format!("p{p_operator}{p_raw}")];
        finding.proof = json!({
            "stat_type": st, "stat": stat_raw, "df1": df1, "df2": df2, "p": p_raw,
            "p_normalized": normalized_p, "p_operator": p_operator,
            "one_tailed_allowed": one_tailed_allowed, "reason": impossible_reason,
        });
        finding.public_eligible = true;
        return Some(finding);
    }
    let half_stat = 0.5 * 10.0_f64.powi(-(stat_p.decimals as i32));
    let stat_grid = [stat_val - half_stat, stat_val, stat_val + half_stat];
    let mut candidate_ps = Vec::new();
    for candidate in stat_grid {
        if matches!(st.as_str(), "f" | "chi2") && candidate < 0.0 { continue; }
        if st == "r" && candidate.abs() >= 1.0 { continue; }
        candidate_ps.extend(recompute_p_values(&st, candidate, df1, df2, one_tailed_allowed));
    }
    if candidate_ps.is_empty() {
        return None;
    }
    let half_p = 0.5 * 10.0_f64.powi(-(p_parsed.decimals as i32));
    match p_operator {
        "<" => if candidate_ps.iter().any(|p| *p < p_val + 1e-12) { return None; },
        ">" => if candidate_ps.iter().any(|p| *p > p_val - 1e-12) { return None; },
        _ => if candidate_ps.iter().any(|p| (*p - p_val).abs() <= half_p + 1e-9) { return None; },
    }
    let p_best = candidate_ps.iter().copied().min_by(|a, b| {
        (a - p_val).abs().partial_cmp(&(b - p_val).abs()).unwrap_or(std::cmp::Ordering::Equal)
    }).unwrap_or(p_val);
    let p_rep_clamped = p_val.clamp(1e-300, 1.0);
    let p_best_clamped = p_best.clamp(1e-300, 1.0);
    let gap = (p_rep_clamped.log10() - p_best_clamped.log10()).abs();
    let mut tier = if gap > 2.0 {
        VERIFIED_ANOMALY
    } else if gap > 0.5 || ((p_val < 0.05) != (p_best < 0.05)) {
        NEEDS_HUMAN_REVIEW
    } else {
        return None;
    };
    if tier == VERIFIED_ANOMALY && p_val <= 0.001 && p_best < p_val {
        tier = NEEDS_HUMAN_REVIEW;
    }
    let mut finding = Finding::new("STATCHECK", "STATCHECK_P_MISMATCH", tier,
        format!("Reported {st}={stat_raw} (df={df1}) yields p={p_best:.4}, inconsistent with reported p{p_operator}{p_raw} (log10 gap={gap:.2})."),
        location);
    finding.log10_fp = if tier == VERIFIED_ANOMALY { Some(f64::NEG_INFINITY) } else { None };
    finding.reported_values = vec![format!("{st}={stat_raw}"), format!("p{p_operator}{p_raw}")];
    finding.proof = json!({
        "stat_type": st, "stat": stat_raw, "df1": df1, "df2": df2, "p_reported": p_raw,
        "p_normalized": normalized_p, "p_operator": p_operator,
        "one_tailed_allowed": one_tailed_allowed, "p_recomputed": p_best,
        "log10_gap": (gap * 1000.0).round() / 1000.0,
    });
    finding.public_eligible = tier == VERIFIED_ANOMALY;
    Some(finding)
}

fn find_matches(text: &str, patterns: &[Regex]) -> Vec<String> {
    let mut hits: Vec<String> = Vec::new();
    for pattern in patterns {
        for found in pattern.find_iter(text) {
            let term = found.as_str().to_lowercase();
            if !hits.contains(&term) { hits.push(term); }
        }
    }
    hits
}

fn pattern_list(patterns: &[&str]) -> Vec<Regex> {
    patterns.iter().filter_map(|pattern| Regex::new(&format!("(?i){pattern}")).ok()).collect()
}

fn assess_context_patterns() -> (Vec<Regex>, Vec<Regex>, Vec<Regex>, Regex, Regex) {
    (
        pattern_list(&[
            r"\bsimulat\w*\b", r"\bsynthe\w*\b", r"\bmonte\s+carlo\b", r"\bin\s+silico\b",
            r"\bcomputer[- ]generat\w*\b", r"\bartificial\w*\b", r"\bpseudorandom\w*\b",
            r"\brandomly\s+generat\w*\b",
        ]),
        pattern_list(&[
            r"\billustrative\b", r"\btoy\s+(?:example|data|dataset|table)\b", r"\bhypothetical\b",
        ]),
        pattern_list(&[
            r"\brandom(?:ly)?\s+assign\w*\b", r"\brandomi[sz]ation\b", r"\ballocation\s+sequence\b",
            r"\bpermuted\s+block\b",
        ]),
        Regex::new(r"(?i)\b(?:simulation\s+study|monte\s+carlo\s+(?:simulation|study)|synthetic\s+experiments?)\b").unwrap(),
        Regex::new(r"(?i)\b(?:random\s+)?seed\s*(?:=|of|:|was|is)?\s*(\d{1,10})\b").unwrap(),
    )
}

/// Classify whether a table is disclosed as synthetic, allocation, toy, or measured.
pub fn assess_table_context(table_caption: &str, surrounding_text: &str, paper_text: &str) -> Value {
    let (disclosure, toy, allocation, sim_section, seed_re) = assess_context_patterns();
    let local_text = format!("{table_caption}\n{surrounding_text}");
    let full_text = format!("{local_text}\n{paper_text}");
    let mut seeds: Vec<u32> = Vec::new();
    for captures in seed_re.captures_iter(&full_text) {
        if let Some(seed) = captures.get(1).and_then(|m| m.as_str().parse::<u32>().ok()) {
            if !seeds.contains(&seed) { seeds.push(seed); }
        }
    }
    seeds.sort_unstable();
    let disclosure_hits = find_matches(&local_text, &disclosure);
    let (status, matched) = if !disclosure_hits.is_empty() {
        ("SIMULATION_DISCLOSED", disclosure_hits)
    } else {
        let toy_hits = find_matches(&local_text, &toy);
        if !toy_hits.is_empty() {
            ("TOY_ILLUSTRATIVE", toy_hits)
        } else {
            let alloc_hits = find_matches(&local_text, &allocation);
            if !alloc_hits.is_empty() {
                ("ALLOCATION_CONTEXT", alloc_hits)
            } else {
                let sim_hits = find_matches(paper_text, &[sim_section]);
                if !sim_hits.is_empty() {
                    ("SIMULATION_SECTION_PRESENT", sim_hits)
                } else {
                    ("MEASURED_CLAIMED", Vec::new())
                }
            }
        }
    };
    json!({"status": status, "matched_terms": matched, "disclosed_seeds": seeds})
}

const SUMMARY_LABELS: &[&str] = &[
    "sem", "se", "sd", "se m", "s.e.m", "s.e.m.", "s.e.", "s.e", "s.d.", "s.d", "pooled sem",
    "pooled se", "pooled sd", "mean", "means", "average", "avg", "overall mean", "overall means",
    "mean \u{00B1} sd", "mean\u{00B1}sd", "mean (sd)", "mean(sd)", "total", "sum", "p-value",
    "p value", "pvalues", "p-values", "sig", "significance", "cv", "rmse", "rse",
];
const AUXILIARY_TOKENS: &[&str] = &[
    "err", "error", "errors", "se", "sem", "sd", "std", "stdev", "stddev", "stderr", "uncert",
    "uncertainty", "uncertainties", "ci", "cv", "rmse", "rse", "time", "field", "wavelength",
    "wavenumber", "frequency", "voltage", "temp", "temperature", "pressure", "epoch", "frame",
    "cycle", "dose", "concentration", "bias", "energy", "binding", "loss", "angle", "theta",
    "degree", "degrees", "shift", "mass", "mz", "retention",
];

pub fn is_summary_label(text: &str) -> bool {
    let cleaned = text.trim().to_lowercase().split_whitespace().collect::<Vec<_>>().join(" ");
    if cleaned.is_empty() || cleaned.chars().count() > 40 {
        return false;
    }
    if SUMMARY_LABELS.contains(&cleaned.as_str()) {
        return true;
    }
    Regex::new(r"^(?i)(?:pooled\s+)?(?:s\.?e\.?m\.?|s\.?e\.?|s\.?d\.?)$|^(?i)(?:overall\s+)?means?(?:\s*(?:\u{00B1}|\+/-)\s*s\.?d\.?)?$")
        .map(|regex| regex.is_match(&cleaned)).unwrap_or(false)
}

pub fn is_summary_row(row: &[String]) -> bool {
    let number = Regex::new(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$").unwrap();
    row.iter().any(|cell| {
        let trimmed = cell.trim();
        !trimmed.is_empty() && !number.is_match(trimmed) && is_summary_label(cell)
    })
}

pub fn is_auxiliary_header(name: &str) -> bool {
    let tokens: Vec<String> = name.to_lowercase().split(|c: char| !c.is_ascii_alphanumeric())
        .filter(|token| !token.is_empty()).map(|token| token.to_string()).collect();
    tokens.iter().any(|token| AUXILIARY_TOKENS.contains(&token.as_str()))
}

fn is_index_header(name: &str) -> bool {
    Regex::new(r"(?i)^(?:#|id|index|rank|s\.?\s*no\.?|serial(?:\s*(?:no\.?|number))?|no\.)$")
        .map(|regex| regex.is_match(name.trim())).unwrap_or(false)
}

fn extract_numeric_column(rows: &[Vec<String>], col_index: usize) -> Vec<ParsedNumber> {
    let mut values = Vec::new();
    for row in rows {
        if is_summary_row(row) { continue; }
        if col_index >= row.len() { continue; }
        if let Some(parsed) = parse_exact_number(&row[col_index]) {
            values.push(parsed);
        }
    }
    values
}

fn numeric_equal(a: &ParsedNumber, b: &ParsedNumber) -> bool {
    let max_decimals = a.decimals.max(b.decimals);
    match (scaled_at(a, max_decimals), scaled_at(b, max_decimals)) {
        (Some(left), Some(right)) => left == right,
        _ => false,
    }
}

fn is_sequential_index(series: &[ParsedNumber]) -> bool {
    if series.len() < 3 || series.iter().any(|item| item.decimals != 0) {
        return false;
    }
    let first = series[0].scaled;
    if first != 0 && first != 1 { return false; }
    series.windows(2).all(|pair| pair[1].scaled == pair[0].scaled + 1)
}

fn is_constant(series: &[ParsedNumber]) -> bool {
    series.windows(2).all(|pair| numeric_equal(&pair[0], &pair[1]))
}

fn is_regular_grid(series: &[ParsedNumber]) -> bool {
    if series.len() < 8 { return false; }
    let values: Vec<f64> = series.iter().map(|item| item.to_f64()).collect();
    let first = values[1] - values[0];
    if first == 0.0 { return false; }
    let tolerance = 1e-9 * first.abs().max(1.0);
    (1..values.len() - 1).all(|index| ((values[index + 1] - values[index]) - first).abs() <= tolerance)
}

fn column_is_nontrivial(series: &[ParsedNumber]) -> bool {
    let mut distinct: Vec<&ParsedNumber> = Vec::new();
    for item in series {
        if !distinct.iter().any(|known| numeric_equal(known, item)) {
            distinct.push(item);
        }
    }
    if distinct.len() < 3 { return false; }
    let trivial = |value: &ParsedNumber, target: i128| -> bool {
        let Some(factor) = pow10(value.decimals) else { return false; };
        value.scaled == target * factor
    };
    !distinct.iter().all(|value| trivial(value, 0) || trivial(value, 1) || trivial(value, -1) || trivial(value, 100))
}

fn duplicate_proof(pattern: &str, n: usize, k_cells: i128, total_pairs: usize, log10_fp: f64,
                   a_vals: &[ParsedNumber], b_vals: &[ParsedNumber], extra: Option<(&str, Value)>) -> Value {
    let mut proof = json!({
        "pattern": pattern, "n": n, "k_cells": k_cells, "total_pairs": total_pairs,
        "log10_fp": (log10_fp * 1000.0).round() / 1000.0,
        "values_a": a_vals.iter().map(|v| v.raw.clone()).collect::<Vec<_>>(),
        "values_b": b_vals.iter().map(|v| v.raw.clone()).collect::<Vec<_>>(),
    });
    if let Some((key, value)) = extra {
        if let Some(object) = proof.as_object_mut() {
            object.insert(key.to_string(), value);
        }
    }
    proof
}

fn check_duplicate_pair(col_a: &[ParsedNumber], col_b: &[ParsedNumber], loc_a: &str, loc_b: &str,
                        total_pairs: usize, force_review: bool) -> Option<Finding> {
    let n = col_a.len().min(col_b.len());
    if n < 8 { return None; }
    let a_vals = &col_a[..n];
    let b_vals = &col_b[..n];
    if !column_is_nontrivial(a_vals) || !column_is_nontrivial(b_vals) { return None; }
    let max_d = a_vals.iter().chain(b_vals.iter()).map(|v| v.decimals).max().unwrap_or(0);
    let xa: Vec<i128> = a_vals.iter().map(|v| scaled_at(v, max_d).unwrap_or(0)).collect();
    let xb: Vec<i128> = b_vals.iter().map(|v| scaled_at(v, max_d).unwrap_or(0)).collect();
    let span = |values: &[i128]| values.iter().max().unwrap_or(&0) - values.iter().min().unwrap_or(&0) + 1;
    let k_cells = span(&xa).max(span(&xb));
    if k_cells < 10 { return None; }
    let log_pairs = (total_pairs.max(1) as f64).log10();
    let log_cells = (k_cells as f64).log10();
    let location = format!("{loc_a} <-> {loc_b}");
    if xa == xb {
        let log10_fp = log_pairs - n as f64 * log_cells;
        let tier = if log10_fp <= -9.0 && !force_review { VERIFIED_ANOMALY } else { NEEDS_HUMAN_REVIEW };
        let mut finding = Finding::new("DUPLICATE_BLOCK", "DUP_IDENTICAL", tier,
            format!("Columns {loc_a} and {loc_b} contain {n} identical numeric values (log10_fp={log10_fp:.1})."),
            &location);
        finding.log10_fp = Some((log10_fp * 1000.0).round() / 1000.0);
        finding.reported_values = a_vals.iter().take(6).map(|v| v.raw.clone()).collect();
        finding.proof = duplicate_proof("IDENT", n, k_cells, total_pairs, log10_fp, a_vals, b_vals, None);
        finding.public_eligible = tier == VERIFIED_ANOMALY;
        return Some(finding);
    }
    let offset = xb[0] - xa[0];
    if offset != 0 && (1..n).all(|index| xb[index] - xa[index] == offset) {
        let log10_fp = log_pairs - (n as f64 - 1.0) * log_cells;
        let tier = if log10_fp <= -9.0 && !force_review { VERIFIED_ANOMALY } else { NEEDS_HUMAN_REVIEW };
        let offset_val = format_scaled(offset, max_d);
        let mut finding = Finding::new("DUPLICATE_BLOCK", "DUP_OFFSET", tier,
            format!("Column {loc_b} equals {loc_a} + {offset_val} across {n} values (log10_fp={log10_fp:.1})."),
            &location);
        finding.log10_fp = Some((log10_fp * 1000.0).round() / 1000.0);
        finding.reported_values = b_vals.iter().take(6).map(|v| v.raw.clone()).collect();
        finding.proof = duplicate_proof("OFFSET", n, k_cells, total_pairs, log10_fp, a_vals, b_vals,
            Some(("offset", json!(offset_val))));
        finding.public_eligible = tier == VERIFIED_ANOMALY;
        return Some(finding);
    }
    if n >= 12 {
        let distinct: Vec<i128> = xa.iter().copied().fold(Vec::new(), |mut acc, value| {
            if !acc.contains(&value) { acc.push(value); }
            acc
        });
        if distinct.len() >= 4 {
            let first_diff = (1..n).find(|index| xa[*index] != xa[0]);
            if let Some(first_diff) = first_diff {
                let quick_slope = (xb[first_diff] - xb[0]) as f64 / (xa[first_diff] - xa[0]) as f64;
                let quick_intercept = xb[0] as f64 - quick_slope * xa[0] as f64;
                let mut quick_ok = quick_slope.abs() > 1e-9;
                if quick_ok {
                    let mut checked = 0;
                    for index in 0..n {
                        if xa[index] == xa[0] { continue; }
                        if (quick_slope * xa[index] as f64 + quick_intercept - xb[index] as f64).abs() > 1.0 {
                            quick_ok = false;
                            break;
                        }
                        checked += 1;
                        if checked >= 6 { break; }
                    }
                }
                if quick_ok {
                    let mean_a = xa.iter().sum::<i128>() as f64 / n as f64;
                    let mean_b = xb.iter().sum::<i128>() as f64 / n as f64;
                    let var_a: f64 = xa.iter().map(|v| (*v as f64 - mean_a).powi(2)).sum();
                    if var_a > 0.0 {
                        let cov: f64 = xa.iter().zip(xb.iter())
                            .map(|(x, y)| (*x as f64 - mean_a) * (*y as f64 - mean_b)).sum();
                        let slope = cov / var_a;
                        let intercept = mean_b - slope * mean_a;
                        if slope.abs() > 1e-9 && (0..n).all(|index|
                            (slope * xa[index] as f64 + intercept - xb[index] as f64).abs() <= 0.5 + 1e-6) {
                            let log10_fp = log_pairs - (n as f64 - 2.0) * log_cells;
                            let tier = if log10_fp <= -9.0 && !force_review { VERIFIED_ANOMALY } else { NEEDS_HUMAN_REVIEW };
                            let slope_text = crate::series::format_g(slope, 6);
                            let mut finding = Finding::new("DUPLICATE_BLOCK", "DUP_AFFINE", tier,
                                format!("Column {loc_b} is an exact affine transform of {loc_a} (a={slope_text}) across {n} values (log10_fp={log10_fp:.1})."),
                                &location);
                            finding.log10_fp = Some((log10_fp * 1000.0).round() / 1000.0);
                            finding.reported_values = b_vals.iter().take(6).map(|v| v.raw.clone()).collect();
                            let mut proof = duplicate_proof("AFFINE", n, k_cells, total_pairs, log10_fp, a_vals, b_vals,
                                Some(("slope", json!(slope))));
                            if let Some(object) = proof.as_object_mut() {
                                object.insert("intercept_scaled".to_string(), json!(intercept));
                            }
                            finding.proof = proof;
                            finding.public_eligible = tier == VERIFIED_ANOMALY;
                            return Some(finding);
                        }
                    }
                }
            }
        }
    }
    None
}

/// Compare all numeric columns within and across tables for copy-paste blocks.
pub fn detect_duplicate_blocks(tables: &[Value]) -> Result<Vec<Finding>> {
    struct Table { table_id: String, source_file: String, headers: Vec<String>, rows: Vec<Vec<String>>,
        sheet_name: String, multi_block: bool }
    let mut parsed_tables = Vec::new();
    for table in tables {
        let string = |key: &str| table.get(key).and_then(Value::as_str).unwrap_or("").to_string();
        let headers: Vec<String> = table.get("headers").and_then(Value::as_array)
            .map(|items| items.iter().map(|v| v.as_str().unwrap_or("").to_string()).collect())
            .unwrap_or_default();
        let rows: Vec<Vec<String>> = table.get("rows").and_then(Value::as_array)
            .map(|rows| rows.iter().map(|row| row.as_array().map(|cells| cells.iter()
                .map(|cell| cell.as_str().unwrap_or("").to_string()).collect()).unwrap_or_default()).collect())
            .unwrap_or_default();
        parsed_tables.push(Table {
            table_id: string("table_id"), source_file: string("source_file").to_lowercase(),
            headers, rows, sheet_name: string("sheet_name"),
            multi_block: table.get("multi_block").and_then(Value::as_bool).unwrap_or(false),
        });
    }
    let mut columns: Vec<(String, String, String, String, Vec<ParsedNumber>)> = Vec::new();
    for table in &parsed_tables {
        if table.multi_block { continue; }
        let num_cols = table.rows.iter().map(Vec::len).max().unwrap_or(0);
        for col_index in 0..num_cols {
            let col_name = table.headers.get(col_index).cloned().unwrap_or_else(|| format!("col_{col_index}"));
            if is_summary_label(&col_name) || is_index_header(&col_name) || is_auxiliary_header(&col_name) {
                continue;
            }
            let series = extract_numeric_column(&table.rows, col_index);
            if series.len() < 8 || is_sequential_index(&series) || is_constant(&series) || is_regular_grid(&series) {
                continue;
            }
            columns.push((format!("{}:{col_name}", table.table_id), table.table_id.clone(),
                table.source_file.clone(), table.sheet_name.clone(), series));
        }
    }
    let total_pairs = columns.len() * columns.len().saturating_sub(1) / 2;
    let mut findings = Vec::new();
    for i in 0..columns.len() {
        for j in (i + 1)..columns.len() {
            let (loc_a, table_a, file_a, sheet_a, series_a) = &columns[i];
            let (loc_b, table_b, file_b, sheet_b, series_b) = &columns[j];
            let same_workbook_sheet = !sheet_a.is_empty() && file_a == file_b && sheet_a == sheet_b;
            if table_a != table_b && (file_a.ends_with(".xlsx") || file_b.ends_with(".xlsx")) && !same_workbook_sheet {
                continue;
            }
            if let Some(hit) = check_duplicate_pair(series_a, series_b, loc_a, loc_b,
                total_pairs.max(1), table_a != table_b) {
                findings.push(hit);
            }
        }
    }
    Ok(findings)
}

/// Convenience wrapper used by the `audit.*` capabilities.
pub fn require_string(input: &Value, keys: &[&str], capability: &str) -> Result<String> {
    for key in keys {
        if let Some(value) = input.get(*key) {
            if let Some(text) = value.as_str() {
                if !text.trim().is_empty() { return Ok(text.to_string()); }
            }
            if let Some(number) = value.as_f64() {
                return Ok(number.to_string());
            }
        }
    }
    let names = keys.iter().map(|key| format!("`{key}`")).collect::<Vec<_>>().join(" or ");
    Err(invalid(format!("{capability} needs a non-empty {names} input")))
}
