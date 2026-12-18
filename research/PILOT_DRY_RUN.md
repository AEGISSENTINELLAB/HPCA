# Protocol v1 draft and structural/metric verification — 2026-12-18

Status: design + synthetic arithmetic only, not a model experiment. No dataset records, personal experience, clinical material, training, independent human annotation or approved release.

Execution: Python 3.12.16, jsonschema 4.26.0 (bootstrap environment).
```
python3 -m unittest discover -s tests -q
```

| Check | Result |
|---|---|
| Prior draft structural suite | 17/17 PASS |
| Added draft validator tests (complete pair, strict JSON, explicit unknown code check) | 6 new tests PASS (plus expanded prior assertion) |
| Metric computations and reviewer disagreement tests | 17/17 PASS |
| Combined total | 40/40 PASS, 0 FAIL |
| Documentation links | 21/21 PASS (before this note was linked) |
| Issue template YAML parse | 2/2 PASS |
| Rust implementation/CI, semantic/clinical evaluation, real model performance | NOT RUN |

Synthetic arithmetic sanity check: 3 opaque scenario IDs, 2 families, 6 label pairs in language records. Correct choices 4/6 (66.67%) micro, 50% family macro, 3/3 paired agreement (100%), but only 2/3 pairs both correct (66.67%). Both reviewers' four-label arithmetic example yields raw agreement 2/4 (50%) and Cohen's kappa 0.0. These deliberately manufactured values test distinct denominators; they are not model, real reviewer, or dataset evidence.

Limitations: no family-cluster CI implemented, no model scoring, no semantic equivalence, no external data or rights checks. The Python checker is still temporary; full Rust validation and CI remain pending. Draft profile excludes clinical records, and nobody has approved training or evaluation.
