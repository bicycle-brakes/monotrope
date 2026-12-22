//! What the orchestrator settles for one finding.

use std::num::NonZeroU32;

use schemars::{json_schema, JsonSchema, Schema, SchemaGenerator};
use serde::{Deserialize, Serialize};

use crate::list::DuplicateIds;
use crate::text::{Invalid, Reason};

/// The decision on one finding. A taken finding needs an origin and a rejected one has none: each variant
/// carries exactly its own fields, so the wrong pair cannot be written down.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize, JsonSchema)]
#[serde(tag = "decision", rename_all = "snake_case", deny_unknown_fields)]
pub enum TriageDecision {
    /// A repair follows.
    Taken {
        /// Why.
        reason: Reason,
        /// Where the fault came from.
        origin: Origin,
    },
    /// Accepted; no test can prove the repair.
    TakenNotATest {
        /// Why.
        reason: Reason,
        /// Where the fault came from.
        origin: Origin,
    },
    /// Accepted; a guard test proves it with a planted fault.
    TakenGuardTest {
        /// Why.
        reason: Reason,
        /// Where the fault came from.
        origin: Origin,
    },
    /// Not accepted.
    Rejected {
        /// Why.
        reason: Reason,
        /// The findings it repeats, when that is the reason.
        #[serde(skip_serializing_if = "Option::is_none")]
        duplicate_of: Option<DuplicateIds>,
    },
}

/// Where a fault came from: the change itself (`base`) or repair round N (`fix-r<N>`).
// In Rust it is an enum, in JSON one string: `try_from` reads the string, `into` writes it.
// `NonZeroU32` is a number that is never 0, so a round 0 does not exist.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(try_from = "String", into = "String")]
pub enum Origin {
    /// No repair caused it.
    Base,
    /// This repair round caused it.
    FixRound(NonZeroU32),
}

impl TryFrom<String> for Origin {
    type Error = Invalid;

    fn try_from(text: String) -> Result<Self, Invalid> {
        const FORM: Invalid =
            Invalid("origin: is neither `base` nor `fix-r<N>` with N from 1 and no leading zero");
        if text == "base" {
            return Ok(Self::Base);
        }
        let digits = text.strip_prefix("fix-r").ok_or(FORM)?;
        if !digits.starts_with(|c: char| ('1'..='9').contains(&c))
            || !digits.bytes().all(|b| b.is_ascii_digit())
        {
            return Err(FORM);
        }
        // Only digits are left, so the one way to fail here is a number that is too large.
        digits
            .parse()
            .map(Self::FixRound)
            .map_err(|_| Invalid("origin: the round is above 4294967295"))
    }
}

impl From<Origin> for String {
    fn from(origin: Origin) -> Self {
        // `match` must name every variant; a new one makes this line fail to compile until it is handled.
        match origin {
            Origin::Base => "base".to_string(),
            Origin::FixRound(round) => format!("fix-r{round}"),
        }
    }
}

impl JsonSchema for Origin {
    fn schema_name() -> std::borrow::Cow<'static, str> {
        "Origin".into()
    }

    fn json_schema(_: &mut SchemaGenerator) -> Schema {
        json_schema!({
            "type": "string",
            "description": "base for a fault no repair caused, fix-r<N> for one that repair round N caused.",
            "pattern": "^(base|fix-r[1-9][0-9]*)$"
        })
    }
}
