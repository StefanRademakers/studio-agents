---
name: 3d-game-review
description: Review or debug an existing 3DNux game's controls, physics, animation, camera, visuals, performance and native/export parity. Use for playtesting and regressions; not for declaring a game finished from screenshots or a source-code review alone.
---

# Review a 3DNux game

Read the project's current state and identify the exact build under review. Use the existing connected editor/export. Do not rebuild the game or alter its rules just to make an automated player pass.

Read [connection](../3d-game-create/references/connection.md) before MCP use and [validation](../3d-game-create/references/validation.md) for evidence boundaries. Discover current API schemas instead of inventing debug calls. The connector is separate from this skill; no live connection is implied by plugin installation.

## Choose the smallest meaningful test

- Input complaint: compare the same starting state, focus, hold duration and release sequence. Check tutorial/menu ownership, first press, browser defaults, repeat, pause/blur and grounded state. Distinguish a short hop from a full held jump.
- Collision/route complaint: verify native collider projection against the data, then actual controller traversal. Include one-way undersides, downward landings, gaps and inactive geometry.
- Visual complaint: inspect the actual game camera at normal scale, plus frame/pivot/alpha-content bounds and world transforms. A nominal scale value is not visual proof; the sprite component can share the root object whose scale a reset overwrites.
- Follow/transition complaint: observe camera world position and visible bounds. Test starts/ends, respawn/wrap snaps, pause and normal travel. A smooth interpolation inside a transition does not establish continuous entry/exit.
- Reward/state complaint: follow a complete event chain and count awards once. Include pending effects before round clear, pooled transform resets and replay cleanup.
- Performance complaint: measure actual renderer counters and state the hardware, viewport, foreground/headless status and scenario. CPU/FPS and estimated texture bytes are not GPU time or measured VRAM.

Prefer compact observations: stable object ID, phase, input, grounded/velocity, hero/camera positions, active roots, pending actors/effects and score. Do not repeatedly request full geometry or dump every frame into the conversation. Keep detailed traces as artifacts and return the relevant events.

## Handle automation honestly

Actual held-key/pointer tests may read public runtime observations. A completion proof must not set score/health/victory, teleport actors or remove enemies. Isolated fixtures can test hard-to-reach mechanics, but label their modified data/state and avoid leaderboard contamination. A fixture victory proves that fixture, not the default campaign.

When a test times out, inspect the recorded history before changing the game. A brief wrap/bounce/state transition can happen between polls; detect the historical event. Check driver facing, stale held keys, landing detection and route choices. Pause deliberately during manual agent deliberation, and state that method.

Keep real user/browser focus coordinated with any other authorised test runner. Do not steal focus during a held-key test. Do not message another chat or spawn reviewers merely because this skill exists; use collaboration only when separately authorised.

## Finish with evidence

Save a concise report: exact build/hash, scenario, input method, assertions, fixture boundaries, screenshots, failures and remaining checks. Freeze shipped files around final tests. The [delivery helper](../3d-game-create/scripts/verify_delivery.py) can check ZIP/source byte parity; it cannot establish gameplay or enjoyment.

Return concrete findings/fixes and the next real uncertainty. Retain failed runs and preserve historical versions. Do not call a full game complete while a required win/loss/replay path remains unverified. Use scoped wording when only a targeted mechanic was requested.
