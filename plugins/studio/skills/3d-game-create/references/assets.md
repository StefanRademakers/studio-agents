# Reusable asset production

## Art contract before generation

Specify subject/style, actual display size, lighting, silhouette, action/state, facing, contact point and transparency. Honour current project instructions; Bubble Grotto's natural ambient lighting was a user choice. Preserve prompts, source outputs, versions, dimensions and provenance. Keep original outputs when deriving production files.

Use the host's available approved image-generation skill/tool for creative bitmap generation or edits. Do not silently replace it with another model/API or use an image-processing script as a creative repainting tool. Deterministic packing/format conversion is distinct; follow the host's applicable editing policy. If generation is unavailable, prepare the asset specification and report the dependency.

## Animated sprite sheets

Generate action families with actual articulated pose changes, consistent identity/facing and clear gutters. A moving static quad is not an animated action sheet. Review the extracted sequence at intended FPS; raw grid layout and frame uniqueness are not enough.

Keep frame durations and pivots explicit. Use one physical scale per character/species, not a separate scale inferred from each action's bounding box. Align stable feet/torso anchors so idle, run, jump, blow, hurt and defeat do not jump in size. Keep source/action files, frame manifests and an animated/contact-sheet proof.

Sprite frame events were not available in the case-study authoring milestone; use a project-owned gameplay timer if the live engine still lacks them. Discover current capabilities before treating that historical limit as permanent.

## Atlases / contour meshes

Pack with gutters and RGB edge extension while preserving alpha. Record pixel rectangles, image dimensions, UV origin and any trim/pivot offsets. Avoid rotation unless the consumer explicitly supports it. Preserve transparent holes and disconnected FX droplets. Actor hard-alpha cleanup is not appropriate for soft dust/film effects.

Simplify and triangulate silhouettes to the project budget, retaining holes and winding. Validate indices, nonzero areas and UVs. A per-source sprite triangle cap does not cap an entire merged level mesh. Animated actors often need only quads; tighter meshes are useful only if their complexity improves the measured result.

Share atlas/material resources. Use OPAQUE when actual contour/holes support it, MASK for cutouts and limited BLEND for film/FX when visually necessary. Check shader sockets live. In the case-study native graphs, image nodes used `textureId`, alpha linked to the Unlit opacity input, and Output depth write used `AUTO`/`ON`/`OFF` strings. These are catalog facts to recheck, not permission to write arbitrary unsupported shader JSON.

For a logo/UI image, inspect spelling, alpha, content bounds and readability at real UI scale. Preserve aspect and use the native linked Image control where supported. A nominal texture rectangle can include large transparent margins; size against visible alpha content, not just quad dimensions.

## Audio

Describe whether sound is a prerecorded loop, streamed track, external sample set, tracker or live synthesis. Do not call a prerecorded generated WAV a runtime synthesiser. Keep source/licensing/provenance. Separate music and effect buses/voices; test user-gesture unlock, pause/focus, mute and repeated one-shots. Avoid runaway loops on replay.

Bubble Grotto used a deterministic original 24 s, 24 kHz mono PCM16 WAV loop and ten separate synthesised WAV effects. Those are example delivery choices, not required audio technology for other games.

## Budget and review

Choose maximum texture dimensions from target devices and sharpness needs. Estimate full-mip RGBA memory explicitly when useful, but distinguish it from decoded browser/UI memory and measured GPU allocation. Backgrounds can be deliberately softer than crisp actors/platforms. Inspect actual camera images for grounding, cap seams, repeated stamps, transparency boxes and visual hierarchy; a correct atlas manifest is only structural evidence.
