---
name: 3d-game-create
description: Create or extend editable native 3DNux games, including assets, data-driven levels, project behaviours, UI, audio and playable exports. Use for game creation in 3DNux; not for generic web games, Unity, Blender-only work or unrelated Framenux video editing.
---

# Create games with 3DNux

Deliver an editable native project and a game that works through actual player controls. This skill uses an existing 3DNux installation/connector; it does not supply a server, install the engine or prove a connection by itself.

## Establish the project and live contract

Read project instructions and existing state before edits. Identify the intended project, genre, art reference, player count, target devices and required game loop. Infer routine choices; ask only for missing decisions that materially affect the build. For an existing game, preserve its design and files.

Read [connection.md](references/connection.md) before engine automation. Discover the actual instance and `threednux` API, then read its live guide/catalog. A shared connector may be named Framenux. Never infer a ready connection from a tool name, localhost URL, source checkout or previous chat. If no instance is available, continue useful design/assets/local source work and state the connection limitation.

Keep a short durable project state and decision/evidence log. Record source assets/prompts, build identity, open failures, current authoritative report and the next dependent step. Use project-relative paths in deliverables; do not copy machine-specific session IDs or ports from an example.

## Build a small playable slice, then extend it

Research unfamiliar mechanics using primary material and observed gameplay where useful. Separate observed behaviour from inferred timing. Establish a concise gameplay contract: controls, collision conventions, player/enemy states, win/loss/replay and score persistence. For a complete game, include the requested intro/help/end/score screens and make risk/reward legible.

Use native scenes, linked assets and ordinary disk TypeScript behaviours. Put game rules in the project; rendering, input, physics and lifecycle stay generic engine capabilities. Read [native-projects.md](references/native-projects.md) for persistence, data/geometry synchronisation, hierarchy and camera rules. Do not replace a requested 3DNux project with a separate HTML/Canvas game. If an engine capability is missing, identify it precisely; change the engine only within the authorised scope.

Start with one control/collision/art slice. Test it before expanding levels or generating all animation families. Levels should differ in geometry and decisions, not only enemy counts. Adding height requires reachable intermediate routes, not blindly stretching vertical gaps.

## Produce reusable art and audio

Read [assets.md](references/assets.md) when generating or importing sprites, meshes, atlases or audio. Use an available authorised image-generation workflow for creative raster work; inspect outputs and preserve original files/prompts. Honour the current user's lighting/style requirements. A previous game's natural-light preference is not a global art rule.

Set device/texture/poly/draw budgets for this project. The Bubble Grotto example used 2K atlases, a 500-triangle source-sprite cap and two parallax layers; these are examples, not mandatory values. Reuse materials/sources, measure actual draws, and keep collision independent of decorative contours.

## Prove the resulting behaviour

Use the `studio:3d-game-review` skill or read [validation.md](references/validation.md) for a focused review. Test real held/released input, native save/reopen, actual game-camera art and the exported build. An analytic route, rendered fixture or successful unit test establishes only its stated scope.

Review actual play for agency, readable danger, pace and replay incentive. Fix concrete problems; do not call a game fun solely because a bot can win, or broken solely because a bot loses. After a failed automated attempt, inspect its input and state trace, then make a targeted correction or report the remaining uncertainty rather than repeat the same run indefinitely.

Freeze an export before final proof. Use the read-only [verify_delivery.py](scripts/verify_delivery.py) helper when checking ZIP integrity, file-set/byte parity and before/after hashes. Ship the native project folder/ZIP separately from the runtime web ZIP. Report implemented features, actual tests and unresolved limits without upgrading fixture evidence to a campaign win.

For concrete regression lessons and their project-specific boundaries, read [case-study.md](references/case-study.md) only when relevant.
