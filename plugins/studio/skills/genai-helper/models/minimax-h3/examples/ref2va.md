# Ref2VA full recipe examples and anti-examples

## Character identity + motion performance + environment

- Inputs: `@image1` character sheet, `@video1` walking performance, `@image2`
  railway platform environment; 8-second Ref2VA.
- User: “Put this character in that station doing the walk from the video.”
- Workflow: MiniMax H3 References.
- Roles: @image1 identity/body/wardrobe; @video1 pose, stride, cadence and arm
  timing only; @image2 environment geometry, composition and light.
- Retention: identity and environment fully preserved in their defined roles;
  motion role fully preserved; source performer's appearance not transferred.
- Optimized prompt:

`subject_definitions:`
`<Subject 1> is the character whose facial identity, hair silhouette, body proportions and wardrobe come from @image1, and whose walking pose sequence, stride cadence and arm timing follow @video1.`
`<Subject 2> is the railway-platform environment from @image2, including its canopy geometry, track direction, signage placement and cool overcast light.`
`@video1 is the performance and motion-timing reference for <Subject 1>.`

`summary:`
`[reference generation] The target video places <Subject 1> in <Subject 2>, performing the walk from @video1 while retaining the identity and wardrobe from @image1.`

`retention_analysis:`
`<Subject 1> (appears throughout [Shot 1]): fully_preserved - the identity, hair, proportions and wardrobe defined from @image1 remain stable, while the gait and gesture timing defined from @video1 are preserved without transferring the source performer's appearance.`
`<Subject 2> (appears throughout [Shot 1]): fully_preserved - the platform layout, track perspective, canopy and overcast illumination from @image2 remain coherent.`
`@video1 (performance timing): fully_preserved - pose order, foot plants, stride cadence, weight shifts and arm rhythm guide the target character.`

`detailed_description:`
`The target video uses realistic live-action rendering with restrained documentary camera work and cool overcast light. [Shot 1] A medium-wide tracking shot establishes <Subject 2>, preserving the platform canopy, track direction and deep perspective from @image2. <Subject 1> enters at the same relative scale and performs the walking sequence from @video1: each heel plants before weight transfers, the stride cadence and arm swing match the source performance, and the coat and hair respond naturally after each step. The target face, hair, body proportions and complete wardrobe remain those of @image1; none of the source performer's facial or clothing features appear. The camera tracks parallel at matching walking speed, keeping the character on the left third while station columns pass with correct parallax. Foot contact remains locked to the platform surface and the character casts a soft shadow consistent with the overcast light. The final step decelerates naturally and settles with the same ending posture and arm position as the performance reference.`

`overall_soundscape:`
`Open-air station ambience, distant rail noise, measured footsteps on concrete and subtle clothing movement follow the walking rhythm.`

`non_diegetic_music:`
`N/A`

- Expected: composite identity/performance/environment without identity leakage.
- Non-goals: copying @video1 actor, clothes, background or camera unless assigned.

## Multi-character separation

- Inputs: `@image1` contains Alice and Ben; `@image2` contains Clara; `@image3`
  supplies café environment.
- User: “Alice hands Clara the folder while Ben watches.”
- Role rule: define Alice, Ben and Clara as three subjects even though two share
  @image1. Give each independent position, gaze, hands, action and retention.
- Anti-example: `<Subject 1> is everyone from @image1 and @image2.` This invites
  face/wardrobe merging and cannot track the handoff.

## Audio reference versus reuse

- Inputs: character `@image1`, speech `@audio1`.
- If the actual signal is final audio: define @audio1 as `fully_copy` and direct
  visible performance around its exact phase. If only timbre/cadence guides newly
  generated speech: use `reference`, preserve exact requested words separately,
  and do not copy words from @audio1.
- Full image+audio talking-performance recipe:
  - Inputs: `@image1` portrait, `@audio1` authorized final speech signal; user:
    “She delivers this to camera naturally”; MiniMax H3 References workflow.
  - Roles: image identity/composition; audio exact signal/timing; no new wording.
  - Optimized prompt:
`subject_definitions: <Subject 1> is the woman whose identity, hair, wardrobe and portrait composition come from @image1. @audio1 is the complete final spoken audio signal for <Subject 1> (S1).`
`summary: [reference generation + audio reuse] The target shows <Subject 1> delivering @audio1 directly to camera with a natural synchronized facial performance.`
`retention_analysis: <Subject 1> (throughout [Shot 1]): fully_preserved - face, hair, wardrobe and framing from @image1 stay stable. @audio1: fully_copy - the complete signal is reused as the target video's final speech track.`
`detailed_description: Realistic close portrait with the background, crop and lighting from @image1. [Shot 1] <Subject 1> (S1) looks into the lens and performs the complete speech from @audio1. A small breath precedes the first phrase; jaw and lips articulate each audible phrase in time with @audio1 while restrained blinks, tiny gaze corrections and subtle head emphasis follow the vocal cadence. Her shoulders remain calm, identity and wardrobe do not drift, and her lips close naturally at the end while she holds eye contact.`
`overall_soundscape: The directly reused speech signal from @audio1 remains clear; no additional ambience is added beyond its existing audio.`
`non_diegetic_music: N/A`
  - Expected: ambitious audio-conditioned talking performance using the supplied
    final speech signal. Non-goal: add dialogue, music, camera moves or unrelated
    gestures; do not put a lipsync-quality disclaimer inside the prompt.

