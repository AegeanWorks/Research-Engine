//! Numeric series summaries, histograms, box plots and terminal charts.
//!
//! Restores numeric series/charting support that was dropped in the full-Rust
//! rewrite (ADR-064); ported back under ADR-136.

use serde_json::{json, Map, Value};

use crate::error::{EngineError, Result};

const UNICODE_LEVELS: [char; 8] = ['\u{2581}', '\u{2582}', '\u{2583}', '\u{2584}', '\u{2585}', '\u{2586}', '\u{2587}', '\u{2588}'];
const ASCII_LEVELS: [char; 8] = ['_', '.', '-', '=', '+', '*', '#', '@'];
const UNICODE_BLOCK: char = '\u{2588}';
const UNICODE_AXIS: char = '\u{2502}';
const ASCII_BLOCK: char = '#';
const ASCII_AXIS: char = '|';

fn invalid(message: String) -> EngineError {
    EngineError::new(message.clone(), "numeric series inputs must be finite numbers or parseable text.", "fix the input value and retry; see `series.*` in rust/README.md.")
}

fn is_separator(c: char) -> bool {
    c == ',' || c.is_whitespace()
}

fn parse_token(token: &str) -> Result<f64> {
    let value: f64 = token.parse().map_err(|_| invalid(format!("'{token}' is not a number.")))?;
    if !value.is_finite() {
        return Err(invalid(format!("'{token}' is not a finite number.")));
    }
    Ok(value)
}

/// Every finite number in text chunks, in order.
///
/// With a 1-indexed `field`, each non-empty line is split by `delimiter`
/// (whitespace/commas when absent) and that column is parsed. With only a
/// delimiter, chunks are split by it. With neither, whitespace and commas
/// separate numbers.
pub fn parse_numbers(chunks: &[String], field: Option<usize>, delimiter: Option<&str>) -> Result<Vec<f64>> {
    if let Some(field) = field {
        if field < 1 {
            return Err(invalid("field must be 1 or greater.".to_string()));
        }
        if let Some(delimiter) = delimiter {
            if delimiter.is_empty() {
                return Err(invalid("delimiter cannot be empty.".to_string()));
            }
        }
        let mut values = Vec::new();
        for chunk in chunks {
            for raw_line in chunk.lines() {
                let line = raw_line.trim();
                if line.is_empty() { continue; }
                let parts: Vec<&str> = match delimiter {
                    Some(delimiter) => line.split(delimiter).collect(),
                    None => line.split(is_separator).filter(|part| !part.is_empty()).collect(),
                };
                if parts.len() < field {
                    return Err(invalid(format!("line has fewer than {field} columns: '{}'.", raw_line.trim())));
                }
                let token = parts[field - 1].trim();
                if token.is_empty() {
                    return Err(invalid(format!("field {field} is empty in line: '{}'.", raw_line.trim())));
                }
                values.push(parse_token(token)?);
            }
        }
        if values.is_empty() { return Err(invalid("no numbers were provided.".to_string())); }
        return Ok(values);
    }
    if let Some(delimiter) = delimiter {
        if delimiter.is_empty() {
            return Err(invalid("delimiter cannot be empty.".to_string()));
        }
        let mut values = Vec::new();
        for chunk in chunks {
            for raw in chunk.split(delimiter) {
                let token = raw.trim();
                if token.is_empty() { continue; }
                values.push(parse_token(token)?);
            }
        }
        if values.is_empty() { return Err(invalid("no numbers were provided.".to_string())); }
        return Ok(values);
    }
    let mut values = Vec::new();
    for chunk in chunks {
        for token in chunk.trim().split(is_separator) {
            if token.is_empty() { continue; }
            values.push(parse_token(token)?);
        }
    }
    if values.is_empty() { return Err(invalid("no numbers were provided.".to_string())); }
    Ok(values)
}

fn sorted(values: &[f64]) -> Vec<f64> {
    let mut ordered = values.to_vec();
    ordered.sort_by(|a, b| a.partial_cmp(b).unwrap_or(std::cmp::Ordering::Equal));
    ordered
}

/// The nearest-rank percentile: the ceil(fraction * n)-th smallest value.
pub fn percentile(values: &[f64], fraction: f64) -> Result<f64> {
    if values.is_empty() {
        return Err(invalid("percentile needs at least one value.".to_string()));
    }
    if !(fraction > 0.0 && fraction <= 1.0) {
        return Err(invalid("fraction must be in (0, 1].".to_string()));
    }
    let rank = ((fraction * values.len() as f64).ceil() as usize).max(1);
    Ok(sorted(values)[rank - 1])
}

