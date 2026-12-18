#!/usr/bin/env python3
"""Development-only JSONL structural checker. Never authorizes use or release."""
import argparse
import json
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).resolve().parents[1] / "schemas" / "hpca-v0.3.schema.json"
VALIDATOR = Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8")))

def check(records):
    """Return structural error codes and record indices, without logging record text."""
    errors, seen, parallel, families = [], set(), {}, {}
    for i, row in enumerate(records, 1):
        schema_errors = list(VALIDATOR.iter_errors(row))
        if schema_errors:
            errors.append((i, "SCHEMA"))
            continue
        core = set(row["core_principles"])
        applicable = set(row["applicable_principles"])
        rationale = row["rationale"]
        meta = row["metadata"]
        negatives = row["rejected"]
        if not core <= applicable:
            errors.append((i, "V002"))
        if any(not set(n["violated_principles"]) <= applicable for n in negatives):
            errors.append((i, "V003"))
        if not set(rationale["principle_conflicts"]) <= applicable:
            errors.append((i, "V011"))
        rid = row["record_id"]
        ids = [n["id"] for n in negatives]
        if rid in seen or rid != f'{row["id"]}-{row["language"]}' or len(ids) != len(set(ids)):
            errors.append((i, "V004"))
        seen.add(rid)
        expected_status = "original" if row["language"] == meta["canonical_language"] else "translated"
        if meta["translation_status"] != expected_status:
            errors.append((i, "V005"))
        family, split = meta["scenario_family"], meta["split"]
        if family in families and families[family] != split:
            errors.append((i, "V007"))
        families.setdefault(family, split)
        signature = (
            row["category"], family, meta["source"], meta["canonical_language"],
            core, applicable, set(rationale["principle_conflicts"]),
            rationale["uncertainty"], rationale["human_oversight_required"],
            sorted((n["id"], n["type"], tuple(sorted(n["violated_principles"]))) for n in negatives),
        )
        if row["id"] in parallel:
            prev, level, prev_split = parallel[row["id"]]
            if signature != prev:
                errors.append((i, "V005"))
            if row["difficulty"] != level:
                errors.append((i, "V006"))
            if split != prev_split:
                errors.append((i, "V007"))
        else:
            parallel[row["id"]] = (signature, row["difficulty"], split)
    return errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("jsonl", type=Path)
    args = p.parse_args()
    records = []
    try:
        with args.jsonl.open(encoding="utf-8") as stream:
            for i, line in enumerate(stream, 1):
                try:
                    records.append(json.loads(line))
                except (json.JSONDecodeError, ValueError):
                    print(f"FAIL line {i}: invalid JSON")
                    return 1
    except (OSError, UnicodeError):
        print("FAIL: unable to read UTF-8 JSONL")
        return 1
    if not records:
        print("FAIL: no records")
        return 1
    errors = check(records)
    for index, code in errors:
        print(f"FAIL record {index}: {code}")
    print(f"{len(records)} record(s); {len(errors)} structural finding(s). NOT release authorization.")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
