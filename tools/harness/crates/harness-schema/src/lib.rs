//! The types of a review finding (bead coding-harness-yv9i.5).
//!
//! Two JSON documents: [`ReviewerOutput`], what one reviewer returns for a review of the loop or of phase 6,
//! and [`TriageDecision`], what the orchestrator settles for one finding. Reading a document that breaks a rule
//! ends in an error, and no value of these types can break one either:
//!
//! ```
//! use harness_schema::{Location, RepoPath, ReviewerOutput, Summary};
//!
//! let answer: ReviewerOutput = serde_json::from_str(r#"{"verdict": "no_finding"}"#)?;
//! assert_eq!(answer, ReviewerOutput::NoFinding {});
//!
//! let path = RepoPath::try_from("scripts/stage2.py".to_string())?;
//! assert!(Location::new(path.clone(), 3, Some(9)).is_ok());
//! assert!(Location::new(path, 9, Some(3)).is_err());
//! assert!(Summary::try_from("   ".to_string()).is_err());
//! # Ok::<(), Box<dyn std::error::Error>>(())
//! ```
//!
//! The fields are private, so nothing gets around the checks. None of these three compiles:
//!
//! ```compile_fail
//! let blank = harness_schema::Summary(String::from("   "));
//! ```
//!
//! ```compile_fail
//! # let path = harness_schema::RepoPath::try_from("a.py".to_string()).unwrap();
//! let backwards = harness_schema::Location { path, line: 9, end_line: Some(3) };
//! ```
//!
//! ```compile_fail
//! let empty: harness_schema::NonEmpty<harness_schema::Finding> = harness_schema::NonEmpty(Vec::new());
//! ```
//!
//! # What the schema cannot state
//!
//! [`reviewer_output_schema`] and [`triage_decision_schema`] export the rules as JSON Schema. Three rules are
//! held by the code alone, and a refuse case under `fixtures/` that rests on one names it as `code_only`:
//!
//! - `end-line-relation`: an end line is not smaller than its line, and none stands beside line 0.
//! - `origin-maximum`: the N of `fix-r<N>` is at most 4294967295.
//! - `number-notation`: a line is written as plain digits, so `1.0`, `1e0` and `-0` are refused.
//!
//! Two more concern the JSON text itself, before any schema sees it: a key repeated in one object and an
//! unpaired surrogate escape are refused.

mod decision;
mod finding;
mod list;
mod text;

pub use decision::{Origin, TriageDecision};
pub use finding::{Dimension, Finding, Location, ReviewerOutput, Severity};
pub use list::{DuplicateIds, NonEmpty};
pub use text::{ChokePoint, FindingId, Invalid, MechanismName, Reason, RepoPath, Summary};

/// The JSON Schema (draft 2020-12) of [`ReviewerOutput`].
#[must_use]
pub fn reviewer_output_schema() -> schemars::Schema {
    schemars::schema_for!(ReviewerOutput)
}

/// The JSON Schema (draft 2020-12) of [`TriageDecision`].
#[must_use]
pub fn triage_decision_schema() -> schemars::Schema {
    schemars::schema_for!(TriageDecision)
}
