//! Texts with a rule. Each is a *newtype*: a struct around one `String` whose field is private.
//!
//! The only way to make one is `try_from`, which checks the rule and returns a `Result`. Code that holds a
//! `Summary` therefore never asks again whether it is blank: the type is the proof.

use std::fmt;

use schemars::{json_schema, JsonSchema, Schema, SchemaGenerator};
use serde::{Deserialize, Serialize};

/// Why a value was refused: one sentence that begins with the name of the field.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Invalid(pub(crate) &'static str);

impl fmt::Display for Invalid {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(self.0)
    }
}

impl std::error::Error for Invalid {}

/// Defines one checked text. A macro writes the same few lines for each type, so that every type below shows
/// only what differs: its rule, and the same rule as a JSON Schema.
macro_rules! checked_text {
    ($(#[$doc:meta])* $name:ident, $check:path, $schema:tt) => {
        $(#[$doc])*
        // `try_from = "String"` tells serde to read a string first and then call `try_from` below, so JSON
        // goes through the same check as Rust code does.
        #[derive(Debug, Clone, PartialEq, Eq, Hash, Serialize, Deserialize)]
        #[serde(try_from = "String")]
        pub struct $name(String);

        impl $name {
            /// The text, read only.
            #[must_use]
            pub fn as_str(&self) -> &str {
                &self.0
            }
        }

        impl TryFrom<String> for $name {
            type Error = Invalid;

            fn try_from(text: String) -> Result<Self, Invalid> {
                // `?` returns the error to the caller; only a text that passed is wrapped.
                $check(&text)?;
                Ok(Self(text))
            }
        }

        impl JsonSchema for $name {
            fn schema_name() -> std::borrow::Cow<'static, str> {
                stringify!($name).into()
            }

            fn json_schema(_: &mut SchemaGenerator) -> Schema {
                json_schema!($schema)
            }
        }
    };
}

// The patterns name their characters one by one, because `\s` and `.` mean different things in different regex
// dialects. The ranges are Unicode's control characters and `White_Space`.

/// A text on one line that is not blank: the schema's side of [`check_one_line`].
const ONE_LINE: &str = r"^[^\u0000-\u001F\u007F-\u009F\u2028\u2029]*[^\u0000-\u0020\u007F-\u00A0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000][^\u0000-\u001F\u007F-\u009F\u2028\u2029]*$";

checked_text!(
    /// A path inside the repository, as `git ls-files` prints it: relative, with `/` between its parts.
    RepoPath,
    check_path,
    {
        "type": "string",
        "description": "A path from the repository root, for example scripts/stage2.py.",
        "pattern": r"^(?!\.{1,2}(/|$))[^\u0000-\u0020\u007F-\u00A0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000`:,;()\[\]|\\/]+(/(?!\.{1,2}(/|$))[^\u0000-\u0020\u007F-\u00A0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000`:,;()\[\]|\\/]+)*$"
    }
);

checked_text!(
    /// What a finding says.
    Summary,
    check_summary,
    {
        "type": "string",
        "description": "What is wrong or open, on one line, readable without the spec beside it.",
        "pattern": ONE_LINE
    }
);

checked_text!(
    /// Why a decision was taken.
    Reason,
    check_reason,
    {
        "type": "string",
        "description": "Why the finding was decided this way, on one line.",
        "pattern": ONE_LINE
    }
);

checked_text!(
    /// The short name of the failure mechanism that groups sibling findings.
    MechanismName,
    check_mechanism,
    {
        "type": "string",
        "description": "The shared cause as lowercase words joined by hyphens, for example state-loss.",
        "minLength": 2,
        "maxLength": 64,
        "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
    }
);

checked_text!(
    /// The one place whose correction closes every instance of a mechanism.
    ChokePoint,
    check_choke_point,
    {
        "type": "string",
        "description": "The one place whose correction closes all listed instances.",
        "minLength": 1,
        "maxLength": 120,
        "pattern": r"^[^\u0000-\u001F\u007F-\u009F\u2028\u2029;|]*[^\u0000-\u0020\u007F-\u00A0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000;|][^\u0000-\u001F\u007F-\u009F\u2028\u2029;|]*$"
    }
);

checked_text!(
    /// The id of a finding, for example `L1-2` or `F-3`.
    FindingId,
    check_finding_id,
    {
        "type": "string",
        "description": "The id of a finding, for example L1-2.",
        "pattern": "^(?=[A-Za-z0-9._-]*[0-9])[A-Za-z0-9][A-Za-z0-9._-]*$"
    }
);

/// Control characters and the two Unicode line separators: none may stand in a text of one line.
fn breaks_a_line(c: char) -> bool {
    c.is_control() || c == '\u{2028}' || c == '\u{2029}'
}

fn check_path(path: &str) -> Result<(), Invalid> {
    // The characters that end or split a place in the findings table (`LOCATION` in
    // scripts/stage2_review_lenses.py), and the backslash.
    let refused = |c: char| c.is_whitespace() || c.is_control() || "`:,;()[]|\\".contains(c);
    if path.contains(refused) {
        return Err(Invalid(
            "path: holds a character a repository path may not have",
        ));
    }
    // `split` turns `/x`, `a//b` and `a/` into a list with an empty part, and an empty path into one empty part.
    if path.split('/').any(str::is_empty) {
        return Err(Invalid("path: has an empty part or is not relative"));
    }
    if path.split('/').any(|part| part == "." || part == "..") {
        return Err(Invalid("path: has a `.` or `..` part"));
    }
    Ok(())
}

/// The rule that a summary, a reason and a choke point share; each gives its own two messages.
// `&'static str` is a text that is part of the program itself, so an error can hold it without a copy.
fn check_one_line(text: &str, broken: &'static str, blank: &'static str) -> Result<(), Invalid> {
    if text.contains(breaks_a_line) {
        return Err(Invalid(broken));
    }
    if text.trim().is_empty() {
        return Err(Invalid(blank));
    }
    Ok(())
}

fn check_summary(text: &str) -> Result<(), Invalid> {
    check_one_line(
        text,
        "summary: holds a line break or a control character",
        "summary: is blank",
    )
}

fn check_reason(text: &str) -> Result<(), Invalid> {
    check_one_line(
        text,
        "reason: holds a line break or a control character",
        "reason: is blank",
    )
}

fn check_mechanism(name: &str) -> Result<(), Invalid> {
    let word = |part: &str| {
        !part.is_empty()
            && part
                .bytes()
                .all(|b| b.is_ascii_lowercase() || b.is_ascii_digit())
    };
    if !name.split('-').all(word) {
        return Err(Invalid(
            "mechanism: is not lowercase letters and digits in words joined by single hyphens",
        ));
    }
    if !(2..=64).contains(&name.chars().count()) {
        return Err(Invalid("mechanism: has not 2 to 64 characters"));
    }
    Ok(())
}

fn check_choke_point(text: &str) -> Result<(), Invalid> {
    check_one_line(
        text,
        "choke_point: holds a line break or a control character",
        "choke_point: is blank",
    )?;
    if text.contains([';', '|']) {
        return Err(Invalid("choke_point: holds `;` or `|`"));
    }
    // `chars` counts characters, as JSON Schema does; `len` would count bytes.
    if text.chars().count() > 120 {
        return Err(Invalid("choke_point: has more than 120 characters"));
    }
    Ok(())
}

fn check_finding_id(id: &str) -> Result<(), Invalid> {
    let allowed = |b: u8| b.is_ascii_alphanumeric() || b"._-".contains(&b);
    if !id.bytes().all(allowed) {
        return Err(Invalid("finding id: holds a character an id may not have"));
    }
    if !id.starts_with(|c: char| c.is_ascii_alphanumeric()) {
        return Err(Invalid(
            "finding id: does not begin with a letter or a digit",
        ));
    }
    if !id.bytes().any(|b| b.is_ascii_digit()) {
        return Err(Invalid("finding id: has no digit"));
    }
    Ok(())
}
