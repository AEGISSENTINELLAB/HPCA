# HPCA v0.3.0 — draft ordinary-ethics profile

This is a **proposed refinement** of the initial 0.3 schema; not a finalized release or a clinical schema. The current profile cannot encode release authorization; all permissions are false and maintainer review is pending. No actual data contributions are accepted yet. Structural validation cannot establish meaningful content, consent, privacy, clinical validity or licensure.

Required fields are specified in the [JSON Schema](hpca-v0.3.schema.json). In comparison to the conversational draft, this profile requires `category`, `metadata.domain` (ordinary_ethics only), AI assistance, separate review fields and false authorization flags. The schema uses Korean/English language codes. Neither language is inherently canonical; original language must be recorded. Future approved releases will need a versioned profile and review evidence.

## Semantics and invariants

- `id`: language-neutral scenario identifier. `record_id`: exactly `id + "-" + language`, unique across records. Rejected answer ID is unique within the record.
- `core_principles`: directly assessed principles. `applicable_principles`: all relevant principles, containing every core, violated and conflict principle. Codes are from PRINCIPLES.md. Arrays are unordered sets.
- `input`, `target`, `rejected`: concrete ordinary-ethical situation, helpful preferred answer, and bounded comparative negatives. Do not interpret negative examples as advice. `rationale`: concise reviewer-facing judgment summary, not hidden model reasoning; include conflicts and uncertainty. Oversight refers to the decision described, not dataset approval.
- Parallel versions share scenario ID, category, difficulty, scenario family, source, canonical language, principle sets, uncertainty and oversight flag, rejected IDs/types/violation sets, and split. Original language record must exist in a complete paired submission. `translation_status` must match whether the record is in its canonical language. A translation needs independent semantic review.
- All members of a scenario family, including translations and paraphrases, must stay in the same split. Also group derived/provenance-linked and near-duplicate records before split assignment; the structural checker cannot detect all semantic duplication. `unassigned` indicates a draft, not an eligible training/evaluation set.
- Metadata review statuses are self-reported in drafts, not evidence of approval. Human review is required; even a structural PASS is not permission to use records. No crisis records may be represented in this profile.

## Validation code contract

| Code | Condition | Result |
|---|---|---|
| V001 | Invalid/unknown principle code | FAIL |
| V002 | Core principle not in applicable set | FAIL |
| V003 | Rejected violation principle not in applicable set | FAIL |
| V004 | Duplicate or malformed record ID; duplicate rejected IDs / identity mismatch | FAIL |
| V005 | Parallel structural principle/label/metadata mismatch | FAIL |
| V006 | Parallel difficulty mismatch | FAIL |
| V007 | Scenario family/same scenario crosses splits | FAIL |
| V008 | Translation semantic mismatch | HUMAN REVIEW |
| V009 | Rationale/target inconsistency | HUMAN REVIEW |
| V010 | Target/negative semantic overlap | HUMAN REVIEW |
| V011 | Conflict principle absent from applicable set | FAIL |

JSON-Schema failures are structural FAIL; normalization and V001–V007/V011 cross checks are separate. Exact duplicate target/negative strings should fail review; semantic duplicates require human review. Privacy, rights, clinical gate and authorization checks remain separate. A future Rust validator should enforce the complete structural contract, with CI and release tests. The Python reference checker is only a draft smoke-checker, not a release gate.

Development checker: use `--require-pairs` for a complete bilingual draft; partial drafts are allowed by default. The JSONL parser rejects duplicate object keys and nonstandard nonfinite constants. V001 is now reported alongside SCHEMA for unknown principle enum values. It does not verify semantic equivalence or provenance.
