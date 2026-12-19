//! Research Engine: provenance-backed claims, pre-registered hypotheses, executable kill tests.
//!
//! This crate is the Rust implementation of the host lifecycle. It reads and writes
//! the current schema SQLite graph, so migration is incremental and evidence is never
//! discarded.

pub mod ai;
pub mod analysis;
pub mod bundle;
pub mod calibration;
pub mod cascade;
pub mod cli;
pub mod context;
pub mod core;
pub mod db;
pub mod diffing;
pub mod engine_bridge;
pub mod engine_corpus;
pub mod engine_screen;
pub mod runtime_sources;
pub mod runtime_screening;
pub mod runtime_hypotheses;
pub mod runtime_claims;
pub mod runtime_plans;
pub mod runtime_analysis;
pub mod engine;
pub mod engine_rules;
pub mod engine_safety;
pub mod discovery;
pub mod error;
pub mod experiments;
pub mod forensics;
pub mod integrity;
pub mod killtest;
pub mod lattice;
pub mod lattice_checks;
pub mod lattice_discovery;
pub mod lattice_providers;
pub mod lattice_query;
pub mod lattice_repo;
pub mod lattice_snapshots;
pub mod manifest;
pub mod markdown;
pub mod meta;
pub mod observations;
pub mod protocols;
pub mod provenance;
pub mod screening;
pub mod search;
pub mod series;
pub mod stats;
pub mod studio_api;
pub mod studio_client;
pub mod studio_web;
pub mod studio_web_html;
pub mod studio_mcp;
pub mod studio_mcp_specs;
pub mod synthesis;
pub mod util;
pub mod vocab;

pub use error::{EngineError, Result};