fn neumaier_sum(values: impl Iterator<Item = f64>) -> f64 {
    let mut sum = 0.0;
    let mut compensation = 0.0;
    for value in values {
        let next = sum + value;
        if sum.abs() >= value.abs() {
            compensation += (sum - next) + value;
        } else {
            compensation += (value - next) + sum;
        }
        sum = next;
    }
    sum + compensation
}

fn median_of(ordered: &[f64]) -> f64 {
    let count = ordered.len();
    if count % 2 == 1 {
        ordered[count / 2]
    } else {
        ordered[count / 2 - 1] / 2.0 + ordered[count / 2] / 2.0
    }
}

/// A series' count, extrema, centre and spread, with a stable JSON shape.
#[derive(Debug)]
pub struct Summary {
    pub count: usize,
    pub total: f64,
    pub minimum: f64,
    pub maximum: f64,
    pub mean: f64,
    pub median: f64,
    pub p90: f64,
    pub stdev: f64,
    pub custom_percentiles: Option<Vec<(String, f64)>>,
}

impl Summary {
    pub fn as_dict(&self) -> Value {
        let mut base = Map::new();
        base.insert("count".to_string(), json!(self.count));
        base.insert("sum".to_string(), json!(self.total));
        base.insert("min".to_string(), json!(self.minimum));
        base.insert("max".to_string(), json!(self.maximum));
        base.insert("mean".to_string(), json!(self.mean));
        base.insert("median".to_string(), json!(self.median));
        base.insert("p90".to_string(), json!(self.p90));
        base.insert("stdev".to_string(), json!(self.stdev));
        if let Some(percentiles) = &self.custom_percentiles {
            let mut map = Map::new();
            for (key, value) in percentiles { map.insert(key.clone(), json!(value)); }
            base.insert("percentiles".to_string(), Value::Object(map));
        }
        Value::Object(base)
    }
}

/// The summary of a non-empty finite series.
///
/// The median averages the middle pair for an even count, p90 is nearest-rank
/// and the standard deviation is the population form (dividing by n).
pub fn summarize(values: &[f64], percentiles: Option<&[f64]>) -> Result<Summary> {
    if values.is_empty() { return Err(invalid("cannot summarize an empty series.".to_string())); }
    if values.iter().any(|v| !v.is_finite()) {
        return Err(invalid("cannot summarize a series with a non-finite value.".to_string()));
    }
    let ordered = sorted(values);
    let count = values.len();
    let total = neumaier_sum(values.iter().copied());
    if !total.is_finite() {
        return Err(invalid("the sum exceeds the floating-point range.".to_string()));
    }
    let mean = total / count as f64;
    let median = median_of(&ordered);
    let scale = values.iter().map(|v| v.abs()).fold(0.0_f64, f64::max);
    let stdev = if scale == 0.0 {
        0.0
    } else {
        let normalized_mean = neumaier_sum(values.iter().map(|v| v / scale)) / count as f64;
        let variance = values.iter().map(|v| {
            let d = v / scale - normalized_mean;
            d * d
        }).sum::<f64>() / count as f64;
        scale.min(variance.sqrt() * scale)
    };
    let mut custom = None;
    if let Some(requested) = percentiles {
        if !requested.is_empty() {
            let mut entries = Vec::new();
            let mut sorted_requested = requested.to_vec();
            sorted_requested.sort_by(|a, b| a.partial_cmp(b).unwrap_or(std::cmp::Ordering::Equal));
            for p in sorted_requested {
                if !(p > 0.0 && p <= 100.0) {
                    return Err(invalid(format!("percentile must be in (0, 100], got {p}.")));
                }
                let key = if p.fract() == 0.0 { format!("{}", p as i64) } else { format_g(p, 6) };
                let value = percentile(values, p / 100.0)?;
                if let Some(existing) = entries.iter_mut().find(|(k, _)| k == &key) {
                    existing.1 = value;
                } else {
                    entries.push((key, value));
                }
            }
            custom = Some(entries);
        }
    }
    Ok(Summary {
        count,
        total,
        minimum: ordered[0],
        maximum: ordered[count - 1],
        mean,
        median,
        p90: percentile(values, 0.9)?,
        stdev,
        custom_percentiles: custom,
    })
}

/// Equal-width bins over [min, max], right-open except the last, which is closed.
#[derive(Debug)]
pub struct Histogram {
    pub edges: Vec<f64>,
    pub counts: Vec<usize>,
}

