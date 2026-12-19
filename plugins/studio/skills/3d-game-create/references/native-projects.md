# Native projects and game architecture

## Keep editable sources authoritative

Open/create a real project folder. Keep the scene, disk behaviours, configuration, input actions and linked image/audio/model assets with `.meta` identities. A web runtime ZIP and a GLB are different products; neither replaces the full authoring folder. Avoid inline base64 asset copies and a second hand-written web-game bootstrap.

An authoring adapter can build a native scene from data, but label that honestly. It is not a visual level editor. If layout data changes, rebuild art **and** colliders together and verify native projection. Preserve hand edits with a content/revision guard and backup/merge strategy. Host-maintained project-index entries may change independently; do not overwrite unrelated entries just because a generator did not create them.

Game rules belong in project behaviours. Reusable input, KCC/physics, sprite sampling, audio, UI and lifecycle belong to the engine. Add an engine feature only when authorised and genuinely reusable; a game's score thresholds, enemy AI and progression are not engine special cases.

## Data, visual geometry and collision

Declare coordinate convention, grid cell size/origin if used, physical bounds, spawn positions, support IDs, camera policy and level order. Keep visual placement separate from collision. A sprite's top pixel is rarely its walkline. Store the walkline and map it to collider top exactly; ground props by their actual support.

For sprite environments, build whole contour meshes and shared material groups rather than one API call per vertex. Source v54 `mesh.geometry_set` uses polygon faces with per-corner UVs, material index, optional normals and RGB(A); it is not a raw indexed GLTF buffer API. Convert deliberately. UV origins and triangle winding need an actual rendered check.

Source reuse is not GPU instancing and a shared atlas is not one draw call. Group/chunk according to atlas, visibility, editing and depth needs. In a multi-layout project, hidden art and physics must both deactivate. Only overlapping transition art should briefly coexist; disable its gameplay colliders during scripted transport.

## Camera and parallax

Specify whether the game fits an entire arena or follows a player. Separate world bounds from view dimensions. An 80% width view of a 24 m arena is 19.2 m; making the world taller independently changes the visible height fraction. State that interpretation.

Clamp using the **actual frustum dimensions at the actor plane**, including perspective depth and aspect changes. Use frame-rate-independent exponential damping and a deliberate dead zone/look-ahead. Convert camera world placement to local coordinates when parented. Test initial framing, narrow/wide aspect, ordinary travel and the world edges for blank backgrounds.

For fixed 2.5D layers, compensate background depth when translating layers so their apparent motion matches the intended parallax factor. Cover the entire following range with aspect-preserving overscan. A taller world must not stretch art blindly or leave its old decorative ceiling halfway up the new level.

Respawn/portal wrap may intentionally snap. A cinematic transition needs continuous entry/exit from the current camera, not a sudden removal of follow lag or look-ahead. If its path is already eased, avoid accidentally applying incompatible smoothing twice. Pause must preserve progress.

## State and hierarchy

Make phase ownership explicit: title, tutorial, playing, paused, cleared/reward, transport, victory/loss and score entry as needed. A key used to close instructions can also need to perform its gameplay action. A name-entry field must own its keys and consume save without also replaying.

For pooled objects reset velocity, timers, pending events, animation, visibility, rotation, scale and facing. Check whether `sprite.gameObject` is the **same object** as the actor root before resetting a purported child transform. Reset child state before setting the final root transform or guard object identity.

On scripted transitions, retain the actual origin pose; suspend damage/control/AI and relevant physics, then restore canonical root transforms before colliders. Define stop/restart/disable cleanup and a bounded policy for pending defeats/fruit. A last enemy's airborne reward must not be deleted by a premature level advance.
