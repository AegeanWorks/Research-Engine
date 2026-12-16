//! Workspace provenance: the exact code and input identity each run is bound to.
//!
//! Length-prefixed `(name, kind, content)` hashing mirrors the original
//! `engine/provenance.py` algorithm. The engine code digest is computed over
//! `rust/src/**/*.rs` plus `Cargo.toml`/`Cargo.lock` at compile time by
//! `build.rs`, so every run binds to the compiled binary actually executing it
//! rather than a compile-time source path on disk.

use std::path::{Path, PathBuf};
use std::process::Command;

use sha2::{Digest, Sha256};

use crate::error::{EngineError, Result};

const KIND_FILE: &[u8] = b"file";
const KIND_DIR: &[u8] = b"dir";
const KIND_MISSING: &[u8] = b"missing";

pub fn project_root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent()
        .expect("rust crate lives inside the project")
        .to_path_buf()
}

fn digest_entries(entries: &[(String, &[u8], Vec<u8>)]) -> String {
    let mut hasher = Sha256::new();
    for (name, kind, content) in entries {
        let encoded = name.as_bytes();
        hasher.update((encoded.len() as u64).to_be_bytes());
        hasher.update(encoded);
        hasher.update([kind.len() as u8]);
        hasher.update(kind);
        hasher.update((content.len() as u64).to_be_bytes());
        hasher.update(content);
    }
    format!("{:x}", hasher.finalize())
}

include!(concat!(env!("OUT_DIR"), "/code_provenance.rs"));

/// Return the compile-time engine source digest embedded by `build.rs`.
///
/// Computing the digest at build time binds runs to the compiled engine
/// binary rather than a source checkout at a baked-in filesystem path, so
/// installed binaries work without the source tree and uncompiled source
/// edits cannot falsely retire valid evidence.
pub fn code_sha256() -> Result<(String, usize)> {
    Ok((BUILD_CODE_SHA256.to_string(), BUILD_CODE_FILES))
}

fn directory_error(raw: &str) -> EngineError {
    EngineError::new(
        format!("declared input is a directory: {raw}"),
        "a directory has no stable content, so binding it would hash nothing.",
        "declare each file the test reads with its own --input.",
    )
}

/// Convert a filesystem path to a canonical UTF-8 string without lossy
/// replacement, so the stored path round-trips to the exact file validated.
pub fn display_path(path: &Path) -> Result<String> {
    let name = path.to_str().ok_or_else(|| EngineError::new(
        format!("path is not valid UTF-8: {}", path.display()),
        "stored paths must round-trip losslessly so hashing and execution target the same location.",
        "move or symlink the file under a UTF-8 path.",
    ))?;
    Ok(if cfg!(windows) { name.replace('\\', "/") } else { name.to_string() })
}

/// Canonicalise `--input` declarations when a test is created or amended.
///
/// A relative path is resolved against `base`, the directory the test command
/// runs in, and stored as an absolute path, so the fingerprint hashes the same
/// file the command reads. A declaration that does not name an existing file
/// is refused: a missing file hashes to a constant, so a later edit to the
/// file the command actually reads would never retire the evidence.
pub fn declare_inputs(declarations: &[String], base: &Path) -> Result<Vec<String>> {
    let mut names: Vec<String> = Vec::new();
    for raw in declarations {
        let raw = raw.trim();
        if raw.is_empty() { continue; }
        let joined = if Path::new(raw).is_absolute() { PathBuf::from(raw) } else { base.join(raw) };
        let path = std::path::absolute(&joined).unwrap_or(joined);
        if path.is_dir() {
            return Err(directory_error(raw));
        }
        if !path.is_file() {
            return Err(EngineError::new(
                format!("declared input not found: {raw} (resolved to {})", path.display()),
                "a missing input hashes to a constant, so the test would never notice the file it reads changing.",
                "run `test add` or `test amend` from the directory the command runs in, or pass an absolute path; globs are not expanded.",
            ));
        }
        names.push(display_path(&path)?);
    }
    names.sort();
    names.dedup();
    Ok(names)
}

/// Resolve stored declarations for hashing or audit. Absolute names are used
/// as they are; relative names (tests recorded before `declare_inputs`) keep
/// their original project-root resolution so existing run bindings stay valid.
pub fn resolve_inputs(declarations: &[String]) -> Result<Vec<String>> {
    let root = project_root();
    let mut names: Vec<String> = Vec::new();
    for raw in declarations {
        let raw = raw.trim();
        if raw.is_empty() { continue; }
        let path = if Path::new(raw).is_absolute() {
            PathBuf::from(raw)
        } else {
            root.join(raw)
        };
        let name = if path.exists() {
            path.strip_prefix(&root).map(|p| p.to_string_lossy().replace('\\', "/"))
                .unwrap_or_else(|_| raw.to_string())
        } else {
            raw.to_string()
        };
        names.push(name);
    }
    names.sort();
    names.dedup();
    Ok(names)
}

pub fn inputs_sha256(declarations: &[String]) -> Result<(String, usize)> {
    let root = project_root();
    let mut entries: Vec<(String, &[u8], Vec<u8>)> = Vec::new();
    for name in resolve_inputs(declarations)? {
        let path = if Path::new(&name).is_absolute() { PathBuf::from(&name) } else { root.join(&name) };
        if path.is_file() {
            entries.push((name, KIND_FILE, std::fs::read(&path)?));
        } else if path.is_dir() {
            // A declared file replaced by a directory must retire evidence
            // rather than aborting `check` before other findings are reported.
            entries.push((name, KIND_DIR, Vec::new()));
        } else {
            entries.push((name, KIND_MISSING, Vec::new()));
        }
    }
    let count = entries.len();
    Ok((digest_entries(&entries), count))
}

#[derive(Debug, Clone)]
pub struct Fingerprint {
    pub code_sha256: String,
    pub inputs_sha256: String,
    pub code_files: usize,
    pub input_files: usize,
}

pub fn fingerprint(inputs: &[String]) -> Result<Fingerprint> {
    let (code, code_files) = code_sha256()?;
    let (input, input_files) = inputs_sha256(inputs)?;
    Ok(Fingerprint { code_sha256: code, inputs_sha256: input, code_files, input_files })
}

/// Diagnostic provenance block behind `research-engine inventory`.
/// Python-only fields (`python`, `platform`) are omitted: there is no Python runtime.
pub fn block(inputs: &[String]) -> Result<serde_json::Value> {
    let fp = fingerprint(inputs)?;
    let (commit, dirty) = git_state();
    Ok(serde_json::json!({
        "code_sha256": fp.code_sha256,
        "inputs_sha256": fp.inputs_sha256,
        "code_files": fp.code_files,
        "input_files": fp.input_files,
        "git_commit": commit,
        "git_dirty": dirty,
        "engine": env!("CARGO_PKG_VERSION"),
    }))
}

pub fn git_state() -> (String, bool) {
    let root = project_root();
    let commit = Command::new("git").args(["rev-parse", "HEAD"]).current_dir(&root).output()
        .ok().filter(|o| o.status.success())
        .and_then(|o| String::from_utf8(o.stdout).ok())
        .map(|s| s.trim().to_string()).filter(|s| !s.is_empty()).unwrap_or_else(|| "no-git".to_string());
    let status = Command::new("git").args(["status", "--porcelain"]).current_dir(&root).output()
        .ok().filter(|o| o.status.success())
        .and_then(|o| String::from_utf8(o.stdout).ok())
        .map(|s| !s.trim().is_empty()).unwrap_or(true);
    (commit, status)
}
