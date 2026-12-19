# Selected mode: Ref2VA / compositional full reference

Use exactly these six sections in order:

`subject_definitions:`
`summary:`
`retention_analysis:`
`detailed_description:`
`overall_soundscape:`
`non_diegetic_music:`

This is the principal compositional mode. Build subjects from roles, not slots.
Examples: character identity from `@image1`, performance/timing from `@video1`,
environment/composition from `@image2`, coat from `@image3`, prop from `@image4`,
and voice from `@audio1`. Define each subject once with exact provenance. Keep
multiple characters separate even when they share a source image.

`summary` starts with the applicable task types in brackets: `reference
generation`, `keyframe completion`, `video editing`, `video continuation`,
`audio reuse`, `audio reference`; combine with ` + ` only when truly applicable.

`retention_analysis` gives one line per used label. Use `fully_preserved` only
for the role held fixed; `partially_preserved` when defined characteristics
change; `attribute_transfer` when a characteristic moves to another identifiable
target; `weak_reference` for broad style/category/composition. Audio uses
`fully_copy`, `partially_copy`, `reference`, or `weak_reference`.

For generation, `detailed_description` should normally be rich (roughly 350–500
English words when scene complexity merits it), but information density and
duration outrank word count. Establish style in one or two sentences before
`[Shot 1]`, then direct playback order. Mention a reference at the exact moment
its role takes effect. Never reduce the body to reference bookkeeping.

For character replacement, keep source performance, blocking, camera, contacts
and timing from the motion/source video while transferring only the new identity
and explicitly chosen wardrobe/attributes. For performance transfer, do not copy
the performer's face, clothes or environment unless authorized. For environment
replacement, preserve subject trajectory, scale, occlusion and contact timing
while rebuilding the requested space and lighting consistently.

Failure modes: one subject per file; contradictory retention markers; using a
picture as both exact frame and loose identity without stating both roles; copying
source appearance during motion transfer; merging two identities; generic “use
all references”; label definitions never applied in the timeline.

