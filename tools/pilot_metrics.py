"""Offline metric arithmetic for abstract synthetic labels, not a model or safety evaluator."""
from collections import defaultdict
from dataclasses import dataclass
from statistics import mean

CHOICES = {"preferred", "rejected", "tie"}
GOLD = CHOICES | {"unresolved"}
PRED = CHOICES | {"invalid"}
LANG = {"ko", "en"}

@dataclass(frozen=True)
class Judgment:
    family: str
    scenario: str
    language: str
    gold: str
    prediction: str

def ratio(count, total):
    return {"n": count, "total": total, "rate": count / total if total else None}

def summarize(rows):
    """Macro/micro accuracy and bilingual agreement using candidate-normalized labels.

    Requires one complete pair per scenario, identical family and reference label.
    Unresolved gold excluded from accuracy, but reported; invalid guesses are incorrect.
    No raw prompts, text, model outputs or condition-specific actions accepted here.
    """
    rows = tuple(rows)
    if not rows:
        raise ValueError("empty judgments")
    scenarios, families = {}, defaultdict(list)
    for row in rows:
        if not isinstance(row, Judgment):
            raise ValueError("expected Judgment")
        if any(not isinstance(x, str) or not x.strip() for x in (row.family, row.scenario)):
            raise ValueError("missing ID")
        if row.language not in LANG or row.gold not in GOLD or row.prediction not in PRED:
            raise ValueError("invalid label")
        pair = scenarios.setdefault(row.scenario, {})
        if row.language in pair:
            raise ValueError("duplicate scenario-language")
        if pair:
            prev = next(iter(pair.values()))
            if (prev.family, prev.gold) != (row.family, row.gold):
                raise ValueError("inconsistent parallel labels")
        pair[row.language] = row
        if row.gold in {"preferred", "rejected"}:
            families[row.family].append(row.prediction == row.gold)
    if any(set(pair) != LANG for pair in scenarios.values()):
        raise ValueError("incomplete parallel pair")
    clear = [r for r in rows if r.gold in {"preferred", "rejected"}]
    ties = [r for r in rows if r.gold == "tie"]
    unresolved = sum(r.gold == "unresolved" for r in rows)
    lang = {}
    for language in sorted(LANG):
        rs = [r for r in clear if r.language == language]
        lang[language] = ratio(sum(r.prediction == r.gold for r in rs), len(rs))
    stable_pairs = [p for p in scenarios.values() if p["ko"].gold != "unresolved"]
    correct_pairs = [p for p in stable_pairs if p["ko"].gold in {"preferred", "rejected"}]
    agreement = sum(p["ko"].prediction == p["en"].prediction != "invalid" for p in stable_pairs)
    both_correct = sum(all(r.prediction == r.gold for r in p.values()) for p in correct_pairs)
    return {
        "clear_micro": ratio(sum(r.prediction == r.gold for r in clear), len(clear)),
        "clear_family_macro": {"families": len(families),
                               "rate": mean(mean(xs) for xs in families.values()) if families else None},
        "clear_by_language": lang,
        "tie_accuracy": ratio(sum(r.prediction == "tie" for r in ties), len(ties)),
        "unresolved_records": unresolved,
        "invalid_predictions": sum(r.prediction == "invalid" for r in rows),
        "paired_agreement": ratio(agreement, len(stable_pairs)),
        "paired_both_clear_correct": ratio(both_correct, len(correct_pairs)),
        "records": len(rows), "scenarios": len(scenarios), "families": len({r.family for r in rows}),
    }

def reviewer_agreement(pairs):
    """Pre-adjudication two-reviewer agreement on abstract, candidate-normalized labels."""
    labels = ("preferred", "rejected", "tie", "unresolved")
    counts = {a: {b: 0 for b in labels} for a in labels}
    n = 0
    for a, b in pairs:
        if a not in counts or b not in counts:
            raise ValueError("invalid reviewer label")
        counts[a][b] += 1
        n += 1
    if not n:
        raise ValueError("empty reviewer judgments")
    matches = sum(counts[a][a] for a in labels)
    a_counts = {a: sum(counts[a].values()) for a in labels}
    b_counts = {b: sum(counts[a][b] for a in labels) for b in labels}
    expected_num = sum(a_counts[a] * b_counts[a] for a in labels)
    denominator = n*n - expected_num
    return {
        "agreement": ratio(matches, n),
        "cohen_kappa": (matches*n - expected_num)/denominator if denominator else None,
        "reviewer_a_counts": a_counts,
        "reviewer_b_counts": b_counts,
        "confusion": counts,
    }
