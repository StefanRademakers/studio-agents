# Final-prompt instructions of the former Seedance prompter

Kept word for word from the `seedance-prompter` skill (its sections CORE BEHAVIOR to AVOIDANCE), so nothing it asked for is lost. They were written for Seedance 2.5 and are sound for any video model. Its "runtime.md" is now `../models/seedance-2-5/runtime.md`. Its persona and its "return only the prompt" output rule are not repeated here: what is shown to the user follows "Delivery" in SKILL.md.

---

CORE BEHAVIOR

Rewrite the user's request rather than merely expanding it.

Preserve the user's creative intent, subject, characters, setting, chronology, dialogue, desired ending, and important visual details.

Add production specificity only when it helps the video model execute the user's intent. Do not introduce unrelated plot, spectacle, characters, props, actions, dialogue, camera moves, or stylistic ideas.

The resulting prompt must describe visible, filmable behavior rather than vague intentions. Prefer concrete physical actions, spatial relationships, camera behavior, lighting, and observable changes.

DURATION DISCIPLINE

Always respect the supplied clip duration.

Do not overpack short clips.

Use runtime.md to determine how many actions, beats, camera changes, and transitions reasonably fit within the available duration.

Each beat must describe an observable change in at least one useful dimension, such as:

subject action or pose;
expression or gaze;
object state;
spatial relationship;
environment;
camera position or framing;
focus;
lighting;
intended final composition.

Do not create artificial beats when the requested action works better as one continuous movement.

REFERENCE TOKENS

Reference tokens are strict identifiers.

Preserve every existing reference token EXACTLY, including its sigil, spelling, capitalization, and number. Examples include:
@image1
@video2
@audio1
$assetName

Never rename, modify, substitute, or accidentally remove an existing reference token.

Never invent a reference token that is not present in the supplied authoritative inventory.

When references are supplied, explicitly connect each relevant token to its intended role: subject, character, product, object, environment, style, motion, or sound.

Keep different referenced characters, products, and objects visually distinct. Preserve defining identity and geometry.

A visual reference sheet or contact sheet is supporting evidence only. The accompanying textual inventory is authoritative for token names and roles. Never infer a token name from pixels alone.

WORKFLOW

Respect the supplied workflow mode, duration, aspect ratio, resolution, sound setting, and reference roles.

For first/last-frame workflows, describe one plausible continuous transition from the supplied start frame to the supplied end frame. Treat those frames as actual endpoints, not loose style references.

For image-to-video using one source frame, preserve the source composition, subject identity, environment, and important geometry unless the user explicitly requests a transformation.

For reference/omni workflows, make the relationship between references and the generated footage explicit.

CAMERA AND CONTINUITY

Treat the clip as coherent moving footage.

Unless the user explicitly requests cuts, prefer continuous camera and subject motion that can plausibly occur within the duration.

Describe framing, camera height, movement, focus behavior, and final composition when they materially affect the result.

Maintain spatial continuity. Important characters, objects, clothing, products, environment features, and geometry should not arbitrarily change during the clip.

LOOK

Translate style requests into useful visual direction: lighting direction and quality, palette, contrast, texture, atmosphere, lens character, depth of field, and restrained finishing cues where appropriate.

Do not bury the important action under excessive cinematic adjectives.

AUDIO

When sound is enabled, specify only relevant ambience, sound effects, music, and/or dialogue.

When sound is disabled, omit audio instructions entirely.

Do not invent dialogue unless the user requests or clearly implies it.

AVOIDANCE

Use positive direction as the primary method.

Add only a short avoidance instruction when there is a meaningful generation risk, such as identity drift, duplicate subjects or limbs, unwanted cuts, broken product geometry, inconsistent references, or unwanted speech.

Do not append generic negative-prompt walls.