pub fn build_histogram(values: &[f64], bins: usize) -> Result<Histogram> {
    if values.is_empty() { return Err(invalid("cannot bin an empty series.".to_string())); }
    if !(1..=100).contains(&bins) {
        return Err(invalid("bins must be between 1 and 100.".to_string()));
    }
    if values.iter().any(|v| !v.is_finite()) {
        return Err(invalid("cannot bin a series with a non-finite value.".to_string()));
    }
    let low = values.iter().cloned().fold(f64::INFINITY, f64::min);
    let high = values.iter().cloned().fold(f64::NEG_INFINITY, f64::max);
    if low == high {
        return Ok(Histogram { edges: vec![low, high], counts: vec![values.len()] });
    }
    let edges: Vec<f64> = (0..=bins).map(|index| {
        let t = index as f64 / bins as f64;
        neumaier_sum([low * (1.0 - t), high * t].into_iter())
    }).collect();
    let mut counts = vec![0usize; bins];
    for value in values {
        let upper = edges.partition_point(|edge| *edge <= *value) as isize - 1;
        let index = upper.clamp(0, bins as isize - 1) as usize;
        counts[index] += 1;
    }
    Ok(Histogram { edges, counts })
}

/// The 5-number summary: minimum, lower quartile, median, upper quartile, maximum.
#[derive(Debug)]
pub struct BoxPlot {
    pub minimum: f64,
    pub q1: f64,
    pub median: f64,
    pub q3: f64,
    pub maximum: f64,
}

pub fn build_boxplot(values: &[f64]) -> Result<BoxPlot> {
    if values.is_empty() { return Err(invalid("cannot build a box plot of an empty series.".to_string())); }
    if values.iter().any(|v| !v.is_finite()) {
        return Err(invalid("cannot build a box plot of a series with a non-finite value.".to_string()));
    }
    let ordered = sorted(values);
    let count = values.len();
    Ok(BoxPlot {
        minimum: ordered[0],
        q1: percentile(values, 0.25)?,
        median: median_of(&ordered),
        q3: percentile(values, 0.75)?,
        maximum: ordered[count - 1],
    })
}

/// Format a finite value with Python-like `.<precision>g` (compact, trailing zeros stripped).
pub fn format_g(value: f64, precision: usize) -> String {
    if value == 0.0 { return "0".to_string(); }
    let precision = precision.max(1);
    let scientific = format!("{:.*e}", precision - 1, value);
    let (mantissa, exponent_text) = scientific.split_once('e').unwrap_or((&scientific, "0"));
    let exponent: i32 = exponent_text.parse().unwrap_or(0);
    if exponent >= -4 && exponent < precision as i32 {
        let decimals = (precision as i32 - 1 - exponent).max(0) as usize;
        let fixed = format!("{:.*}", decimals, value);
        trim_decimal(&fixed)
    } else {
        let mantissa = trim_decimal(mantissa);
        let sign = if exponent < 0 { '-' } else { '+' };
        format!("{mantissa}e{sign}{:02}", exponent.abs())
    }
}

fn trim_decimal(text: &str) -> String {
    if !text.contains('.') { return text.to_string(); }
    let trimmed = text.trim_end_matches('0').trim_end_matches('.');
    if trimmed.is_empty() || trimmed == "-" { "0".to_string() } else { trimmed.to_string() }
}

/// A compact human label for one value, with negative zero folded to zero.
pub fn format_number(value: f64) -> String {
    if value == 0.0 { "0".to_string() } else { format_g(value, 6) }
}

fn edge_texts(low: f64, high: f64) -> (String, String) {
    let mut left = String::new();
    let mut right = String::new();
    for digits in [6usize, 9, 12, 15, 17] {
        if digits == 6 {
            left = format_number(low);
            right = format_number(high);
        } else {
            left = format_g(low, digits);
            right = format_g(high, digits);
        }
        if left != right { break; }
    }
    (left, right)
}

/// `values` unchanged when it already fits, else `width` bucket averages.
pub fn resample(values: &[f64], width: usize) -> Result<Vec<f64>> {
    if width < 1 { return Err(invalid("width must be at least 1.".to_string())); }
    if values.len() <= width { return Ok(values.to_vec()); }
    let count = values.len();
    let mut sampled = Vec::with_capacity(width);
    for index in 0..width {
        let start = index * count / width;
        let end = (start + 1).max((index + 1) * count / width);
        let bucket = &values[start..end];
        sampled.push(neumaier_sum(bucket.iter().map(|v| v / bucket.len() as f64)));
    }
    Ok(sampled)
}

