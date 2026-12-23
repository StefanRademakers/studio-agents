# Writing for AI video production

Studio makes films with generation models. A writer who knows what renders well can keep the story intact and
avoid scenes that will cost days. These are writing choices; how to shoot them is the director's (its
`references/failure-modes.md` has the generation faults in detail).

## Renders well

- A few recurring locations with a distinct look, revisited, over many places seen once.
- Stable characters: a fixed look and costume per stretch of story; changes of costume or age are events.
- Physical, readable actions (picks up, opens, runs, turns, hands over) with a clear start and end.
- One or two people speaking per moment; dialogue in short exchanges. Voice-over, off-screen voices, phones and
  radios are cheap; lip-synced dialogue on screen is the main cost (voice, sync, several speakers in one shot).
- Strong silent images: a gesture, an object, light changing, a face reacting.
- Clips of a few seconds to about fifteen; a scene is built from several such moments.

## Renders badly or costs much

- Crowds that must act together, many characters in one frame who all matter.
- Fine hand work and precise contact (tying, writing legibly, playing an instrument, eating as a key moment).
- Long or changing text in the image (a letter read on screen, a scrolling chat). Short text (a sign, a title, a
  label) is usually fine; check with `studio:genai-helper` for the model in use.
- Period imagery, uniforms and symbols of regimes (for example Nazi insignia): models may refuse or distort them.
- Lines in several languages in one scene: the voice and lip-sync for each language must be planned.
- Long continuous action with many steps in one take; fights with exact choreography.
- Fast cuts of continuity across many shots of the same small object.
- Abstract action ("she remembers her childhood"): write what we see.
- Light or shadow that must move consistently across many clips (a patch of sun crossing a bench, a sunset over a
  whole scene): models relight each clip. Name it as a risk; the director may need a 3D steering pass.
- Animals: many small animals at once, an animal handled in close-up, and the same individual animal across shots.
- Long static holds on a face: models drift or add motion; give a held moment some action.

## Animation

Animated styles have their own limits: a consistent character design across shots is the main risk, so keep designs
simple and repeatable; squash, stretch and cartoon physics render well when the style is set early; mixed styles in
one film need a reason. Wordless vocal sounds (gasps, hums, giggles) are written in action, not as dialogue.

## How to use this

- From the step outline on, for each scene note what may be hard, as a **note for the director** (`note.add` on
  the heading when writing in Scriptnux), never as shots or camera in the script.
- When a story element is hard to render, first look for a version that tells the same thing more simply
  (the letter is read aloud instead of shown; the crowd becomes the sound of a crowd behind a door). Offer it as
  an alternative; the writer decides. Never cut a story point only to make it easier.
