//! The contract of the two documents, checked against the case files under `fixtures/`.
//!
//! The same files are read by tests/test_harness_schema_crate.py, which holds the committed schemas to them.

#[cfg(test)]
mod contract {
    use std::fmt::Debug;
    use std::path::PathBuf;

    use harness_schema::{
        reviewer_output_schema, triage_decision_schema, ReviewerOutput, TriageDecision,
    };
    use serde::de::DeserializeOwned;
    use serde::{Deserialize, Serialize};
    use serde_json::value::RawValue;
    use serde_json::Value;

    fn file(name: &str) -> PathBuf {
        PathBuf::from(env!("CARGO_MANIFEST_DIR")).join(name)
    }

    /// One case of a fixture file.
    // `RawValue` keeps the document as text. A parsed number no longer shows whether the file said `13e0`,
    // `13.0` or `13`, and that spelling is what some cases are about.
    #[derive(Deserialize)]
    struct Case {
        case: String,
        error: Option<String>,
        document: Box<RawValue>,
    }

    fn cases(name: &str) -> Vec<Case> {
        let text = std::fs::read_to_string(file(name)).unwrap();
        let cases: Vec<Case> = serde_json::from_str(&text).unwrap();
        assert!(!cases.is_empty(), "{name} holds no case");
        cases
    }

    /// The document without its `null` fields: how the crate writes it.
    fn without_nulls(value: &Value) -> Value {
        match value {
            Value::Object(fields) => fields
                .iter()
                .filter(|(_, field)| !field.is_null())
                .map(|(key, field)| (key.clone(), without_nulls(field)))
                .collect(),
            Value::Array(entries) => entries.iter().map(without_nulls).collect(),
            other => other.clone(),
        }
    }

    /// `T` is the document's type; the compiler builds one version of this function for each.
    fn accepts<T: DeserializeOwned + Serialize + PartialEq + Debug>(name: &str) {
        for case in cases(name) {
            let label = &case.case;
            let value: T = serde_json::from_str(case.document.get())
                .unwrap_or_else(|e| panic!("{label} was refused: {e}"));
            let written = serde_json::to_string(&value).unwrap();
            let again: T = serde_json::from_str(&written).unwrap();
            assert_eq!(again, value, "{label} came back as another value");
            let written: Value = serde_json::from_str(&written).unwrap();
            let document: Value = serde_json::from_str(case.document.get()).unwrap();
            assert_eq!(
                written,
                without_nulls(&document),
                "{label} was written differently"
            );
        }
    }

    fn refuses<T: DeserializeOwned + Debug>(name: &str) {
        for case in cases(name) {
            let label = &case.case;
            let expected = case.error.as_deref().unwrap_or_default();
            assert!(!expected.is_empty(), "{label} names no error");
            match serde_json::from_str::<T>(case.document.get()) {
                Ok(value) => panic!("{label} was accepted as {value:?}"),
                Err(e) => assert!(
                    e.to_string().contains(expected),
                    "{label}: expected {expected:?}, got {e}"
                ),
            }
        }
    }

    #[test]
    fn every_accept_case_is_read_and_written_back() {
        accepts::<ReviewerOutput>("fixtures/reviewer-output/accept.json");
        accepts::<TriageDecision>("fixtures/triage-decision/accept.json");
    }

    #[test]
    fn every_refuse_case_is_refused_for_its_own_reason() {
        refuses::<ReviewerOutput>("fixtures/reviewer-output/refuse.json");
        refuses::<TriageDecision>("fixtures/triage-decision/refuse.json");
    }

    /// `HARNESS_SCHEMA_UPDATE=1 cargo test --locked` writes the files after a change of a type.
    #[test]
    fn the_committed_schemas_are_current() {
        let update = std::env::var("HARNESS_SCHEMA_UPDATE").is_ok_and(|value| value == "1");
        for (name, schema) in [
            (
                "schema/reviewer-output.schema.json",
                reviewer_output_schema(),
            ),
            (
                "schema/triage-decision.schema.json",
                triage_decision_schema(),
            ),
        ] {
            let current = serde_json::to_string_pretty(&schema).unwrap() + "\n";
            if update {
                std::fs::write(file(name), &current).unwrap();
            }
            // Git may check the file out with Windows line endings.
            let committed = std::fs::read_to_string(file(name))
                .unwrap()
                .replace("\r\n", "\n");
            assert_eq!(
                committed, current,
                "{name} is stale; run: HARNESS_SCHEMA_UPDATE=1 cargo test --locked"
            );
        }
    }

    /// Rules on the JSON text itself: a parsed document no longer shows either fault, so these are no cases.
    #[test]
    fn a_repeated_key_or_a_lone_surrogate_is_refused() {
        let finding = |fields: &str| {
            format!(
                r#"{{"verdict":"findings","findings":[{{"kind":"defect","severity":"major","dimension":"spec","locations":[{{"path":"a.py","line":1}}],"mechanism":"state-loss",{fields}}}]}}"#
            )
        };
        let read = |text: &str| serde_json::from_str::<ReviewerOutput>(text);
        assert!(
            read(&finding(r#""summary":"x""#)).is_ok(),
            "the unchanged text must be accepted"
        );
        for (text, expected) in [
            (
                r#"{"verdict":"no_finding","verdict":"no_finding"}"#.to_string(),
                "duplicate field `verdict`",
            ),
            (
                finding(r#""summary":"x","summary":"x""#),
                "duplicate field `summary`",
            ),
            (
                finding(r#""summary":"x","kind":"defect""#),
                "duplicate field `kind`",
            ),
            (finding(r#""summary":"\ud800""#), "hex escape"),
        ] {
            let error = read(&text).expect_err(&text).to_string();
            assert!(
                error.contains(expected),
                "{text}: expected {expected:?}, got {error}"
            );
        }
        let twice = r#"{"decision":"rejected","reason":"x","reason":"y"}"#;
        let error = serde_json::from_str::<TriageDecision>(twice)
            .expect_err(twice)
            .to_string();
        assert!(error.contains("duplicate field `reason`"), "{error}");
    }
}
