# Guided storyboard recipe example

- Inputs: `@image1` character identity; scheduled guide frames at 0.0, 2.8 and
  5.7 seconds; 7-second Guided workflow.
- User: “She notices the letter, picks it up, then looks toward the door.”
- Roles: @image1 identity; guides fix the three composition/pose states; no guide
  time may move. Identity, room geometry and prop continuity remain stable.
- Optimization plan: define one character and letter; use one continuous shot
  unless schedule indicates a cut; describe approach and landing at each guide.
- Optimized prompt:

`subject_definitions:`
`<Subject 1> is the woman whose facial identity, hair, body proportions and wardrobe come from @image1.`
`<Subject 2> is the paper letter that remains the same physical object throughout the guided action.`
`summary:`
`[reference generation + keyframe completion] The target video follows the immutable guided compositions while <Subject 1> notices, lifts and reacts to <Subject 2>.`
`retention_analysis:`
`<Subject 1> (throughout [Shot 1]): fully_preserved - identity and wardrobe from @image1 remain stable through every guide state.`
`<Subject 2> (throughout [Shot 1]): fully_preserved - the same letter keeps its size, fold and ownership through the pickup.`
`detailed_description:`
`Realistic live action in one continuous medium shot. [Shot 1] At 0.000 seconds, <Subject 1> occupies the opening guided composition, her hands clear of <Subject 2>. Her eyes notice the letter before her head follows. She shifts weight forward and extends her right hand; at 2.800 seconds her fingertips reach the second guided pose and make contact with the paper. Her fingers close around one edge, the paper bends slightly under grip, and her hand raises it while her gaze tracks it. Without changing identity, wardrobe or room geometry, her shoulders and head rotate toward the door. At 5.700 seconds she lands on the final guided pose and composition, holding the same letter steadily while her gaze settles off frame toward the doorway. She holds that result through the end.`
`overall_soundscape: Quiet room tone, subtle clothing movement and a light paper rustle synchronized to the pickup.`
`non_diegetic_music: N/A`
- Expected prompt: six Ref2VA sections; retention identifies exact guide-state
  preservation; detailed_description states the three supplied times and connects
  them with gaze shift → hand reaches and contacts letter → letter rises with hand
  → torso/head rotate toward door → final guide pose settles.
- Expected: causal interpolation through every guide with no identity reset.
- Non-goals: inventing a fourth guide, shifting times, exposing guide-only tokens,
  adding a door-opening event after final guide.

Anti-example: “At 0 seconds guide 1, at 2.8 seconds guide 2, at 5.7 guide 3.” It
lists constraints but provides no physical transition or continuity.

