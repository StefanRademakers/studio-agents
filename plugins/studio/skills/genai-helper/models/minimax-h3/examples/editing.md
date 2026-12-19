# Continue and inpaint recipe examples

## Continue: source clip into new action

- Inputs: `@video1` source, 10-second total output; source occupies opening;
  original audio authorized as reference, not copied.
- User: “Continue the dolly shot; she reaches the desk and opens the envelope.”
- Roles: source video fully retained as origin; its final camera velocity, subject
  state and ambience continue; new interval advances action.
- Expected prompt: `[video continuation + audio reference]`; define subject and
  source temporal structure; detailed description starts at seam with same dolly
  speed/lens/exposure, preserves hand/prop state, then directs reach, contact,
  envelope opening and settled reveal; ambience continues in perspective.
- Optimized prompt core:
`subject_definitions: @video1 is the anchored source clip and continuation origin, providing the established dolly movement, woman, desk, envelope, lighting and ambience. <Subject 1> is the woman visible in @video1, retaining her identity, wardrobe and performance state.`
`summary: [video continuation + audio reference] The target retains @video1 as its opening and continues <Subject 1>'s approach to the desk, where she opens the envelope while camera and ambience flow through the seam.`
`retention_analysis: @video1 (anchored opening and temporal structure): fully_preserved - its picture, timing and opening audio remain unchanged. <Subject 1> (source and continuation): fully_preserved - identity, wardrobe, trajectory and final source state continue without reset.`
`detailed_description: The continuation matches @video1's realistic rendering, lens, exposure and restrained dolly movement. [Shot 1] The anchored source plays unchanged. At its final frame, the camera continues forward at the same velocity and height while <Subject 1> carries her existing step and arm momentum toward the desk. Her lead foot plants; her right hand reaches the envelope already visible on the desk, fingertips contact its edge, and the paper slides a few centimeters before she steadies it with her left hand. She opens the flap along its crease and draws out the letter, then slows and settles with the page held in the existing key light. Focus and room ambience continue across the seam with no restart.`
`overall_soundscape: The source room tone continues with matching perspective, joined by synchronized footsteps, paper sliding and the envelope flap opening.`
`non_diegetic_music: N/A`
- Non-goals: replay source, restart camera, change wardrobe, copy audio signal when
  only its ambience is referenced, recap old action.

## Inpaint: character replacement on locked plate

- Inputs: `@video1` source plate, technical mask, `@image1` replacement character.
- User: “Replace the masked actor with this character; keep everything else.”
- Workflow: H3 Video Inpaint.
- Roles: @video1 supplies plate/camera/timing/performance/context; mask selects
  edit region but is never prompt-visible; @image1 supplies identity and chosen
  wardrobe. Source actor's motion transfers, not appearance.
- Retention intent: source plate outside mask, camera, cuts, blocking, contacts,
  shadows and audio fully preserved; masked actor appearance replaced; performance
  partially preserved/attribute transferred into new identity.
- Optimized prompt core:
`subject_definitions: @video1 is the source plate for the target edit, providing the locked camera, timing, blocking, background and unmasked content. <Subject 1> is the replacement character whose facial identity, hair, proportions and wardrobe come from @image1 and whose performance follows the masked actor in @video1.`
`summary: [video editing] The target video is an edited version of @video1 in which only the masked actor is replaced by <Subject 1>.`
`retention_analysis: @video1 (source plate outside the edit region, camera and timing): fully_preserved - all unmasked picture content, cuts, blocking and timing remain unchanged. <Subject 1> (masked actor region): attribute_transfer - @image1's identity and wardrobe replace the source actor while source pose, gesture and contact timing are retained.`
`detailed_description: The target retains @video1's complete camera path, crop, timing, background, secondary subjects and audio. [Shot 1] Inside the masked actor region only, <Subject 1> performs the source actor's exact pose sequence, gaze, hand contacts and locomotion timing while preserving the face, hair, proportions and wardrobe from @image1. The replacement matches the plate's perspective, scale, exposure, light direction, motion blur, grain and depth of field. Existing occluders pass naturally in front; contact shadows and reflections follow the same surfaces and timing. Everything outside the masked region remains visually unchanged through the final frame.`
`overall_soundscape: The original source audio from @video1 remains unchanged.`
`non_diegetic_music: N/A`
- Optimized direction: `[video editing]`; define replacement subject from @image1
  and source structure from @video1; detailed description states that the new
  character follows the exact source pose/timing, inherits plate perspective,
  light, grain, blur, occlusion and contact shadows, while all unmasked pixels,
  background subjects, camera and timing remain unchanged.
- Expected: ambitious character replacement integrated into plate.
- Non-goals: global restyle, technical mask label, source actor face leakage,
  background regeneration, unsupported pixel-perfect guarantee language.

Anti-example: “Edit @video1 to feature @image1.” It leaves target region,
preservation, performance transfer, lighting and integration undefined.

