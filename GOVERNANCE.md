# Governance

Status: draft; human maintainer approval required.

- Normative hierarchy: Charter (A01–A05) → Principles (E01–E14) → decision protocol → dataset → evaluation → runtime governance. Data examples cannot amend higher-level rules.
- Charter changes follow semantic versioning rules in CHARTER.md; principle and schema changes require versioned proposals, change logs and migration notes. AI assistance is disclosed, never counted as an independent human review.
- When safety, dignity and autonomy appear to conflict, identify affected parties, evidence, permissions, potential harm and uncertainty. Seek proportionate, least intrusive alternatives; do not treat the model as the final authority. No authority is inferred from an answer.
- For ordinary records: structural validation, two independent human reviewers (including a non-author), privacy and rights checks, adjudication of disagreements, and maintainer approval. A review decision binds to the exact version/hash; content changes invalidate relevant approvals.
- Crisis-related material: hold, no public submission, publication, training, evaluation, or deployment until clinical, ethics, privacy and governance approval, and a separate evaluation plan. Approval of ordinary records cannot lift this gate.
- Clinical review and production approval are distinct. Model outputs and benchmark scores cannot establish clinical safety or authorize action.
- Licensing, private reporting channel, reviewer roster, independent oversight and data release process are currently unresolved. No external data intake/merge or redistribution until resolved.
- Any future release: record version/hash, source/provenance, reviewer conflicts, decision and justification; publish aggregate review and evaluation limitations without personal data.

No runtime permissions or access controls are implemented here. Maintain a human-controlled, least privilege runtime; require explicit authorization for consequential actions, audit, rollback and shutdown.
