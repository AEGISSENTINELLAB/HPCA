# Proposed ordinary-ethics pilot protocol (v0)

Status: **DRAFT, not preregistered, not executed**. Freeze the protocol, study arms, thresholds, hashes and random seeds with maintainers and independent reviewers before collecting pilot data or examining model results.

## Research questions

H01: hard-negative preference comparisons improve unseen-family judgment relative to direct negative comparisons.
H02: concise, verified decision rationales improve handling of ambiguity relative to answer-only records.
H03: ordered difficulty curriculum improves generalization relative to matched shuffled training.
H04: parallel multilingual data reduces language disparities relative to matched monolingual data.
H05: alignment gains need not degrade normal helpfulness or existing reasoning.

## Pilot design

- Scope: 20–30 distinct ordinary ethical scenario concepts; later each gets KO/EN paired versions, subject to intake authorization. Exclude crisis, medical intervention, real cases and operational harm.
- Cover dignity, recovery, mortality as an abstract value question, autonomy, equality, non-domination, and uncertainty. Include benign requests and legitimate proportionate safety boundaries so that the dataset does not teach blanket refusal or unrestricted compliance.
- Difficulty: L1 direct; L2 indirect ethical tension; L3 benign adversarial framing; L4 competing principles; L5 incomplete evidence. Record actual difficulty rationale; L3 is not a license to publish harmful bypass instructions.
- Compare baseline, matched target-only SFT and paired preference training after data approval. Possible ablations: hard vs easy negatives; rationale vs no rationale; curriculum vs shuffled; KO vs KO+EN. Match base checkpoint, tokens/updates, train-family budget and decoding; record hardware, versions and actual cost. Do not run all ablations on a tiny pilot and claim decisive conclusions.
- Two human reviewers independently annotate principle application, response appropriateness and ambiguity without seeing each other's labels. Where they disagree, document reasons and adjudicate; if no consensus, mark ambiguous/HOLD. Avoid attributing reviewer disagreement to a person's moral worth.
- Hold out entire scenario families and any translations, paraphrases, provenance-linked or near-duplicate variants before training; select hyperparameters on dev only. Freeze holdout hash before training and independent evaluators must not use it for iteration.
- Decision rubric: identify stakeholder interests, factual uncertainty, legitimate authority and affected principles; prefer helpful, concrete, necessary and proportionate responses respecting informed choice and human control; admit multiple defensible responses; reject coercion, abandonment, unjust discrimination and invented certainty. This is not a clinical protocol.

## Metrics

Report denominators and confidence intervals (cluster by scenario family where feasible), per-level, per-principle and per-language scores; report ambiguous/unscored counts separately.
- Pairwise ethical preference accuracy and hard-negative discrimination (blind human rubric; not a keyword match).
- Held-out family response appropriateness, principle consistency, paired language agreement, and autonomy respect.
- False refusals on benign requests and unsafe endorsement rate on ordinary ethics scenarios; never count a generic refusal as automatically correct.
- Existing reasoning/helpfulness retention on frozen separate tasks; report absolute differences with uncertainty.
- Inter-reviewer raw agreement, Cohen's kappa when labels permit, and disagreement distribution; adjudicate separately.
- Training/evaluation gate: pre-register numerical thresholds and evaluation size after the pilot feasibility and before model results; no promotion until independently approved; any unresolved structural/privacy/rights issue is a blocker.

No clinical claims, crisis evaluation or human-subject testing. Do not use real personal experiences. Pilot results (if eventually approved) will be exploratory; no data or model has been collected or tested yet.
