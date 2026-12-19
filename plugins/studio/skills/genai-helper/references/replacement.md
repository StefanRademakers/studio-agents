# Replacement and preserving acting

The first decision is whether the source take is the master or merely inspiration. For a take whose acting must survive, recommend a real edit workflow and identify exactly one source master. Prompt instructions express desired inheritance; they do not prove the output preserves it.

## Character replacement

When the user provides a successful replacement prompt, preserve its working replacement language and shot blocks; use [proven-prompts.md](proven-prompts.md). Do not reduce concrete instructions to name/token equations merely for tidiness. Do not impose shorter clips, staged passes or a different workflow solely because one combined render failed; the user's demonstrated successful scope remains valid.

State the replacement positively and explicitly near the opening: fully replace the specified source performers' faces/identities and, when requested, complete clothing with the assigned reference characters. Keep this separate from what the source preserves: acting, body mechanics, eyelines, timing, camera and sound. Avoid a vague "change the cast" followed by dominant preservation language.

Use the official skill's movement-slot approach when the replacement substantially changes the source subject: the target takes over the original subject's entrances, paths, speed, contact and occlusion timing; the original face/body appearance and source clothing do not remain where replacement is requested. Do not interpret a changed gender, build or outfit as a reason to preserve the old performer. Adapt the motion to the target anatomy while keeping the recorded event and spatial relationships. This is a supported editing formulation, not evidence of guaranteed pixel or frame equality.

Close the edit scope explicitly: list what changes and what genuinely stays. For a whole-scene recast plus environment change, do not add a blanket "keep the source people and background unchanged" fallback. Preserve the specified camera/performance/audio dimensions and any unaffected props only where compatible with the requested replacement. Avoid long preservation lists that dilute the actual replacement objective.

For each target character, bind the real token to a concise appearance description grounded in an inspected sheet or authored description (for example hair, glasses and distinctive wardrobe). Do not invent unseen attributes. Make clear that source garments identify the person to replace and are not retained garments. Where useful, explicitly distinguish complete replacement from blending the source face or clothes with the target. This is a prompting contract, not a fidelity guarantee.

Resolve source-subject to target-identity mappings individually. Use authored names/IDs or confirmed subject descriptions; do not guess real identity. For multiple characters, distinguish their source roles and screen/spatial relationships without introducing new people. Ask which clothing should win when source and target differ.

For cuts, actor reuse or authored per-shot casting, use [shot-casting.md](shot-casting.md). The same source actor may play different characters in successive shots, and the same character may be portrayed by different actors. Re-evaluate every shot rather than propagating an earlier appearance-to-character rule. A global character-to-reference inventory remains useful, but cannot replace the shot-specific source-subject assignments.

Organize the edit as:

1. Which source video is edited, and precisely which source subject changes into which target.
2. What target references define (face/body/hair/wardrobe as chosen), excluding incidental pose, expression and backdrop.
3. What the source controls: performance progression, reaction timing, pauses, gaze, gestures, body mechanics, contact/occlusion, camera and shot sequence, except for explicit changes.
4. What remains untouched, including other subjects and background unless they also change.

Do not write a new beat-by-beat acting plan from memory. If key moments have been observed and matter, mention a few critical conditions; otherwise use master inheritance. A grid cannot establish continuous blink, breath or lip timing. When recasting, target identity is deliberately allowed to change; never simultaneously demand the original face remain.

## Scene/background replacement

Separate environment geometry/look from actor performance. Specify whether only the background changes or foreground surfaces, contact props, reflections and cast shadows must adapt too. Keep performer scale, position, grounding, occlusion, camera and intended acting; permit physically necessary integration changes. Avoid claiming that every actor pixel stays unchanged while radically changing illumination. Use naturally motivated available light; no added fill/separation light for this user's default.

Keeping the source environment needs no separate location reference. Changing it can use supplied location media or text. If an environment asset contains people, explicitly limit its contribution to the intended location. A whole-scene change is not simply a static backdrop pasted behind the actor.

## Products, props and wardrobe

Bind design separately from placement and performance. Preserve grip, hand contact, occlusion, scale, motion and material response. Decide what labels/logos must survive; do not inherit blanket no-text rules. A target-look frame can help demonstrate integration, but it is not mandatory, is not automatically a first-frame endpoint and is never generated without separate authorization. For wardrobe changes, describe the source subject without locking the garment being replaced.

## Restyle

State whether subjects AND environment change medium. Preserve choreography/composition as desired, not photographic surface detail that conflicts with the style. Noir/photoreal transformations need not remove all photographic detail. A restyled look frame can support continuity; do not promise it forces exact motion or make every shot require an extra paid image.

## Combined changes and variants

Do not forbid combinations categorically. For a complex change, propose a single coherent edit or staged passes with their drift/cost trade-off. If editing and extending, edit first when the changed identity/environment must continue; then extend the returned master. Variants usually share the original source and binding contract; a chain uses the preceding output intentionally. Writing four variants is not approval for four renders.

## Duration mismatches

Before returning a take to an NLE, measure actual duration/FPS/frame count and compare meaningful events. The official docs describe small edit-duration loss and a frame-count workaround; do not turn it into an untested universal fix. If authorized tests establish a working input conform, do it to a derivative with a recorded mapping, never by trimming or retiming the timeline silently. Do not switch to reference generation solely to hide a timing error: that changes the preservation contract.

