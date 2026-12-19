"""Offline shot-casting ledger from raw Framenux markers.metadata.

Reads JSON and prints JSON only. No network, writes, media access or generation.
Explicit fields are checked; natural-language meaning still needs human/AI review.
"""
import argparse
import json
import math
import re
import sys


TARGET = re.compile(r'^-\s+"(?P<name>.+)"\s+[—–-]\s+target at\s+\((?P<x>\d+(?:\.\d+)?)%,\s*(?P<y>\d+(?:\.\d+)?)%\)\s*$')


def tick(value):
    if type(value) is not int:
        raise ValueError("Timeline ticks must be integers.")
    return value


def build_ledger(metadata):
    """Keep authored occurrence order as shot-local slots; never infer actor IDs."""
    if not isinstance(metadata, dict):
        raise ValueError("Expected raw markers.metadata JSON object.")
    timebase = metadata["timebase"]
    if type(timebase) not in (int, float) or not math.isfinite(timebase) or timebase <= 0:
        raise ValueError("timebase must be positive and finite.")
    start, end = tick(metadata["range"]["start"]), tick(metadata["range"]["end"])
    if end <= start:
        raise ValueError("Invalid range.")
    shots, seen = [], set()
    for source in metadata["shots"]:
        shot_id = source["shot"]
        if type(shot_id) is not int or shot_id in seen:
            raise ValueError("Shot numbers must be unique integers.")
        seen.add(shot_id)
        a, b = max(start, tick(source["startTick"])), min(end, tick(source["endTick"]))
        if b <= a:
            raise ValueError("Shot does not overlap the captured range.")
        refs = source["references"]["characters"]
        names = [ref["name"] for ref in refs]
        ids = [ref["id"] for ref in refs]
        if len(set(names)) != len(names) or len(set(ids)) != len(ids):
            raise ValueError("Ambiguous character names/IDs: inspect raw metadata manually.")
        targets = []
        in_characters = False
        for line in source["prompt"].splitlines():
            if line.strip() == "Characters:":
                in_characters = True
                continue
            if in_characters and line.startswith("Location:"):
                in_characters = False
            if not in_characters or not line.strip():
                continue
            match = TARGET.fullmatch(line.strip())
            if not match:
                raise ValueError("Unrecognized character row; do not silently drop it. Use manual review for other formats.")
            point = [float(match["x"]), float(match["y"])]
            if any(value < 0 or value > 100 for value in point):
                raise ValueError("Target percentage outside frame.")
            targets.append((match["name"], point))
        if sorted(name for name, _point in targets) != sorted(names):
            raise ValueError("Character rows and per-shot references differ; inspect the source.")
        rows = []
        for slot, (name, point) in enumerate(targets, 1):
            ref = refs[names.index(name)]
            rows.append({"slot": slot, "characterId": ref["id"], "characterName": name,
                         "sheetAssetIds": sorted(sheet["assetId"] for sheet in ref["sheets"]),
                         "target": point})
        shots.append({"shot": shot_id, "startTick": a, "endTick": b,
                      "startSeconds": (a - start) / timebase,
                      "endSeconds": (b - start) / timebase, "rows": rows})
    if not shots:
        raise ValueError("No shots supplied; an empty ledger is not verification.")
    return {"timelineId": metadata["timelineId"], "range": metadata["range"],
            "timebase": timebase, "shots": shots}


def check(metadata, plan):
    expected = build_ledger(metadata)
    issues = []

    def issue(code, message):
        issues.append({"code": code, "message": message})

    if not isinstance(plan, dict) or not isinstance(plan.get("shots"), list):
        raise ValueError("Plan needs a shots array.")
    if any(plan.get(key) != expected[key] for key in ("timelineId", "range", "timebase")):
        issue("context", "Plan belongs to a different timeline/range/timebase.")
    actual_shots = plan["shots"]
    if [s.get("shot") for s in actual_shots] != [s["shot"] for s in expected["shots"]]:
        issue("shot_coverage", "Shot coverage/order differs from the original metadata.")
    for original in expected["shots"]:
        candidates = [s for s in actual_shots if s.get("shot") == original["shot"]]
        if len(candidates) != 1:
            continue
        actual = candidates[0]
        label = f"Shot {original['shot']}"
        for key in ("startTick", "endTick", "startSeconds", "endSeconds"):
            if actual.get(key) != original[key]:
                issue("timing", f"{label}: {key} changed; derive from the captured ticks.")
        rows = actual.get("rows", [])
        if not isinstance(rows, list):
            raise ValueError("Shot rows must be arrays.")
        if [r.get("slot") for r in rows] != [r["slot"] for r in original["rows"]]:
            issue("occurrence_coverage", f"{label}: missing/extra/merged/reordered subject occurrences.")
        for source_row in original["rows"]:
            matches = [r for r in rows if r.get("slot") == source_row["slot"]]
            if len(matches) != 1:
                continue
            row = matches[0]
            for key in ("characterId", "characterName", "sheetAssetIds", "target"):
                if row.get(key) != source_row[key]:
                    issue("casting", f"{label}, slot {source_row['slot']}: {key} differs from authored assignment.")
            description = row.get("sourceDescription")
            if not isinstance(description, str) or not description.strip():
                issue("description", f"{label}: supply a natural source-subject description.")
            elif re.search(r"target\s+at|\d\s*%", description, re.I):
                issue("raw_coordinates", f"{label}: raw targeting syntax is not natural prompt wording.")
    return {"status": "mismatch" if issues else "explicit_fields_match",
            "shotCount": len(expected["shots"]),
            "occurrenceCount": sum(len(s["rows"]) for s in expected["shots"]),
            "issues": issues,
            "scope": "Metadata fields only. Visual subject identification, final prose, tokens and output fidelity are NOT verified."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metadata", help="Captured raw markers.metadata JSON path")
    parser.add_argument("--plan", help="Optional derived ledger JSON with sourceDescription on each row")
    args = parser.parse_args()
    try:
        with open(args.metadata, encoding="utf-8-sig") as source:
            metadata = json.load(source)
        if args.plan:
            with open(args.plan, encoding="utf-8-sig") as source:
                result = check(metadata, json.load(source))
        else:
            result = build_ledger(metadata)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        result = {"status": "invalid_input", "issues": [{"code": "input", "message": str(exc)}]}
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 2 if result.get("status") in ("mismatch", "invalid_input") else 0


if __name__ == "__main__":
    sys.exit(main())
