# Scene lighting, atmosphere and image character

## Ask when the scene choice is missing

Before finalizing a creative shot/scene prompt, check the current brief, conversation and authored context for a lighting choice. If none has been discussed, ask one short question, preferably with any other unresolved creative questions:

> Welk licht wil je voor deze scène: alleen natuurlijk licht en gemotiveerde practicals, zonder extra fill of bounce, zoals meestal bij ons? Welke bronnen horen erbij, of wil je het bronlicht behouden?

Adapt the question to what is known. If confirmed overhead fixtures are already part of the scene, ask about using those rather than asking the user to name them again. A sampled image can suggest a visible fixture; it does not prove the actual source direction, time of day, exposure or creative intent. Do not infer a lighting decision from a location name alone. The user's general preference supplies a useful proposal, not scene-specific confirmation.

One answer can cover all shots of the same scene. Ask again only for a meaningful unresolved change (different location/time, conflicting source/reference light, or a new requested mood), not at every cut or minor rewrite. Explicit "keep the original lighting", "window light only" or an already established scene look answers the question. A factual answer, context collection, casting audit or narrow text correction does not require a lighting interview. If the user explicitly asks for an immediate draft or no questions, provide it with a brief stated lighting assumption outside the prompt, without pretending the assumption was confirmed; do not block unrelated work.

## Compile the chosen light, not a generic beauty setup

- Use only the selected and evidenced/proposed sources: e.g. daylight from actual windows, an existing ceiling fixture, a screen or practical lamp. A practical is a motivated light belonging to the scene; it is not permission to add off-camera production illumination. For natural-only choices, omit artificial practicals entirely.
- For this user's usual look, allow uneven illumination, falloff and natural shadows around eyes, below brows and along faces. Faces may enter shadow; do not add a face-tracking key, fill, rim light, artificial separation or bounce setup merely to keep performers bright.
- Maintain background detail where the chosen sources/exposure plausibly allow it. Do not demand every face and corner remain equally exposed or claim dark areas must be artificially lifted. "No added bounce lighting" excludes a lighting setup, not naturally reflected environmental light.
- Describe pools of overhead light only when overhead sources and a path through them are actually supported by the scene/choice. Do not invent movement for a static shot, or turn a daylight exterior into a ceiling-lit interior to match an example.
- For preservation edits, retain the source lighting if that is the chosen authority. A replacement environment can require changed shadows/reflections; do not simultaneously promise unchanged illumination and an incompatible new source arrangement. Resolve the actual creative conflict, not by silently overriding the user.

Use a scene-wide paragraph when it clarifies several time blocks, or a short sentence for a simple shot. `ENVIRONMENT, LIGHTING AND ATMOSPHERE` is an optional heading, not a mandatory template. Fill real source descriptions in prose; never deliver `{XXX}` placeholders.

Example **only for an approved interior with overhead practicals**:

> Use only the existing overhead practical fixtures to motivate the lighting. As the characters walk, their faces pass through uneven pools of light, with natural shadows around the eyes, beneath brows and along the sides of their faces. Retain background detail where the practical light reaches, without evenly illuminating the room. No fill lights, added production lights or added bounce lighting. Faces may fall into shadow.

## Image character is a separate choice

Photorealism, ARRI Alexa-like image character, depth of field, saturation, skin texture and highlight roll-off describe a desired look, not which light sources are allowed. Preserve them when requested; don't impose that look on every style or ask a camera-brand question when it is irrelevant. Do not imply the generated image was physically captured on that camera. Keep source focus/depth for a preservation edit unless a change was requested.

The user's example can be expressed, when selected, as "Photorealistic, with ARRI Alexa-like image character, natural depth of field, restrained saturation, realistic skin texture and gentle highlight roll-off." Stable identities, wardrobe and architecture remain applicable continuity constraints, except where the user explicitly wants those elements changed. None of this guarantees a model will obey lighting or identity perfectly; assess the actual output separately.
