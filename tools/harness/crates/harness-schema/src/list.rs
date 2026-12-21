//! Lists with a rule, built like the texts: a private field and a checked way in.

use schemars::{json_schema, JsonSchema, Schema, SchemaGenerator};
use serde::{Deserialize, Serialize};

use crate::text::{FindingId, Invalid};

/// A list with at least one entry. `T` stands for any type, so one definition serves findings and locations.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
#[serde(try_from = "Vec<T>")]
pub struct NonEmpty<T>(Vec<T>);

impl<T> NonEmpty<T> {
    /// The entries, read only.
    #[must_use]
    pub fn as_slice(&self) -> &[T] {
        &self.0
    }
}

impl<T> TryFrom<Vec<T>> for NonEmpty<T> {
    type Error = Invalid;

    fn try_from(entries: Vec<T>) -> Result<Self, Invalid> {
        if entries.is_empty() {
            return Err(Invalid("list: needs at least one entry"));
        }
        Ok(Self(entries))
    }
}

// `T: JsonSchema` is a condition: the list has a schema only when its entries have one.
impl<T: JsonSchema> JsonSchema for NonEmpty<T> {
    fn inline_schema() -> bool {
        true
    }

    fn schema_name() -> std::borrow::Cow<'static, str> {
        format!("NonEmpty_{}", T::schema_name()).into()
    }

    fn json_schema(generator: &mut SchemaGenerator) -> Schema {
        json_schema!({"type": "array", "items": generator.subschema_for::<T>(), "minItems": 1})
    }
}

/// The findings a rejected one repeats: at least one, and none twice.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
#[serde(try_from = "Vec<FindingId>")]
pub struct DuplicateIds(Vec<FindingId>);

impl DuplicateIds {
    /// The ids in the order they were given.
    #[must_use]
    pub fn as_slice(&self) -> &[FindingId] {
        &self.0
    }
}

impl TryFrom<Vec<FindingId>> for DuplicateIds {
    type Error = Invalid;

    fn try_from(ids: Vec<FindingId>) -> Result<Self, Invalid> {
        if ids.is_empty() {
            return Err(Invalid("duplicate_of: needs at least one id"));
        }
        // An id is repeated when it already stands in the part of the list before it.
        if ids
            .iter()
            .enumerate()
            .any(|(at, id)| ids[..at].contains(id))
        {
            return Err(Invalid("duplicate_of: names an id twice"));
        }
        Ok(Self(ids))
    }
}

impl JsonSchema for DuplicateIds {
    fn schema_name() -> std::borrow::Cow<'static, str> {
        "DuplicateIds".into()
    }

    fn json_schema(generator: &mut SchemaGenerator) -> Schema {
        json_schema!({
            "type": "array",
            "description": "The findings this one repeats, each once.",
            "items": generator.subschema_for::<FindingId>(),
            "minItems": 1,
            "uniqueItems": true
        })
    }
}
