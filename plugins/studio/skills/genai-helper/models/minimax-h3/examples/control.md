# Pose-control recipe examples

## Character image + motion video

- Inputs: `@image1` target character, `@video1` pose-control performance; 8 sec.
- User: “She performs the choreography from the video in a clean studio.”
- Roles: @image1 face/hair/body/wardrobe; @video1 joint trajectory, timing, foot
  plants, gesture and facing direction; generated neutral studio.
- Retention: target identity fully preserved; motion role from @video1 fully
  preserved; source performer appearance/background weak/not transferred.
- Expected H3 prompt: six sections, with the composed subject explicitly sourcing
  appearance from @image1 and movement from @video1. Timeline specifies stable
  identity, planted feet, hand path, weight transfer and camera framing that keeps
  full-body choreography readable.
- Optimized prompt core:
`subject_definitions: <Subject 1> is the character whose facial identity, hair, body proportions and wardrobe come from @image1, while the pose sequence, choreography and timing come from the control performance @video1. @video1 is the pose and motion-control source.`
`summary: [reference generation] The target video shows <Subject 1> performing @video1's choreography in a clean studio while retaining @image1's complete appearance.`
`retention_analysis: <Subject 1> (throughout [Shot 1]): fully_preserved - identity and wardrobe from @image1 remain stable. @video1 (pose, gesture and timing): fully_preserved - joint trajectory, facing direction, foot plants, cadence and hand timing guide the performance without transferring the source performer or background.`
`detailed_description: Realistic full-body studio performance with soft frontal key light and a neutral seamless background. [Shot 1] A static wide shot keeps <Subject 1> visible head to toe. <Subject 1> follows @video1's exact pose order and cadence: weight transfers only after each foot plants, hips and shoulders counter-rotate with the source motion, and both hands trace the same timed paths while fingers remain anatomically coherent. The target face, hair, proportions and wardrobe from @image1 remain unchanged; no appearance or environment from the control performer transfers. The final motion decelerates into the same ending silhouette and balance as @video1.`
`overall_soundscape: Subtle studio room tone, synchronized foot contact and natural clothing movement.`
`non_diegetic_music: N/A`
- Non-goals: source actor identity/clothes, source room, new choreography, changed
  timing, excessive camera motion that hides pose fidelity.

## Environment + character + motion

- Inputs: `@image1` target character, `@image2` ornate hall, `@video1` performance.
- User: “Same dance in this hall, wide symmetrical shot.”
- Roles: add @image2 environment geometry/light; keep character scale and floor
  contacts consistent with that space; static/wide camera makes choreography clear.
- Expected: three-role composition with no asset treated as “overall inspiration.”

Anti-example: “Use @image1, @image2 and @video1 to make an epic dance.” It does
not assign identity, motion or environment and invites cross-contamination.
