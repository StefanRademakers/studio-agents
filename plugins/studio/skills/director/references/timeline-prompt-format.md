# Timeline prompt format (route V: straight to video)

Route V skips per-shot stills. A scene (or part of one) becomes one or more **clips**, each a
multishot video prompt with time blocks and bound references, for Seedance 2.5, MAGI-2, Muse Video
and Happy Wan / Happy Wan Prime (OpenArt or Higgsfield). The asset
sheets from stage 5 are still required: they are the bound references.

**Primary authority: the `studio:genai-helper` skill** (installed beside this one). Before
writing route V prompts read its `references/prompt-core.md`, `generation.md` and `lighting.md`;
add `shot-casting.md` when a source video or recast is involved, and `proven-prompts.md` when the
user supplies a prompt that worked (that prompt is the baseline: edit locally, never re-template).
The rules that matter most here:

- Minimum relevant references per clip, not the maximum the workflow allows. For a character sheet
  say what not to inherit (plain backdrop, turnaround pose; several views are one person).
- Positions relative to stable objects in the set, not only screen-left/right, because OTS
  reversals flip screen sides ("@dochter on the window side", "@vader by the door").
- Time ranges are contiguous pacing guidance, not frame-exact events.
- Lighting is a scene decision, asked once per scene: Stefan's usual is natural light and motivated
  practicals only, no fill, bounce, rim or added production light, faces may fall into shadow.
  Image character (photoreal, ARRI-like) is a separate choice; never paste a look paragraph into
  every block.
- Beyond the provider's limits: plan more clips; never silently drop story events.
- No claim that wording guarantees identity, acting or timing; judge the actual output.

**Wording authority: the rule file of the video model chosen in the intake**, in the
studio:genai-helper skill (same files as StoryBuilderOnline `server/prompt-skills/` and AINux):
`models/seedance-2-5/runtime.md` for Seedance 2.5, MAGI-2 and Muse Video, and
`models/happy-wan/runtime.md` for Happy Wan and Happy Wan Prime. Read its timeline, reference and
sound sections before writing route V prompts. The draft on the timeline has the same shape for
every model (below); only the final wording differs: Happy Wan gets an overview, a reference
mapping, an overall setup and `Shot N (0.0–5.0s):` entries with sound and dialogue inside each shot. This file decides the direction (which shots, which clip,
what each block shows); that runtime decides the final wording ("Improve video prompt" in the
composer, or the studio:genai-helper skill), which turns the `References:` lines into prose and keeps
every block boundary and token unchanged. Where the two differ, the runtime wins on wording.

## When a scene takes route V or route S

Decide per scene in the shot plan (column `Route`), propose, let the user overrule.

| Prefer route V (timeline) | Prefer route S (stills first) |
|---|---|
| Few people, all with approved sheets | A new face or prop that has no approved sheet yet |
| Continuous space, simple geography, one axis | Complex geography, a line cross, a precise reveal |
| Mood, walk, arrival, montage, environment, B-roll | Hero frames, product hero, poster or key art |
| Performance and timing matter more than composition | Exact composition matters (client approval, storyboard as contract) |
| Speed: the take itself is the storyboard | Hand contact, object handover, text on screen |

Mixed is normal: route S for the turn's key shots, route V for the rest of the scene. A shot can
also use an approved still as a true start frame inside a route V clip.

## Grouping shots into clips

- One clip = consecutive shots of one scene, same location, one continuous time. Never cut across
  a scene or location change inside a clip.
- Length: the model's duration limit is the real limit (Seedance 2.5 up to 30 s, Happy Wan up to
  45 s, per the composer's duration control). There is no documented maximum number of shots per
  clip: Stefan's 45 s / 13-shot Happy Wan clip ("De sleutel", 2026-12-08) worked. Default to one
  clip per scene up to the limit; split only when the piece is longer than the limit, at a beat
  boundary and never inside the turn, or when a real render shows drift.
- Reference limit: count the distinct tokens in the clip against the workflow's reference
  maximum. Over the limit, split the clip or merge object tokens into one object sheet.
- Prefer a clip boundary where the next shot is a hard size jump (insert, ECU) that is easy to
  regenerate on its own.

## Prompt shape (exactly what Framenux "Send In/Out to GenAI" produces)

```text
<Scene paragraph: STYLE + LIGHT + CAMERA blocks, axis and who is where. Once, not per block.>

0.0–5.0s: <shot spec: size, lens, angle, move>. <who is visible, screen position, gaze>. <action>. <end state>.
References: @dochter (character), @vader (character), @kamer (location)
5.0–9.0s: ...
References: @vader (character), @kamer (location)
```

Rules:

- Time blocks are seconds from the clip start, one decimal, contiguous, totalling the clip
  duration. Each block is one shot; a block boundary is a cut unless the text says the shot continues.
