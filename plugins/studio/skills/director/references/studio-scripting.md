# Studio by script: land a scene in one call

Only when the user asks to put the work into Studio. This file is about speed, not about what to
write: the shot lines, direction paragraph, tokens and roles come from the production run unchanged.

## Why a script

Each separate MCP call costs a model turn. A twelve-shot scene is over thirty calls done one by
one; as one `run_python` script it is one call. Measured on a ten-shot task: 22 calls against 1,
about seven times faster. Use a script for anything with more than a few steps. Keep single calls
for looking (`query_api`, `get_context`) and for one small change.

## Check first (once per session)

1. Connect as in `studio-handoff.md` §1.
2. Look at the `run_python` tool schema. It has an `execution` field: use `execution: "live"`.
   It has none: the installed MCP is older, use the fallback below.
3. `run_python` needs an agent the user registered (Studio/Framenux menu AI > Register AI Agent).
   When `run_python` is refused for lack of that registration, say so once, in one line, and use
   the fallback. Never work around it.
4. `list_apis` gives the application ids (`framenux`, `scriptnux`, `genai`, `medianux`,
   `characters`, `threednux`) and every command with its effect (`read`, `edit`, `io`,
   `paid-submit`). The live catalog wins over anything written here.

## The script language in ten lines

```python
from mediavibe import app, return_value
state = await app.command("editor.state")            # framenux is the default application
script = app("scriptnux"); genai = app("genai")      # other applications, same calls
scenes = await script.query("scenes")                 # queries read
async with app.transaction("One Undo step"):         # several native timeline commands, one History entry
    await app.command("timeline.marker.create", ...)
return_value({"anything": "json"})                    # what comes back to you
```

- Live calls run at once and return their result, so a later line can use an earlier answer.
- `dryRun: true` on the request tries everything without changing anything. Do a dry run first
  when the script is new, then the real run.
- A failure stops the script; calls before it stay (the result says so). The user can Undo.
- One script has 30 seconds. Never wait for a render inside a script.
- Times: seconds are fine for blocks (`startSeconds`, `durationSeconds`, `endSeconds`), they snap to
  frames. Markers take `tick`, In/Out takes `timelineFrame`; derive both from `editor.state`
  (`timebase`, `frameRate` as a fraction), as below. Tenths of a second are kept; do not round to
  whole seconds.

## Paid generation

A script cannot generate by accident: a `paid-submit` command is refused unless the request sets
`paidSubmitLimit`. Set it only when the user explicitly asked for those generations, to the number
they asked for; one clear request may cover a batch ("render these ten shots" → 10). Without that
request the rule of this skill stands: prepared, never generated.

## Land one scene on the timeline

Fill `DIRECTION`, `SCENE_REFS` and `SHOTS` from the shot prompt list and run it. Verified in the app:
5 calls, 2 History entries ("Land scene 1", "Add 4 Blocks"). References are identities
(`providerId`, `assetId`, `name`) of sheets that exist in the project, found as in
`studio-handoff.md` §3.2, plus the bible `token` and `role`.

