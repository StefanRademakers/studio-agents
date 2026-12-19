"""Offline checks of explicitly supplied planning data, not prompt quality.

No network, subprocesses, media inspection or writes. See references/preflight.md.
"""
import argparse
import json
import math
import sys


def check(plan):
    issues = []

    def add(level, code, message):
        issues.append({"level": level, "code": code, "message": message})

    def number(value):
        return type(value) in (int, float) and math.isfinite(value) and value > 0

    if not isinstance(plan, dict):
        return {"status": "blocked", "issues": [{"level": "error", "code": "schema",
                "message": "Plan must be a JSON object."}]}
    task = plan.get("task")
    if task not in ("generation", "edit", "extend", "rewrite"):
        add("error", "task", "Specify generation, edit, extend or rewrite.")
    assets = plan.get("assets", [])
    prompt = plan.get("prompt", "")
    if not isinstance(assets, list) or not isinstance(prompt, str):
        add("error", "schema", "assets must be an array; prompt must be text.")
        assets = []
    inventory = {}
    masters = []
    endpoints = {}
    for asset in assets:
        if not isinstance(asset, dict):
            add("error", "schema", "Each asset must be an object.")
            continue
        token, kind = asset.get("token"), asset.get("kind")
        if (not isinstance(token, str) or not token.startswith("@") or len(token.strip()) < 2
                or token != token.strip() or any(ord(c) < 32 for c in token)):
            add("error", "token", "Each binding needs an exact nonempty @token without control characters.")
            continue
        if token in inventory:
            add("error", "duplicate_token", f"Binding {token} is duplicated.")
        inventory[token] = asset
        if kind not in ("image", "video", "audio"):
            add("error", "kind", f"{token}: kind must be image, video or audio.")
        duration = asset.get("durationSeconds")
        if duration is not None and not number(duration):
            add("error", "duration", f"{token}: duration must be positive finite seconds.")
        if asset.get("role") == "master":
            masters.append(asset)
            if kind != "video":
                add("error", "master_kind", "An edit/extension master must be a video.")
        if asset.get("role") in ("first_frame", "last_frame"):
            role = asset["role"]
            if role in endpoints:
                add("error", "duplicate_endpoint", f"More than one {role} is bound.")
            endpoints[role] = asset
            if kind != "image":
                add("error", "endpoint_kind", "Frame endpoints must be images.")

    # Tokens are explicit, not extracted with a provider-specific regex: hosts
    # differ in token spelling and prompts can contain ordinary @ punctuation.
    used = plan.get("usedTokens", [])
    if not isinstance(used, list) or any(not isinstance(t, str) for t in used):
        add("error", "schema", "usedTokens must be an array of exact strings.")
    else:
        for token in used:
            if token not in inventory:
                add("info" if task == "rewrite" else "error", "unbound_token",
                    f"{token} is not in the supplied bindings; do not renumber it.")
        for token in inventory:
            if token not in used:
                add("warning", "unused_asset", f"{token} has no declared use; check attachment scope.")
    if task in ("edit", "extend") and len(masters) != 1:
        add("error", "master_count", "An edit/extension needs exactly one declared video master.")
    if task == "generation" and masters:
        add("error", "task_conflict", "A preservation master conflicts with generation; resolve task intent.")
    if task == "extend" and plan.get("direction") not in ("before", "after"):
        add("info", "extension_direction", "Clarify extension direction before setup.")

    settings = plan.get("settings", {})
    if not isinstance(settings, dict):
        add("error", "schema", "settings must be an object.")
        settings = {}
    duration = settings.get("durationSeconds")
    if duration is not None and not number(duration):
        add("error", "duration", "Requested duration must be positive finite seconds.")
    if task == "edit" and len(masters) == 1:
        master = masters[0]
        source_duration = master.get("durationSeconds")
        if source_duration is None:
            add("info", "unknown_master_duration", "Master duration has not been checked.")
        elif number(duration) and number(source_duration) and abs(duration - source_duration) > 0.001:
            add("warning", "edit_duration_conflict", "A new duration conflicts with master timing; do not silently regenerate.")
        if settings.get("ratio") and master.get("ratio") and settings["ratio"] != master["ratio"]:
            add("warning", "edit_ratio_conflict", "A new ratio needs an explicit edit/crop/regeneration decision.")
    if endpoints and plan.get("endpointRolesVerified") is not True:
        add("info", "endpoint_roles", "Verify actual host endpoint roles; prompt wording alone does not bind frames.")
    snapshot = plan.get("contextSnapshot")
    current = plan.get("currentContext")
    if snapshot is not None or current is not None:
        if not isinstance(snapshot, dict) or not isinstance(current, dict):
            add("info", "context_unknown", "Both snapshot and current context are needed to verify freshness.")
        else:
            for key in ("scope", "revision"):
                if snapshot.get(key) is None or current.get(key) is None:
                    add("info", "context_unknown", f"Context {key} is unknown.")
                elif snapshot[key] != current[key]:
                    add("error", "stale_context", f"Context {key} changed; recollect/rebind before modifying the draft.")

    # This profile is a dated direct-BytePlus snapshot, not a universal rule.
    # Do not select it for another host or when live schema differs.
    profile = plan.get("providerProfile")
    if profile == "byteplus-2026-10-25" and task != "rewrite":
        valid_assets = list(inventory.values())
        if task == "generation" and number(duration) and not 4 <= duration <= 30:
            add("error", "generation_length", "Requested generation duration is outside this profile's 4–30 second range.")
        if "last_frame" in endpoints and "first_frame" not in endpoints:
            add("error", "missing_first_frame", "This profile's last-frame mode also requires a first-frame image.")
        limits = {"image": 30, "video": 10, "audio": 10}
        for kind, maximum in limits.items():
            group = [a for a in valid_assets if a.get("kind") == kind]
            if len(group) > maximum:
                add("error", "asset_limit", f"{kind} count exceeds {maximum} for this profile.")
            if kind in ("video", "audio"):
                if any(a.get("durationSeconds") is None for a in group):
                    add("info", "duration_unknown", f"Combined {kind} duration is not fully checked.")
                total = sum(a["durationSeconds"] for a in group if number(a.get("durationSeconds")))
                if total > 30 + 1e-6:
                    add("error", "duration_limit", f"Combined {kind} duration exceeds 30 seconds.")
        if len(valid_assets) > 50:
            add("error", "asset_limit", "Total references exceed 50 for this profile.")
        if task == "edit":
            for asset in valid_assets:
                value = asset.get("durationSeconds")
                if asset.get("kind") == "video" and number(value) and not 4 <= value <= 30:
                    add("error", "edit_length", f"{asset['token']}: every video in this profile's edit request must be 4–30 seconds.")
            if len(masters) == 1 and number(masters[0].get("durationSeconds")) and 20 < masters[0]["durationSeconds"] <= 30:
                add("warning", "edit_recommendation", "Over 20 seconds is less recommended, not forbidden.")
    elif task != "rewrite":
        add("info", "provider_unchecked", "Provider-specific limits are not checked; use actual live host capabilities.")
    levels = {i["level"] for i in issues}
    status = "blocked" if "error" in levels else "needs_review" if levels else "checked_explicit_fields"
    return {"status": status, "issues": issues,
            "scope": "Explicit plan fields only; not prompt semantics, media quality or generation success."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", nargs="?", help="JSON plan path; omit or use - for stdin")
    args = parser.parse_args()
    try:
        if args.plan and args.plan != "-":
            with open(args.plan, encoding="utf-8-sig") as source:
                plan = json.load(source)
        else:
            plan = json.load(sys.stdin)
        result = check(plan)
    except (OSError, ValueError, UnicodeError) as exc:
        result = {"status": "blocked", "issues": [{"level": "error", "code": "input",
                  "message": str(exc)}]}
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 2 if result["status"] == "blocked" else 0


if __name__ == "__main__":
    sys.exit(main())
