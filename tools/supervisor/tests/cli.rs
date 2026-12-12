//! The built binary's contract, observed through a real process.

use std::ffi::OsString;
use std::process::{Command, Output};

fn run(args: &[OsString]) -> Output {
    Command::new(env!("CARGO_BIN_EXE_harness-supervisor"))
        .args(args)
        .output()
        .expect("the binary starts")
}

fn refused(out: &Output) -> String {
    assert_eq!(out.status.code(), Some(2));
    assert!(out.stdout.is_empty(), "standard output must stay empty");
    let text = String::from_utf8(out.stderr.clone()).expect("the refusal is UTF-8");
    assert!(text.ends_with('\n'));
    assert_eq!(text.matches('\n').count(), 1, "one line only: {text:?}");
    text
}

#[test]
fn version_prints_name_and_version() {
    let out = run(&[OsString::from("--version")]);
    assert_eq!(out.status.code(), Some(0));
    assert_eq!(out.stdout, b"harness-supervisor 0.1.0\n");
    assert!(out.stderr.is_empty());
}

#[test]
fn no_arguments_are_refused() {
    let text = refused(&run(&[]));
    assert!(text.contains("no arguments given"), "{text:?}");
}

#[test]
fn an_unknown_argument_is_refused() {
    let text = refused(&run(&[OsString::from("--bogus")]));
    assert!(text.contains("--bogus"), "{text:?}");
}

#[test]
fn version_with_company_is_refused() {
    refused(&run(&[OsString::from("--version"), OsString::from("x")]));
}

#[test]
fn a_newline_in_an_argument_stays_one_line() {
    refused(&run(&[OsString::from("a\nb")]));
}

#[cfg(unix)]
#[test]
fn a_non_utf8_argument_is_refused() {
    use std::os::unix::ffi::OsStringExt;
    refused(&run(&[OsString::from_vec(vec![0xff])]));
}