fn ratio(value: f64, low: f64, high: f64) -> f64 {
    if high == low { return 0.5; }
    let span = high - low;
    if span.is_finite() {
        (value - low) / span
    } else {
        let scale = low.abs().max(high.abs());
        ((value / scale) - (low / scale)) / ((high / scale) - (low / scale))
    }
}

fn half_up(value: f64) -> usize {
    (value + 0.5).floor().max(0.0) as usize
}

fn level(value: f64, low: f64, high: f64, levels: usize) -> usize {
    if high == low { return levels / 2; }
    let scaled = ratio(value, low, high) * (levels - 1) as f64;
    half_up(scaled).min(levels - 1)
}

/// One character per value, resampled to `width`; eight levels from lowest to highest.
pub fn sparkline(values: &[f64], width: usize, ascii_only: bool) -> Result<String> {
    if values.is_empty() { return Err(invalid("sparkline needs at least one value.".to_string())); }
    let levels = if ascii_only { &ASCII_LEVELS } else { &UNICODE_LEVELS };
    let sampled = resample(values, width)?;
    let low = sampled.iter().cloned().fold(f64::INFINITY, f64::min);
    let high = sampled.iter().cloned().fold(f64::NEG_INFINITY, f64::max);
    Ok(sampled.iter().map(|v| levels[level(*v, low, high, levels.len())]).collect())
}

fn position(value: f64, low: f64, high: f64, width: usize) -> usize {
    if high == low { return width / 2; }
    let scaled = ratio(value, low, high) * (width - 1) as f64;
    half_up(scaled).min(width - 1)
}

fn bar_row(value: f64, low: f64, high: f64, width: usize, zero: usize, block: char, axis: char) -> String {
    let mut cells = vec![' '; width];
    if value > 0.0 {
        let start = zero;
        let end = (width - 1).min((zero + 1).max(position(value, low, high, width)));
        for cell in cells.iter_mut().take(end + 1).skip(start) { *cell = block; }
    } else if value < 0.0 {
        let end = zero;
        let start = 0.max((zero.saturating_sub(1)).min(position(value, low, high, width)));
        for cell in cells.iter_mut().take(end + 1).skip(start) { *cell = block; }
    }
    cells[zero] = axis;
    cells.into_iter().collect::<String>().trim_end().to_string()
}

/// One labelled row per value, bars growing from a shared zero axis.
pub fn bar_chart(values: &[f64], width: usize, ascii_only: bool) -> Result<String> {
    if values.is_empty() { return Err(invalid("bar_chart needs at least one value.".to_string())); }
    if width < 2 { return Err(invalid("bar_chart needs a width of at least 2.".to_string())); }
    let low = values.iter().cloned().fold(0.0_f64, f64::min);
    let high = values.iter().cloned().fold(0.0_f64, f64::max);
    let zero = position(0.0, low, high, width);
    let block = if ascii_only { ASCII_BLOCK } else { UNICODE_BLOCK };
    let axis = if ascii_only { ASCII_AXIS } else { UNICODE_AXIS };
    let labels: Vec<String> = values.iter().map(|v| format_number(*v)).collect();
    let label_width = labels.iter().map(|label| label.chars().count()).max().unwrap_or(0);
    let rows: Vec<String> = values.iter().zip(labels.iter())
        .map(|(value, label)| format!("{:>width$}  {}", label, bar_row(*value, low, high, width, zero, block, axis), width = label_width))
        .collect();
    Ok(rows.join("\n"))
}

/// The human statistics block, one aligned `name  value` line per measurement.
pub fn stats_table(summary: &Summary) -> String {
    let mut rows: Vec<(String, String)> = vec![
        ("count".to_string(), summary.count.to_string()),
        ("sum".to_string(), format_number(summary.total)),
        ("min".to_string(), format_number(summary.minimum)),
        ("max".to_string(), format_number(summary.maximum)),
        ("mean".to_string(), format_number(summary.mean)),
        ("median".to_string(), format_number(summary.median)),
    ];
    match &summary.custom_percentiles {
        Some(percentiles) if !percentiles.is_empty() => {
            for (key, value) in percentiles {
                let label = if key.starts_with('p') { key.clone() } else { format!("p{key}") };
                rows.push((label, format_number(*value)));
            }
        }
        _ => rows.push(("p90".to_string(), format_number(summary.p90))),
    }
    rows.push(("stdev".to_string(), format_number(summary.stdev)));
    let label_width = rows.iter().map(|(label, _)| label.len()).max().unwrap_or(0);
    rows.iter().map(|(label, text)| format!("{label:<label_width$}  {text}")).collect::<Vec<_>>().join("\n")
}

