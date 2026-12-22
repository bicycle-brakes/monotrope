//! What a reviewer returns.

use schemars::{JsonSchema, Schema, SchemaGenerator};
use serde::{Deserialize, Serialize};

use crate::list::NonEmpty;
use crate::text::{ChokePoint, Invalid, MechanismName, RepoPath, Summary};

/// One reviewer's answer. An `enum` is one of its variants and nothing else, so an answer cannot say "no
/// finding" and carry findings at once.
// `tag` names the JSON field that tells the variants apart. `NoFinding {}` has an empty body on purpose:
// without the braces serde would pass over extra fields, and findings sent along would vanish unseen.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize, JsonSchema)]
#[serde(tag = "verdict", rename_all = "snake_case", deny_unknown_fields)]
pub enum ReviewerOutput {
    /// The review found nothing.
    NoFinding {},
    /// The review found something.
    Findings {
        /// One entry per failure mechanism.
        findings: NonEmpty<Finding>,
    },
}

/// One finding.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize, JsonSchema)]
#[serde(tag = "kind", rename_all = "snake_case", deny_unknown_fields)]
pub enum Finding {
    /// Something is wrong.
    Defect {
        /// How much it weighs.
        severity: Severity,
        /// What it is measured against.
        dimension: Dimension,
        /// Every affected place.
        locations: NonEmpty<Location>,
        /// What is wrong.
        summary: Summary,
        /// The shared cause.
        mechanism: MechanismName,
        /// The one place that closes all instances, when the reviewer knows it.
        // `Option` is Rust's "maybe": there is no null that could be forgotten. `None` is left out on writing.
        #[serde(skip_serializing_if = "Option::is_none")]
        choke_point: Option<ChokePoint>,
    },
    /// Something is open: the text allows more than one reading.
    Ambiguity {
        /// How much it weighs, when the reviewer says so.
        #[serde(skip_serializing_if = "Option::is_none")]
        severity: Option<Severity>,
        /// What it is measured against.
        dimension: Dimension,
        /// Every affected place.
        locations: NonEmpty<Location>,
        /// What is open.
        summary: Summary,
    },
}

/// How much a finding weighs.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize, JsonSchema)]
#[serde(rename_all = "snake_case")]
pub enum Severity {
    /// The change must not merge.
    Blocker,
    /// The change needs a repair.
    Major,
    /// A small fault.
    Minor,
}

/// What a finding is measured against.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize, JsonSchema)]
#[serde(rename_all = "snake_case")]
pub enum Dimension {
    /// The spec: promised and not built.
    Spec,
    /// The next maintainer: what the spec is silent about.
    Maint,
}

/// A place in the repository. Line 0 names an item that is absent from the file.
///
/// The end line depends on the line, so no single field can check it. serde reads the plain
/// `LocationFields` first, and [`Location::new`] then judges them together.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
#[serde(try_from = "LocationFields")]
pub struct Location {
    path: RepoPath,
    line: u32,
    #[serde(skip_serializing_if = "Option::is_none")]
    end_line: Option<u32>,
}

impl Location {
    /// A place, or an error when the end line does not fit the line.
    ///
    /// # Errors
    /// An end line beside line 0, or one smaller than the line.
    pub fn new(path: RepoPath, line: u32, end_line: Option<u32>) -> Result<Self, Invalid> {
        if let Some(end) = end_line {
            if line == 0 {
                return Err(Invalid(
                    "end_line: stands beside line 0, which names an absent item",
                ));
            }
            if end < line {
                return Err(Invalid("end_line: is smaller than the line"));
            }
        }
        Ok(Self {
            path,
            line,
            end_line,
        })
    }

    /// The file.
    #[must_use]
    pub fn path(&self) -> &RepoPath {
        &self.path
    }

    /// The line; 0 for an absent item.
    #[must_use]
    pub fn line(&self) -> u32 {
        self.line
    }

    /// The last line of a range.
    #[must_use]
    pub fn end_line(&self) -> Option<u32> {
        self.end_line
    }
}

#[derive(Deserialize, JsonSchema)]
#[serde(deny_unknown_fields)]
struct LocationFields {
    /// The file, from the repository root.
    path: RepoPath,
    /// The line, counted from 1; 0 names an item that is absent from the file.
    #[schemars(range(max = 4_294_967_295_u32))]
    line: u32,
    /// The last line of a range; not smaller than `line`, and never beside line 0.
    #[schemars(range(max = 4_294_967_295_u32))]
    end_line: Option<u32>,
}

impl TryFrom<LocationFields> for Location {
    type Error = Invalid;

    fn try_from(fields: LocationFields) -> Result<Self, Invalid> {
        Self::new(fields.path, fields.line, fields.end_line)
    }
}

// The schema describes the JSON, and that is what `LocationFields` reads.
impl JsonSchema for Location {
    fn schema_name() -> std::borrow::Cow<'static, str> {
        "Location".into()
    }

    fn json_schema(generator: &mut SchemaGenerator) -> Schema {
        LocationFields::json_schema(generator)
    }
}
