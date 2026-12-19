# Shot-scoped casting and frame-position language

Use this guidance when the source has cuts, shot-specific assignments, reused performers, or target coordinates. Keep simple work simple: one unambiguous shot can be handled directly in prose. Do not force a ledger, Python, arbitrary subdivisions or extra questions on unrelated prompt work. Detect these cases from the actual data; do not require the user to announce that an actor plays multiple roles.

## Preserve the source of truth

Do not confuse a global role-switch reminder with shot-level assignments. If the candidate already maps every occurrence by time block, report that coverage as present. A successful baseline may additionally call out the actual reused performers (for example one source woman in two roles); preserve that reminder when revising it, without claiming its absence proves the cause of a failure. Keep explicit replacement of cropped hair/clothing and foreground counterparts where the baseline supplies it.


Keep the raw per-shot context separate from the derived prompt. For a Framenux range, retain timeline/range/timebase, shot number and ticks, original action/dialogue, each authored character ID/name, its own sheets and target point. Scene-wide references identify available assets, not which source person plays them throughout the scene. Explicit user corrections may override an assignment; record the correction rather than silently changing the snapshot.

For complex recasting, make a compact working ledger with one row per **shot + source-subject occurrence**: original assignment, target identity/sheet IDs, identification evidence, natural source-subject description and intended prompt block. A source slot is local to its shot, not a persistent actor identity. Reusing a sheet is fine. Reusing an actor-to-role assumption is not. Count and account for every authored occurrence; missing, extra, merged or swapped assignments need review. Do not create new cast members just because an action mentions an offscreen listener.

For a range movie, derive relative boundaries from `(tick - range.start) / timebase`, using the actual clipped shot boundaries. Keep ticks internally; round only for readable prompt text, consistently at shared boundaries. Never concatenate each shot's zero-based local prompt as if all shots began at zero. Preserve gaps if present; do not invent continuity or silently stretch the source to a rounded duration.

## Convert coordinates into identification, not choreography

1. Confirm the coordinate convention from the host/context. For Framenux's image-space target points, screen-left/right refer to the viewer's frame, not the character's own left/right. Never infer depth from the vertical coordinate.
2. Inspect the corresponding shot/frame and callout's target endpoint, not the label box position or the grid cell's position. Use original frame coordinates, not coordinates across the whole collage; account for letterboxing/cropping when it affects interpretation.
3. Describe the intended visible source subject naturally: "the curly-haired source man in the left foreground", "the source woman on the right", or "the woman walking toward the equipment" when those attributes/actions are actually evidenced. Spatial or visible relational cues distinguish people; do not guess real identity, unseen wardrobe, body position or actions from a name/point alone.
4. A point on a head, torso, hand or frame edge does not mean the entire person stands in that region. Avoid literal "upper-right person" if the point merely lands on a face. Near-center points can be "near the center"; use left/right only when it meaningfully distinguishes the intended subject. No universal numeric binning is required.
5. If the point misses a person or conflicts with the image, preserve the authored character and flag the location cue as uncertain. Use another clear authored/visual cue if it resolves the subject; otherwise ask a narrow question for that shot. A sampled frame may precede an entrance, so inspect another frame when available rather than inventing or deleting the person. Lack of images does not block a useful text-only rewrite: state the positional interpretation is unverified and avoid claims about visual appearance.

The final production prompt uses the natural description, not `target at (x%, y%)`, raw IDs or diagnostics. Preserve the source framing and position unless the user explicitly requests a move. A global list can define what each character reference looks like, but the **time block determines which source subject receives it**. Use exact host/user tokens only when known; otherwise character names are sufficient for a text draft.

## Compile and crosscheck

For each time block, specify the source subject(s), their target characters and the relevant real reference tokens when bound. Retain the original action/dialogue and master performance authority; don't author a new performance to explain the recasting. Don't inherit identity from the source when identity is intentionally changed.

Example with named references rather than invented tokens:

> 13.71–15.75s: Replace the curly-haired source man in the left foreground with Alan, using Alan's character reference. Replace the source woman on the right with Britney, using Britney's character reference. Preserve the original interaction, positions, dialogue and performance timing.

This is an example, not a universal cast or timing template. An earlier shot may assign that same man to Santiago; another shot may assign that same woman to Alan. Do not turn their changing roles into an in-shot morph unless explicitly requested.

Before claiming content checked, compare the **final prompt itself** against the original shot rows: boundaries, every source-subject assignment, correct character/sheet/token, dialogue speaker, action, omissions and extra subjects. Review spatial descriptions against available frames. Verify every role change rather than trusting a derived global summary. A ledger copied from the proposed prompt is not independent evidence.

The optional [shot_casting.py](../scripts/shot_casting.py) reads raw Framenux metadata and compares explicit planned rows against it. It checks coverage, ticks, character IDs and sheet IDs, and rejects raw coordinate wording in supplied descriptions. See [preflight.md](preflight.md) for usage. It cannot establish that a description identifies the right visible person or that the final prose follows the plan. Perform that semantic crosscheck separately; do not fabricate a success flag.

Report these separately when relevant: context captured; explicit casting fields checked; final prompt checked against metadata/images (with unresolved shots named); technical composer prepared; generated output fidelity not tested. A successful `generation.prepare` or token check establishes neither casting correctness nor acting preservation. Uncertainty in one shot should not erase confirmed work or block unrelated drafting.

