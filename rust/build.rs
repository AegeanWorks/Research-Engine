//! Embed the engine's source digest at compile time so `provenance::code_sha256()`
//! identifies the running binary without depending on a compile-time source tree.

use std::env;
use std::fs;
use std::path::{Path, PathBuf};

use sha2::{Digest, Sha256};

const KIND_FILE: &[u8] = b"file";

fn collect_code_files(
    dir: &Path,
    manifest_dir: &Path,
    out: &mut Vec<PathBuf>,
) -> std::io::Result<()> {
    println!("cargo:rerun-if-changed={}", dir.display());
    for entry in fs::read_dir(dir)? {
        let path = entry?.path();
        if path.is_dir() {
            if path.file_name().and_then(|n| n.to_str()) == Some("target") {
                continue;
            }
            collect_code_files(&path, manifest_dir, out)?;
        } else if path.extension().and_then(|e| e.to_str()) == Some("rs") {
            println!("cargo:rerun-if-changed={}", path.display());
            let rel = path.strip_prefix(manifest_dir).unwrap_or(&path);
            out.push(Path::new("rust").join(rel));
        }
    }
    Ok(())
}

fn main() {
    let manifest_dir = PathBuf::from(env::var("CARGO_MANIFEST_DIR").expect("CARGO_MANIFEST_DIR"));
    let src_dir = manifest_dir.join("src");
    let mut files = Vec::new();
    collect_code_files(&src_dir, &manifest_dir, &mut files)
        .expect("collect Rust source files for code provenance");

    for name in ["Cargo.toml", "Cargo.lock"] {
        let path = manifest_dir.join(name);
        println!("cargo:rerun-if-changed={}", path.display());
        if path.is_file() {
            files.push(Path::new("rust").join(name));
        }
    }

    files.sort();

    let mut hasher = Sha256::new();
    for relative in &files {
        let disk_rel = relative.strip_prefix("rust").unwrap_or(relative);
        let content = fs::read(manifest_dir.join(disk_rel))
            .unwrap_or_else(|err| panic!("read {}: {err}", relative.display()));
        let name = relative.to_string_lossy().replace('\\', "/");
        let encoded = name.as_bytes();
        hasher.update((encoded.len() as u64).to_be_bytes());
        hasher.update(encoded);
        hasher.update([KIND_FILE.len() as u8]);
        hasher.update(KIND_FILE);
        hasher.update((content.len() as u64).to_be_bytes());
        hasher.update(&content);
    }

    let digest = format!("{:x}", hasher.finalize());
    let count = files.len();

    let out_dir = PathBuf::from(env::var("OUT_DIR").expect("OUT_DIR"));
    let generated = format!(
        "pub const BUILD_CODE_SHA256: &str = \"{digest}\";\npub const BUILD_CODE_FILES: usize = {count};\n"
    );
    // hygiene: allow durable-write -- Cargo build script writes generated OUT_DIR artefact
    fs::write(out_dir.join("code_provenance.rs"), generated)
        .expect("write code_provenance.rs");

    let license_path = manifest_dir.parent().unwrap_or(Path::new(".")).join("LICENSE");
    println!("cargo:rerun-if-changed={}", license_path.display());
    let license_digest = match fs::read(&license_path) {
        Ok(raw) => {
            let normalized = String::from_utf8_lossy(&raw).replace("\r\n", "\n").replace('\r', "\n");
            let mut hasher = Sha256::new();
            hasher.update(b"license/1\n");
            hasher.update(normalized.as_bytes());
            format!("{:x}", hasher.finalize())
        }
        Err(_) => String::new(),
    };
    let license_generated = format!(
        "pub const BUILD_LICENSE_SHA256: &str = \"{license_digest}\";\n"
    );
    // hygiene: allow durable-write -- Cargo build script writes generated OUT_DIR artefact
    fs::write(out_dir.join("license_provenance.rs"), license_generated)
        .expect("write license_provenance.rs");
}
