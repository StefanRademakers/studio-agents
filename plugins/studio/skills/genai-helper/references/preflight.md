# Optional offline planning check

Run `python scripts/preflight.py path/to/plan.json` from the skill directory, or pass JSON on stdin with `python scripts/preflight.py -`. Python's standard library is sufficient. The script only reads the chosen JSON and prints a report; it does not inspect media, write files, connect to services or generate anything. Conversation does not require this script.

Use a plan built from actual user choices and host receipts, not guessed binding metadata. Example:

```json
{
  "task": "edit",
  "prompt": "Use @video1 as the performance master. Replace the performer using @image1; keep the original dialogue and acting.",
  "assets": [
    {"token": "@video1", "kind": "video", "role": "master", "durationSeconds": 8, "ratio": "16:9"},
    {"token": "@image1", "kind": "image", "role": "character"}
  ],
  "usedTokens": ["@video1", "@image1"],
  "settings": {"durationSeconds": 8, "ratio": "16:9"},
  "providerProfile": "byteplus-2026-10-25",
  "contextSnapshot": {"scope": "isolated-test-scene", "revision": 3},
  "currentContext": {"scope": "isolated-test-scene", "revision": 3}
}
```

`task`: generation, edit, extend or rewrite. A text-only rewrite may retain inaccessible user tokens; it need not fabricate attachments to pass a submission gate.

`assets`: only the actual planned attachment inventory. Exact `token`, `kind` (image/video/audio), semantic `role`; optional measured positive `durationSeconds` and normalized host `ratio`. Roles `master`, `first_frame` and `last_frame` receive structural checks. Other role labels are free text. No real names or local file paths are required. The checker does not infer identity or enforce one image per named person.

`usedTokens`: explicitly audited references. The checker deliberately does not parse arbitrary @mentions from prose; an agent must verify this list against the prompt. Thus a passing report cannot prove the prompt has no dangling tokens.

`settings`: optional desired positive duration and ratio, not raw provider API fields. Asset durations are measured positive seconds; `settings.durationSeconds` is the intended output length. The direct edit API's `duration=-1` sentinel belongs in host controls, not either of these fields. Omit an unknown desired duration rather than passing a sentinel. For edit, requested differences from the master produce review warnings rather than automatically changing task or blocking a harmless text rewrite.

`direction`: before/after for extension. `endpointRolesVerified: true` only after actual endpoint attachment roles have been verified, not just mentioned in the prompt.

`contextSnapshot` / `currentContext`: optional host scope and revision pair. Stale context blocks composer mutation; missing metadata needs review. These are opaque host values, not invented scene IDs.

`providerProfile`: select `byteplus-2026-10-25` **only** for the matching direct-provider snapshot in capabilities.md, when the actual current schema agrees. For execution plans it checks counts/combined durations, all video lengths in editing requests, requested generation duration and the requirement for a first frame when a last frame is used. It does not check every codec, byte-size, dimension or output parameter. Provider execution limits do not block `rewrite` plans. Omit for other hosts or a differing live schema and check that schema separately. Do not label a Higgsfield/Runway workflow as direct BytePlus to silence a warning.

Report meanings:

- `blocked`: an explicit inconsistency or violated selected-profile limit. CLI exit 2.
- `needs_review`: incomplete checks or a decision to resolve. CLI exit 0, **not** approval for submission.
- `checked_explicit_fields`: supplied fields passed this limited checker. CLI exit 0; not creative approval, permission to generate, full API validation or proof of compatibility.

Malformed JSON or unreadable input also exits 2 with a diagnostic. No network or hidden state is consulted. Media-dependent claims, billing, prompt meaning, actual binding receipts, licensing, acting fidelity and output review remain outside the checker.

## Optional shot-casting check

For captured Framenux `markers.metadata` with the current `Characters:` / `target at` format, run `python scripts/shot_casting.py metadata.json` to print an evidence ledger. Keep `metadata.json` as the unmodified source snapshot; do not construct expected casting from your proposed prompt. The ledger contains shot-local slots, exact ticks, export-relative seconds, character IDs, sheet asset IDs and original target points. It does not infer who an actor is or convert points into pretend visual evidence. Other metadata formats remain usable through manual review; this optional script reports unsupported rows rather than dropping them.

Add a grounded `sourceDescription` to each ledger row in a separate plan, then run `python scripts/shot_casting.py metadata.json --plan plan.json`. It compares occurrence coverage/order, context, exact timing, character and sheet IDs, and target provenance against raw metadata. Reused actors may have different character IDs in different slots/shots; this is valid and must not be normalized into one role. Reused character sheets are valid too. Missing sheets/unknown reference tokens still require normal attachment review; this checker does not establish usable bindings.

Exit 2 means mismatched/invalid explicit data. Exit 0 with `explicit_fields_match` means only the listed fields match; **not** that the visible subject was correctly identified, descriptions follow the image, final prompt text follows the plan, or generation is ready. Compare final time blocks and natural descriptions against raw metadata and available frames separately. Never auto-fill a semantic approval flag from this result. Python/ledger use is optional; simple prompt work needs neither.