```python
from mediavibe import app, return_value

SCENE_START = 0.0          # seconds on the timeline where the scene begins
DIRECTION = "STYLE: naturalistic 35mm. LIGHT: low warm practicals. CAMERA: handheld, eye level. Axis: A left, B right."
# Assets needed in two or more shots, and everyone in the room, go on the Direction Block
# (timeline-prompt-format.md, "Where references go"). Only a one-shot asset goes on its Prompt Block.
SCENE_REFS = [{"providerId": "characters", "assetId": "loc-kitchen", "name": "Kitchen", "token": "@kitchen", "role": "location"},
              {"providerId": "characters", "assetId": "char-anna", "name": "Anna", "token": "@anna", "role": "character"},
              {"providerId": "characters", "assetId": "char-ben", "name": "Ben", "token": "@ben", "role": "character"}]
SHOTS = [  # (seconds, shot line, references needed by this shot alone)
    (3.0, "Wide. @anna enters and stops at the table; @ben stays at the door behind her. Ends looking at the letter.", []),
    (2.5, "Close on @letter in her hands. Ends as she folds it.",
     [{"providerId": "characters", "assetId": "prop-letter", "name": "Letter", "token": "@letter", "role": "prop"}]),
    (4.0, "Medium two-shot. @ben comes up behind her. Ends on his face.", []),
]

state = await app.command("editor.state")
timeline = state["timelineId"]
fps = state["frameRate"]["numerator"] / state["frameRate"]["denominator"]   # frame rate is a fraction
frame = lambda seconds: round(seconds * fps)
tick = lambda seconds: round(frame(seconds) * state["timebase"] / fps)

starts, at = [], SCENE_START
for seconds, _, _ in SHOTS:
    starts.append(at); at += seconds
end = at

async with app.transaction("Land scene 1"):          # one Undo step
    for index, start in enumerate(starts):
        await app.command("timeline.marker.create", timelineId=timeline, markerId=f"sc01_sh{index + 1:02d}",
                          tick=tick(start), label=f"Shot {index + 1}")
    await app.command("timeline.marker.create", timelineId=timeline, markerId="sc01_end", tick=tick(end), label="End")
    await app.command("timeline.export-point.set", timelineId=timeline, edge="in", timelineFrame=frame(SCENE_START))
    await app.command("timeline.export-point.set", timelineId=timeline, edge="out", timelineFrame=frame(end))

await app.command("blocks.create", blocks=[
    {"kind": "direction", "prompt": DIRECTION, "references": SCENE_REFS,
     "startSeconds": SCENE_START, "endSeconds": end},
    *[{"kind": "prompt", "prompt": line, "references": refs, "startSeconds": start, "durationSeconds": seconds}
      for start, (seconds, line, refs) in zip(starts, SHOTS)],
])

blocks = (await app.command("blocks.list"))["blocks"]         # read back, never trust the acknowledgement
try:                                                          # needs the GenAI panel (Studio); absent in standalone Framenux
    draft = await app.command("prompt.read", mode="multishot")   # what Send In/Out to GenAI would deliver
except Exception as reason:
    draft = f"not available: {reason}"
return_value({"blocks": [{"kind": b["kind"], "shots": b.get("shots"), "references": [r.get("token") for r in b.get("references", [])]}
                         for b in blocks], "draft": draft})
```

Read the result: every prompt block lists exactly its own shot, the direction block lists all shots
of the scene, and every block carries the tokens you meant: shared assets and the whole cast on the
direction block, one-shot assets on their own prompt block. In `draft`, the first shot and the widest
shot reference and name everyone who should be in the room. `draft` is the text "Send In/Out to
GenAI" would deliver; compare it with the timeline prompt you wrote
(`timeline-prompt-format.md`). Report markers, blocks, tokens and that nothing was generated.

Variants:
- **A multishot prompt that already exists as text:** one call does the whole landing,
  `await app.command("prompt.import", prompt=TEXT, references=[...], startSeconds=0)`. Per-shot
  roles are thinner this way; prefer the script above for a production run.
- **Model settings travel with the Direction block.** Give `generation` its `parameters` too (for example
  `aspectRatio`, `resolution`, `generateAudio`), copied from the composer the user approved. Then
  "Send In/Out to GenAI" restores them; without them the composer keeps whatever it had.
- **Several scenes:** loop over the scenes in the same script, with `SCENE_START` moving on.
- **Change, not create:** `blocks.list` for the `clipId`s, then `blocks.update` with
  `edits: [{clipId, prompt?, references?, start?, length?}]`.
- **Fill the composer from the timeline:** `await app.command("prompt.send", mode="multishot")`. It
  never submits.

## From script to composer in one run

When the scene lives in Scriptnux (`scriptnux.md`) and the composer must be filled, one script can
read the scene, select the workflow, attach the sheets, read the bound tokens and write the prompt:

```python
from mediavibe import app, return_value
script, genai = app("scriptnux"), app("genai")
scene = await script.query("scene", number="12")                  # read only; the creative work is yours
await genai.command("workflow.select", ...)                        # arguments from the live schema
await genai.command("references.attach", ...)
bindings = await genai.query("reference-bindings")                 # Studio names tokens: @image1...
# write PROMPT with the bound tokens here, then:
await genai.command("composer.configure", ...)
return_value({"bindings": bindings, "context": await genai.query("context")})
```

The arguments of the `genai` commands come from the live schema and the procedure in
`studio-handoff.md` §2 to §4; only the transport changes. The script cannot write your prompt for
you: read the scene first in one call when you still need to direct it, then run the script.

## Fallback: no Python or an older MCP

The same commands, one call each:
`execute_api {instanceId, api: "framenux", command: "blocks.create", arguments: {blocks: [...]}}`
(or `execute_marker_operation` on an older server), `timeline.marker.create` and
`timeline.export-point.set` through `execute_transaction` as one step. `blocks.create` already takes
the whole scene in one call, so the fallback is three calls, not thirty.
