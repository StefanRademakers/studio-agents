# Lessons from Bubble Grotto

This is a recorded example, not a mandatory game template or a claim of live connectivity.

The project evolved from one arena/three rounds to five layouts, then taller scrolling layouts with 68 platforms, real bottom gaps, empty-bubble jumps, rotating defeat flights, fruit landings, transport-bubble transitions and an intro logo. It used 15 action clips/62 frames, three 2K atlases, two shared backgrounds and source sprites below 500 triangles. Generated art used natural ambient lighting at the user's request.

## Failures that changed the workflow

- **Space appeared weaker than Up.** Equal held-key tests gave equal height. The tutorial consumed the first jump key, so the next different key seemed better. The fix passed that first action through to gameplay and clarified hold-for-full-height instructions.
- **A larger transport ring still looked too small.** The sprite component was on the bubble root. Setting `bubble.scale=2.1`, then resetting `sprite.gameObject.scale=1`, reset the same object. Pixel review and an identity-aware scale regression exposed it. Merely changing a numeric constant had not fixed the image.
- **A smooth transition still jumped at its start.** The travel override snapped away the ordinary camera's dead zone/lag. Preserve/interpolate the initial camera offset and verify both endpoints, including a high player position.
- **A passing wrap event looked like a timeout.** Latest-only polling missed the short top-exit interval. The recorded frame history contained it. Use a safe controlled walk into the actual gap and historical event detection, without changing game rules.
- **The automated campaign player lost.** Some failures were wrong-facing shots, a turn pulse releasing jump, stale held state and descending-route errors. Those were driver bugs, not proof that platforms were broken. Repeated losses did not justify faking a win. Full five-level victory/replay remained unverified.
- **Scene/project exports worked while live MCP was unproved.** `list_instances` returned no connected instance in the root chat. Product dispatch, local editor tests and file/ZIP parity were explicitly separate from connector readiness.
- **Windows text writes used the wrong default encoding.** A UTF-8 project-state file was truncated by a failed default-codepage write. Use explicit UTF-8 and an atomic temporary-file replace for durable state; preserve backups. Game assets were unaffected.
- **A documentation command was rejected.** Do not repeat a blocked action through another launcher or another agent. Report its actual scope/reason; do not turn that single incident into a universal requirement to ask permission for ordinary local game edits.

## What was actually proved in v3

Native open/Play/save/reopen/export, schema/source equality, actual controller routes/projection and scoped mechanics passed. Default-data real input proved bottom wrap. Explicit reduced-roster response fixtures with real input isolated empty bounce and pop/flight/impact/fruit/travel. Native intro imagery was reviewed. Frozen hashes, ZIP CRCs and byte parity were checked. Full campaign completion, broad mobile/weak-hardware and physical-gamepad validation were not established.

## Sources and freshness

Distilled on 2026-11-04 from the author's local project logs, targeted reports and the product-owned generated catalog v54. No game art, private paths, connection secrets, session identifiers or large traces are required by this package. The live API is authoritative. Source documentation names useful for future refresh: `ai-authoring-guide.md`, `native-project-scripts.md`, `sprite-sheet-player.md`, `physics.md`, `play-mode.md`, `tool-ui.md` and `api/catalog.json` in a current 3DNux checkout.
