# Evidence-driven game review and delivery

## Evidence levels

| Evidence | Establishes | Does not establish |
|---|---|---|
| Asset/schema checks | Valid frame/rect/pivot/index structure | Visual quality, animation feel or gameplay |
| Ballistic route analysis | A reachability hypothesis | Actual KCC/ceiling/input behaviour |
| Real physics/controller tests | The tested collision/routes | Human play through every route |
| Isolated camera render | Sampled art/camera composition | Running project behaviours or a live MCP bridge |
| Reduced-roster/state fixture | Its labelled mechanic/path | Default campaign difficulty or complete victory |
| Real controls on frozen default export | The observed player outcome | All devices or universal enjoyment |
| ZIP/hash parity | Exact delivered file identity | Correctness or fun |

Use `passed`, `failed`, `partial` or `unverified` with a linked scope, not a single blanket green flag. Keep failed attempts. Later changes invalidate only the relevant proof; do not pretend historical tests ran on new content.

## Targeted play checks

- Compare equal Space/Up or touch/key hold lengths from the same grounded state. Include first input during tutorial, release, focus loss, repeat and UI key ownership.
- Traverse intended platform routes in the actual controller; inspect native colliders against authored walklines. Include solid/one-way surfaces and true floor gaps.
- Verify capture, delayed touch-pop, empty-bubble bounce, escape warning, defeat/reward and pickup as separate events. Count score/lives once; wait for final reward flights before transitioning.
- For portals, check position, headroom, velocity, life/score preservation and camera visibility. Let recorded historical events satisfy a brief wrap/bounce assertion; a latest-only poll can miss it.
- For transitions, observe a middle frame with both art roots, disabled collision/control during travel, full hero inside the visible bubble if used, pause/blur freeze, canonical arrival and restart/stop cleanup.
- Inspect intro/help/HUD, game-over/victory, name entry, persistence and deliberate replay. Empty leaderboards stay honest. Separate score namespaces when changed campaign rules make scores incomparable.

Automated input drivers are software too. Inspect logs for wrong facing, keys held across respawn, jump interrupted by a turn pulse, unsafe route choices or a helper relying on a formerly swallowed key. Read observations; do not write hidden state to claim a player win. A manual agent may pause between deliberate batches to avoid treating reasoning delay as playtime; record that method.

## Render/performance checks

Record actual draw calls, submitted triangles, tracked geometry/textures, texture dimensions and device limits. State browser/renderer, viewport/DPR, foreground/headless/software rasteriser and the exact scenario. A test with game rules/physics disabled is a render-load projection, not full-game performance. CPU submit time, FPS, estimated texture bytes and measured GPU time are separate quantities. Do not claim weaker-device performance from a strong desktop GPU.

## Native and frozen-export delivery

Save the native project, reopen it in a fresh editor context, play it, then use the normal export path. Verify external project scripts/assets still resolve. Validate interchange output and report warnings. Serve web exports over HTTP(S), not `file://`.

Freeze shipped bytes around final real-input tests. Collect before/after SHA256 values for the actual files under test, then compare the web ZIP to the export directory. Extra old export files can mask a missing ZIP dependency: check the complete file set and verify referenced assets. Archive proven unreferenced leftovers explicitly instead of silently deleting or changing tested bytes.

The bundled helper is read-only:

```text
python scripts/verify_delivery.py EXPORT_DIRECTORY WEB_ZIP
python scripts/verify_delivery.py EXPORT_DIRECTORY WEB_ZIP --expected-hashes FROZEN_HASHES_JSON
python scripts/verify_delivery.py EXPORT_DIRECTORY WEB_ZIP --native-root PROJECT_DIRECTORY --native-zip NATIVE_ZIP
```

Paths are relative to this skill for the first argument `scripts/verify_delivery.py`; project paths can be absolute. Expected hashes may be a plain path-to-SHA256 object or a mechanics report containing `after`/`artifactsAfter`. The helper checks archive paths, CRCs, exact web file-set/bytes, optional native bundled-file bytes and requested hashes. It reads all regular exported files and emits a compact JSON report; use only on a bounded build folder, not a home drive. It does not start a server or extract files.

Return the editable native project, runtime artifact and current scoped report separately. State remaining full-game or device checks. Do not publish/upload externally or contact another person/chat unless the user's task separately authorises that action.