- No shot numbers in any text: not in the scene paragraph, a reference line or a block ("in shots 7 to 10", "until shot 4", "as in shot 2"). Shots are re-rendered alone or in small groups and are then numbered from 1 (Stefan, 2026-12-19: "we rerenderen ook seperate shots soms ... of b.v. het einde opnieuw"). Describe what is seen: "in every shot he is in", "intact until the ball breaks it". Restate a state an earlier shot caused (broken window, prop changed hands) in every later block that shows it.
- Each block stands alone: restate who is visible and where, because the model does not carry
  casting over a cut. Use token plus short anchor (`@vader, in his navy work jacket`) the first time
  a token appears in a block; never the full identity string when the sheet is bound.
- The `References:` line lists only the tokens visible or audible in that block, with roles.
  The Seedance prompt skill turns these into prose; keep them in the draft.
- One readable action per 2–4 s block; a 5–8 s block may carry two or three beats.
- Axis and eyelines are explicit in every block with people ("@dochter screen-left looking right").
  The OTS pair mirrors lens and distance, same as on route S.
- Dialogue: quote the line, name the speaker, keep the language. Default: no music.
- Camera: state the move or "locked". Do not add movement the shot plan does not have.
- Avoid clause only for a concrete risk (identity drift between shots, extra people, a cut inside a
  continuous shot).

## Landing in Studio

- **Markers are the shots** and set their times; blocks carry no time codes of their own.
- **Prompt Block**, one per shot, spanning that shot: only that shot's line (spec, staging, action,
  end state) plus the references that belong to that shot alone (see "Where references go").
- **Direction Block**, one per scene, spanning all its shots: the scene paragraph (STYLE, LIGHT,
  CAMERA, axis) plus the references shared by the shots (see below). Sent once, above the time
  blocks; its references are bound but do not appear in the per-shot `References:` lines.
- **Character callouts** only point out who is who on top of a filmed reference or animatic; their
  character sheets travel along. Not needed when the prompt blocks already bind the sheets.
- **Where references go.** Decide it per run (each run is its own generation), for every kind of
  sheet: people, location, props, wardrobe, style and state sheets (the same person wet, wounded,
  without skin).
  1. List for every asset the shots of the run that need it.
  2. Needed in two or more shots: bind it on the Direction Block. Needed in exactly one shot (an
     insert, one framing reference): bind it on that Prompt Block. Never in both places.
  3. Everyone present in the room goes on the Direction Block, even a person who acts in only one
     shot: wider shots show them. Binding people per Prompt Block leaves them out of the opening
     shots (seen 2026-12-22: two of four doctors missing from shot 1).
  4. Repeat the shared assets in the Direction Block of every run. Leave out an asset that would
     contradict the run (no normal sheet of a person in the run where he is already changed).
  5. An asset shared by only part of a run (a state sheet from shot 5 on): put a second Direction
     Block on its own Direction track over just those shots. Framenux binds its references to those
     shots only and heads its text `Shots 5–10 of 10:` (unit-tested, not yet seen live). Do not put a
     state sheet on the run-wide Direction Block: the earlier shots would get it too.
  6. Binding is not enough: every wider shot's line names who is visible and where they stand, and
     the Direction text says what each state sheet is, from which shot it applies, and that it is the
     same person, not an extra one.
- Do not create Location, Scene Info or References blocks: they are legacy (Clip > Legacy). Old
  timelines that use them still work.
- **Which shot a block belongs to** (prompt, direction and character alike): the block's centre lies
  in the shot, or the block covers at least half of the shot. A block that sticks out a little over
  a marker stays with its own shot. To use one block for two shots, span both or split it at the marker.
- Set In/Out over the clip's markers and use "Send In/Out to GenAI" ("Send Shot to GenAI" for the shot
  under the playhead, "... as Frozen Burst" for a cheap still per shot). Framenux builds the time
  blocks and the `References:` lines, so the timeline is the source; the text above is what you
  should expect to see in the composer.
- **Re-rendering a few shots** (say 5, 6 and 7): set In/Out over just those. Direction still travels
  when it belongs to at least one of them, so keep shot lines free of "as in shot 4": that shot is
  not in the prompt. With several Direction Blocks, one that covers only some of the shots sent is
  headed by them, counted within what is sent: `Shots 2–3 of 3:`.
- Doing this over MCP: `studio-scripting.md` has the one-call script.
- Choose the model in the composer; "Improve video prompt" applies that model's own prompt skill
  (Seedance 2.5, or Happy Wan since 2026-12-19). No paid generation without the user's explicit request.

## Self-check

- Every clip within one scene and location, under the model's duration and reference limits.
- Blocks contiguous and totalling the clip; every block has visible people, positions and gaze.
- Every token exists in the bible and has an approved sheet; none is invented. In Studio, use the composer's actual bound tokens (e.g. `@image5`), or have the reference renamed to the bible token, before handoff: an unbound token is only text.
- The turn sits whole inside one clip, or its key shot goes route S.
- References placed by "Where references go": `prompt.read` on the first shot, on one wide shot and on
  each run lists every person who should be in the room, in the references and in the text.