/// One row per bin: a right-open range label, a scaled bar and the count.
pub fn render_histogram(histogram: &Histogram, width: usize, ascii_only: bool) -> Result<String> {
    if histogram.counts.is_empty() { return Err(invalid("render_histogram needs at least one bin.".to_string())); }
    if width < 2 { return Err(invalid("render_histogram needs a width of at least 2.".to_string())); }
    let block = if ascii_only { ASCII_BLOCK } else { UNICODE_BLOCK };
    let flat = histogram.counts.len() == 1 && histogram.edges[0] == histogram.edges[histogram.edges.len() - 1];
    let labels: Vec<String> = if flat {
        vec![format!("[{}]", format_number(histogram.edges[0]))]
    } else {
        let last = histogram.counts.len() - 1;
        (0..histogram.counts.len()).map(|index| {
            let low = histogram.edges[index];
            let high = histogram.edges[index + 1];
            let closing = if index == last { "]" } else { ")" };
            let (low_text, high_text) = edge_texts(low, high);
            format!("[{low_text}, {high_text}{closing}")
        }).collect()
    };
    let label_width = labels.iter().map(|label| label.chars().count()).max().unwrap_or(0);
    let max_count = histogram.counts.iter().copied().max().unwrap_or(0);
    let count_width = max_count.to_string().len();
    let rows: Vec<String> = labels.iter().zip(histogram.counts.iter()).map(|(label, count)| {
        let mut length = if max_count == 0 { 0 } else { half_up(*count as f64 / max_count as f64 * width as f64) };
        if *count > 0 { length = length.max(1); }
        let bar = format!("{}{}", block.to_string().repeat(length), " ".repeat(width - length));
        format!("{label:>label_width$}  {bar}  {count:>count_width$}")
    }).collect();
    Ok(rows.join("\n"))
}

/// Render a horizontal 5-number box plot and its summary row.
pub fn render_box(boxplot: &BoxPlot, width: usize, ascii_only: bool) -> Result<String> {
    if width < 5 { return Err(invalid("render_box needs a width of at least 5.".to_string())); }
    if boxplot.minimum == boxplot.maximum {
        let ruler = format!("[{}]", format_number(boxplot.minimum));
        let summary_line = format!("min: {}  max: {}", format_number(boxplot.minimum), format_number(boxplot.maximum));
        return Ok(format!("{ruler}\n{summary_line}"));
    }
    let whisker_left = if ascii_only { '|' } else { '\u{251c}' };
    let whisker_right = if ascii_only { '|' } else { '\u{2524}' };
    let whisker_line = if ascii_only { '-' } else { '\u{2500}' };
    let box_fill = if ascii_only { '=' } else { '\u{2550}' };
    let median_char = if ascii_only { '|' } else { '\u{2502}' };
    let low = boxplot.minimum;
    let high = boxplot.maximum;
    let pos_min = position(low, low, high, width);
    let mut pos_q1 = position(boxplot.q1, low, high, width);
    let pos_med = position(boxplot.median, low, high, width);
    let mut pos_q3 = position(boxplot.q3, low, high, width);
    let pos_max = position(high, low, high, width);
    if pos_med == pos_q1 && pos_q1 > pos_min { pos_q1 -= 1; }
    if pos_med == pos_q3 && pos_q3 < pos_max { pos_q3 += 1; }
    if pos_q3 == pos_q1 {
        if pos_q3 < pos_max { pos_q3 += 1; } else if pos_q1 > pos_min { pos_q1 -= 1; }
    }
    let mut cells = vec![' '; width];
    for idx in pos_min..pos_q1 { cells[idx] = whisker_line; }
    for idx in (pos_q3 + 1)..=pos_max { cells[idx] = whisker_line; }
    cells[pos_min] = whisker_left;
    cells[pos_max] = whisker_right;
    for idx in pos_q1..=pos_q3 { cells[idx] = box_fill; }
    cells[pos_med] = median_char;
    cells[pos_q1] = '[';
    cells[pos_q3] = ']';
    let ruler: String = cells.into_iter().collect();
    let summary_line = format!(
        "min: {}  q1: {}  med: {}  q3: {}  max: {}",
        format_number(boxplot.minimum), format_number(boxplot.q1),
        format_number(boxplot.median), format_number(boxplot.q3),
        format_number(boxplot.maximum));
    Ok(format!("{ruler}\n{summary_line}"))
}
