# Examples and a portable brief

These are patterns, not mandatory templates, pre-bound assets or performance guarantees. Use the user's actual language, tokens and choices. Never invent an attachment just to complete an example.

## Starting without a clear task

"Wat wil je maken of veranderen? Bijvoorbeeld een nieuw shot, een personage vervangen met behoud van acting, de omgeving veranderen, product/kleding aanpassen, een andere stijl, spraak/lip-sync, of een shot verlengen. Je kunt ook gewoon je idee beschrijven. Als je in Framenux werkt, kan ik op jouw verzoek de huidige scène erbij pakken."

After they choose replacement, ask only unresolved decisions: which subject/target, whether clothing is preserved, and whether original speech/performance remains. If already specified, proceed without repeating the questionnaire. Ask about a location reference only when changing the location and a specific visual identity is needed; a text-defined new environment does not always require an image.

## Recast while keeping source acting

Assume the real host has confirmed @video1 as master and @image1 as the target character sheet. User wants source wardrobe and source speech retained:

Use @video1 as the sole editing master. Replace only the seated speaker with the character defined by @image1, adopting that character's facial features, hair and body proportions while retaining the source speaker's wardrobe. Do not inherit the sheet's pose, expression, lighting or background.

Inherit the source performance throughout: expression progression, gaze, speech movements, pauses, gestures and interaction timing. Keep the original camera, framing, cuts and environment. Preserve the other subjects and the original dialogue and ambience. Integrate the replacement with the scene's available light, natural shadows, contact and occlusion, without added fill or separation light.

This is a desired edit contract, not proof of exact frame alignment. Check returned timing and performance. If generated audio is disabled, omit instructions to generate/preserve audio from the submitted prompt as appropriate, keep visible speech inheritance and record restoring the original source sound in the separate sound plan.

## Replace the environment as well

With a confirmed environment reference, add a scoped role such as: "Use @image2 only for the new room's architecture, materials and available-light direction, not its people. Replace the room while preserving performer blocking, relative scale, camera path and interaction timing. Adapt grounding, reflections and cast shadows coherently to the new space."

Do not simultaneously demand untouched source actor pixels if the new environment requires a changed natural illumination. Ask whether exact source lighting or coherent new-scene integration has priority when this materially changes the result.

## Simple text-only shot

"Een verlaten houten aanlegsteiger aan een stil meer in de vroege ochtend. Lage nevel drijft langzaam boven het water terwijl kleine rimpels tegen het hout lopen. Een vaste, brede compositie in zacht natuurlijk ochtendlicht; alleen water en verre vogels zijn hoorbaar."

No invented reference tokens, mandatory four-beat sequence or API settings. If the user supplied other details, preserve them instead of replacing their idea with this example.

## Multi-character and voice mapping

State each assignment separately: source subject A → target reference A; source subject B → target reference B; dialogue speaker A → its intended words/audio; speaker B → its own. Source screen-left/right alone may be ambiguous after a cut: use stable scene positions or authored character roles. Two views of the same person may jointly define one identity; they do not create two people. New dialogue and exact source lip movement can conflict: agree on timing authority before setup.

## A new chat should not need the old conversation

When asked to save/share a recipe or prepare a new-chat handoff, provide a compact brief containing:

- Goal, selected task/provider/workflow and intended changes.
- Invariants, source-master identity and captured In/Out range.
- Actual asset IDs and exact token-to-semantic-role mapping, plus collection/export receipt IDs when available.
- Requested settings versus verified settings; the context scope/revision at capture.
- Exact dialogue/audio plan, final prompt and unresolved decisions.
- What has actually been collected, prepared, reviewed or generated, including coverage limitations.

Do not include credentials, signed media URLs, private customer content beyond what sharing requires, or claims that temporary files persist. If asked for a file, save only to the requested authorized destination. On resume, rediscover the connection and verify current scene/context and bindings; receipt IDs are not permission to edit a different project. A prompt-only handoff can omit app fields entirely. An editable recipe is a brief, not a guarantee of identical future model output.
