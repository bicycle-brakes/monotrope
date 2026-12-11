//! harness-supervisor skeleton: it prints its version for `--version` and refuses everything else.

use std::ffi::OsString;
use std::io::Write;
use std::process::ExitCode;

const NAME: &str = "harness-supervisor";
const VERSION: &str = env!("CARGO_PKG_VERSION");

/// What a run writes and how it ends.
#[derive(Debug, PartialEq, Eq)]
enum Outcome {
    /// Standard output text, exit 0.
    Version(String),
    /// Standard error text (one line), exit 2.
    Refusal(String),
}

fn decide(args: &[OsString]) -> Outcome {
    if args.len() == 1 && args[0] == "--version" {
        return Outcome::Version(format!("{NAME} {VERSION}\n"));
    }
    let what = if args.is_empty() {
        "no arguments given".to_string()
    } else {
        // `{:?}` escapes newlines and non-UTF-8 bytes, so the refusal stays on one line.
        format!("{args:?}")
    };
    Outcome::Refusal(format!(
        "{NAME}: refused {what}; only --version is accepted\n"
    ))
}

fn main() -> ExitCode {
    let args: Vec<OsString> = std::env::args_os().skip(1).collect();
    match decide(&args) {
        Outcome::Version(text) => {
            // Exit 0 promises that the version was printed: a failed write ends with exit 1.
            match std::io::stdout().write_all(text.as_bytes()) {
                Ok(()) => ExitCode::SUCCESS,
                Err(_) => ExitCode::FAILURE,
            }
        }
        Outcome::Refusal(text) => {
            // The exit code is the refusal; it stays 2 even when standard error cannot be written.
            let _ = std::io::stderr().write_all(text.as_bytes());
            ExitCode::from(2)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn version_only_for_the_single_flag() {
        let ok = decide(&[OsString::from("--version")]);
        assert_eq!(ok, Outcome::Version(format!("{NAME} {VERSION}\n")));
        assert!(matches!(decide(&[]), Outcome::Refusal(_)));
        assert!(matches!(
            decide(&[OsString::from("--version"), OsString::from("x")]),
            Outcome::Refusal(_)
        ));
    }

    #[test]
    fn refusal_is_one_line() {
        let Outcome::Refusal(text) = decide(&[OsString::from("a\nb")]) else {
            panic!("expected a refusal");
        };
        assert_eq!(text.matches('\n').count(), 1);
        assert!(text.ends_with('\n'));
    }
}
