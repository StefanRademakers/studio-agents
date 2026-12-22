# Studio handoff via MCP: prepare the composer, attach references, check the content

Only when the user asks to put prompts into Studio. Never submit generation (no
`generation.submit`, no paid enhancer); Generate stays with the user.

The detailed procedure is owned by the **studio:genai-helper** skill, `references/framenux.md`
("Prepare the main composer only when requested") and `mcp-drafts.md`. Follow it; this file only
adds what the director run needs.

## 0. Explain first

Before any MCP call, tell the user in a few short lines (in their language):

- **What will happen:** which composer (e.g. GenAI main in the AINux/GenAI workspace) gets which
  workflow, which prompt (scene and duration), which sheets get attached, and whether an existing
  draft is replaced or saved first as a recipe.
- **What they need to do:** press Allow in the open Studio tab if a connection is needed; nothing else.
- **What will not happen:** nothing is generated or paid; Generate stays with them.
- **Where to find it afterwards:** the GenAI workspace composer (the prompt field and the
  references strip with `@image1`... and the token mapping), saved recipes in the recipe library,
  and for a Framenux landing the markers and the direction and prompt blocks on the timeline.

Then proceed without waiting, unless an existing draft would be replaced (ask first). At the end,
repeat in one line where everything is and the token mapping.

## 1. Connect

1. `list_instances` (framenux MCP). Studio Online appears as a browser instance ("Studio Online",
   `com.mediavibe.studio`) with the project id in its page URL.
2. Not listed: `connect_online` (no URL needed); tell the user to press **Allow** in the already-open
   Studio tab, then `get_connection_request_status` → `paired`, `list_instances` again, and
   `get_context` with that `instanceId`. Never open a new tab or reload the project.
3. Desktop Studio connects by itself when it runs.

## 2. Read before writing

- `query_api genai context` (prompt, workflow, parameters, references, mention bindings),
  `composer.preview` with `includeReferenceSheet: true` (open the local contact-sheet image),
  `reference-bindings`.
- An existing draft with other work: ask before replacing it, or save it first as a recipe
  (`recipe.save`, see mcp-drafts.md).

## 3. Write

1. `workflow.select` with the chosen model (route V: Seedance 2.5 or Happy Wan; route S: the image
   model from `image-model-adapters.md` routing). Keep the user's provider choice.
2. Find the bible's sheets among project media (`genai references` query, Characters/Medianux
   queries) by asset id; attach with `references.attach`. Never attach grids or analysis images as
   generation input unless they have a stated role.
3. Re-read `reference-bindings`. Studio names tokens itself (`@image1`...). Map every bible token to
   its bound token and **write the prompt with the bound tokens** (`@image5`, not `@sleutel`),
   keeping a mapping line in the chat (`@sleutel = @image5`).
4. `composer.configure`: prompt, duration (≥ the clip's block total, within the model limit),
   aspect, resolution, audio, No Music, using the current revision guard.
5. Optional `generation.prepare` only when its schema says non-paid; report "prepared, not generated".

## 4. Check the content (read back, never trust the acknowledgement)

- Every token in the prompt is bound; every bound reference is used, or reported as unused.
- Open the reference contact sheet and check each image matches its role: the character sheet is
  that character, the location plate that location, the prop sheet that prop.
- Time blocks contiguous, total equals the duration setting; the `References:` line per block only
  lists tokens visible in that block.
- Settings read back: workflow, duration, aspect, resolution, Sound, No Music (note when No Music is
  not applicable for the workflow and lives only in the prompt text).
- Report: what was set, the token mapping, anything unused or missing, and that nothing was
  generated.

For speed, the steps of §3 and the read-back of §4 can run as one script
(`studio-scripting.md`, "From script to composer in one run"). Same commands, same checks.

## 5. One scene, one composer

- **Route V:** a scene is one multishot prompt in one composer: the scene paragraph plus all time
  blocks, up to the model's duration limit (Happy Wan 45 s). Fill it, check it, done. Only a piece
  longer than the limit needs a second clip; then save the first as a named recipe
  (`recipe.save`) before filling the next.
- **Route S (stills per shot):** use the composer's set mode (`promptMode` with several prompt
  items and the STYLE/LIGHT/CAMERA text as the shared prompt) when the workflow supports it, so all
  keyframes of a scene sit in one draft; otherwise one recipe per shot.
- Alternative: land the shots in Framenux as markers with prompt blocks under one direction block
  (`timeline-prompt-format.md`, "Landing in Studio"; shared assets and the cast on the direction
  block, see "Where references go") and let the user send ranges with "Send Shot to
  GenAI" / "Send In/Out to GenAI". A multishot prompt that is already in the composer lands the same
  way with Timeline > "Import GenAI Prompt to Timeline". Over MCP the whole landing is one script:
  `studio-scripting.md`.
