use clap::Parser;
use research_engine::cli::{exit_code, run, Cli};
use research_engine::util::to_stable_json;

fn main() {
    let cli = Cli::parse();
    match run(&cli) {
        Ok(output) => {
            if cli.json {
                print!("{}", to_stable_json(&output.json));
            } else {
                print!("{}", output.text);
            }
            let code = exit_code(&cli, &output);
            if code != 0 {
                std::process::exit(code);
            }
        }
        Err(error) => {
            if cli.json {
                let payload = serde_json::json!({
                    "ok": false,
                    "error": {"what": error.what, "why": error.why, "fix": error.fix}
                });
                println!("{}", to_stable_json(&payload));
            } else {
                eprintln!("{}", error.what);
                eprintln!("Why: {}", error.why);
                eprintln!("Fix: {}", error.fix);
            }
            std::process::exit(1);
        }
    }
}
