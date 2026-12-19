# Endpoint workflow recipe examples and anti-examples

## FL2VA: day-to-night locked transition

- Inputs: `@image1` first frame, `@image2` last frame; 8-second FL2VA.
- User: “Same street, smoothly from day to night, camera locked.”
- Roles: exact endpoints; geometry/crop fully fixed; lighting and sky transform.
- Optimized prompt:

`How the reference pictures align with the target video — @image1 (from Shot 1) aligns with the 0.00-second mark of the target video; @image2 (from Shot 1) aligns with the 8.00-second mark of the target video.`

`integrated_multimodal_description: [Shot 1] Live-action locked-off time-lapse beginning in the exact street composition, architecture, parked-car positions, crop and daylight state established by @image1. The camera and geometry remain completely fixed. Sunlight warms and lowers; building shadows lengthen continuously across the pavement while the sky shifts through amber into deep blue. Window reflections darken, then the practical shop signs and street lamps ignite one after another without changing their positions. Traffic-light reflections strengthen on the same road surface as the scene progressively converges on the exact night exposure, colors, illuminated windows and final composition established by @image2 at the end.`

`overall_soundscape: A restrained continuous city ambience with distant traffic and occasional tire noise, maintaining the same acoustic perspective throughout.`

`non_diegetic_music: N/A`

- Expected: continuous photometric/environmental evolution landing on last frame.
- Non-goals: camera move, new architecture, weather change, cuts or people appearing.

## I2VA: image plus authorized speech performance

- Inputs: `@image1` first-frame portrait and authorized `@audio1`; selected local
  graph exposes the image and audio conditioning; 6 seconds.
- User: “She calmly says the supplied line to camera.”
- Roles: image supplies identity/composition; audio supplies vocal timing/timbre.
- Expected direction: exact first frame, restrained head/eyes/breath/jaw/lips and
  shoulders synchronized to the line, stable background and camera.
- Non-goal: promise of external phoneme/frame diagnostics; the prompt should still
  direct the strongest synchronized talking performance without hedging.

Anti-example for endpoint modes: “Start like @image1 and end like @image2 with a
smooth transition.” It fails to explain the causal visual path and final landing.

