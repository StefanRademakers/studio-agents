# Character reference sheet

**A character sheet always comes out in this one form** (Stefan, 2026-12-19, with an example sheet):

- 16:9, plain mid-grey seamless studio across the whole sheet, no text or borders.
- Three views in one row. Left: a large head-and-shoulders portrait that fills the full height and about a third of the width, nearly frontal, eyes into the lens. Middle: the full body from the front, head to toe, arms at the sides. Right: the full body from the back, same stance.
- The same outfit, soft light and scale in all views; the character's own resting expression.

In Stefan's own sheets the face in the full-body front view is covered by a plain grey oval, so a model takes the face only from the large portrait. He does that by hand afterwards, on purpose: do not put it in the prompt, and do not report a face in that view as a fault. Mention the step once when delivering a sheet.

No fourth view by default. A profile is added only when the user asks for it in so many words.

## From reference images

Stefan's proven prompt, given 2026-12-19. Baseline: keep every line; fill only the two optional slots and remove a slot that stays empty. Canvas 16:9. Bind the reference image(s) in the composer.

```text
Photorealistic character reference sheet of the exact same person shown in the provided reference image(s). Use all references together to preserve identity and appearance exactly: facial bone structure and proportions, skin tone and complexion, eyes, brows and lashes, hairstyle, hair color and length, facial hair, make-up, accessories and every distinctive feature. If only one reference is provided, use it for all visible details and infer unseen features conservatively and consistently.

FIDELITY: Everything the references show is part of the character and overrides any default in this prompt — expression, posture, age, complexion, fit of clothing, wear, dirt and make-up included. Do not beautify, normalize, slim, age, rejuvenate or clean up the character.

SIGNATURE (optional): [1–3 defining traits that make this character recognizable, e.g. "smudged black eye make-up, hot rouge on cheeks, torn layered skirt"]. These traits must be clearly present and unchanged in every view — never reduced, tidied or made subtle.

CHARACTER (optional): [age, build, height, posture, resting expression — only for what the references do not show, e.g. "about 40, fit athletic female body, 1.72 m, upright, composed alert expression"].

PHOTOREAL DETAIL: Render everything as a high-resolution photograph of a real person in real clothing.
- Skin texture: true pores, lines, marks and texture as in the reference; fine vellus hair where light grazes; no smoothing and no exaggeration.
- Skin color is never uniform: render it as a map of zones that differ in thickness, blood flow, pigment, oil and roughness, each with its own hue, value and sheen — subtle, true to the reference's complexion, never blotchy:
  - thin, translucent skin (eyelids, under-eye, temples, inner eye corners): slightly cooler, faintly violet or bluish, fine veins where visible;
  - flushed areas (nose tip and wings, cheeks, ears, chin, knuckles, around nails): warmer and redder;
  - deeper areas (around the eyes, mouth corners, neck creases, knuckles, elbows): slightly darker in value;
  - oily zones (forehead, nose bridge, central face): finer sheen, larger pores on the nose; drier zones (outer cheeks, jaw, lip edge, backs of hands): matte and slightly rougher;
  - beard area on men, even clean-shaven: faint blue-grey shadow;
  - subsurface light: warm reddish glow where skin turns from light into shadow and through thin edges such as ears and nostrils.
  On deep skin tones the variation shows mostly in value and undertone: darker around eyes and mouth, ashier dry areas, warm reddish-brown sheen on high planes.
- Hair: individual strands and flyaways, natural density, root and color variation; brows, lashes and facial hair as individual hairs.
- Make-up and grime: real material on skin, with the exact intensity, smudging and wear of the reference.
- Clothing and accessories: true fabric weave, knit or grain, real seams, stitching, creases and folds from the body underneath; material-correct response to light for cotton, wool, leather, waxed, synthetic and metal; wear, fading, stains and damage exactly as in the reference.

LAYOUT: Plain solid medium-gray seamless studio background across the entire sheet. Views in one horizontal row, left to right:
1. Head-and-shoulders portrait, near-frontal: head and shoulders turned only about 5 degrees from straight-on, face almost square to the camera, both ears visible, the far cheek line still visible beyond the nose, eyes looking into the lens, the character's own resting expression; 85 mm perspective at eye height, focus on the eyes. Larger than the other views.
2. Full-body front view, the character's natural standing posture, arms at the sides or slightly away when the outfit needs it, head to toe visible; camera at chest height, 50 mm perspective, no foreshortening.
3. Full-body back view, same stance, head to toe visible.
Optional: add a 90-degree head-and-shoulders profile between view 1 and 2 for distinctive profiles or hairstyles.
Identical outfit, proportions, height, scale and signature traits across all views; unseen garments inferred to match the visible outfit's style, era, fit and condition.

LIGHT: Large soft key about 40 degrees to one side and slightly above, gentle fill about one stop under, faint separation from the background. Natural three-dimensional modelling of face, body and fabric while every feature stays readable. Same light on all views; no hard shadows, flat frontal light or colored light.

FINISH: Accurate color with natural hue variation in skin, restrained contrast, sharp at the focus plane with natural optical falloff, fine organic grain. Clean layout, generous spacing.

EXCLUDE: text, labels, borders, swatches, extra people or views; airbrushed, waxy, plastic or CGI-looking skin and fabrics; flat single-tone skin; blotchy or patchy redness; uniform noise in place of texture; fashion or glamour posing; any change toward a more conventional, younger, cleaner or prettier version than the references.
```

## Making it specific to the supplied image

Look at the image before writing. Change only these places:

- **SIGNATURE**: the one to three traits of this person that a model would tidy away first (the smudge, the scar, the torn hem). Take them from what is visible, in plain words.
- **CHARACTER**: only what the image does not show and the user told you (height, build under a coat, age when it cannot be read). Never guess; leave the slot out when there is nothing to add.
- **The "Optional:" sentence about a profile**: delete it by default, because it lets the model add a fourth view and the sheet has one fixed form. Only when the user asks for a profile: replace the "Optional:" sentence by a real view and renumber. Insert as view 2: `2. Head-and-shoulders profile, exactly 90 degrees, same scale as view 1, the character's own resting expression.` The full-body front and back become 3 and 4.
- **The source shows a performance, not a neutral stance** (a scream, a jump, a held pose). FIDELITY then pulls toward that moment while LAYOUT asks for a resting expression and a natural stance. Add one line directly under FIDELITY: `The reference shows a moment of performance: keep the face, body, make-up, clothing and condition exactly, but show the character at rest, in a neutral resting expression and natural standing posture.` Tell the user you added it.
- **Several people in the source**: add to the first sentence which one, by position and one visible trait ("the bald man in the torn sleeveless shirt at the centre"), and add "no other people from the reference" to EXCLUDE.
- **Something held**: a prop in the hand is left out unless the user says it belongs to the character; write `hands empty` in view 2 or 3 when you leave it out.
- **Lettering or a print that belongs to the outfit**: name it in SIGNATURE, and change "text," in EXCLUDE to "added text," so the model keeps it.
- A non-photoreal production (3D, drawn): ask first. The PHOTOREAL DETAIL, FINISH and EXCLUDE parts are written for a photographed person and need the user's word before they change.

Describe a real person only by what is visible. Do not name who it might be.

## From a description (no image yet)

The same sheet when there is only text. Derived on 2026-12-19 from the prompt above: the reference paragraphs are replaced by the identity string, the rest is the same LAYOUT, LIGHT, FINISH and EXCLUDE, so the sheet has the same form. **Not yet tried.** The identity string is written by the contract in the director's `continuity-bible.md` and goes in verbatim.

```text
Photorealistic character reference sheet of one person, the same person in every view: [identity string, verbatim].

SIGNATURE (optional): [1–3 defining traits that make this character recognizable, e.g. "smudged black eye make-up, hot rouge on cheeks, torn layered skirt"]. These traits must be clearly present and unchanged in every view — never reduced, tidied or made subtle.

CHARACTER: [age, build, height, posture, resting expression, and the full outfit garment by garment with colours and materials].

PHOTOREAL DETAIL: Render everything as a high-resolution photograph of a real person in real clothing.
- Skin texture: true pores, lines, marks and texture; fine vellus hair where light grazes; no smoothing and no exaggeration.
- Skin color is never uniform: render it as a map of zones that differ in thickness, blood flow, pigment, oil and roughness, each with its own hue, value and sheen — subtle, true to the described complexion, never blotchy:
  - thin, translucent skin (eyelids, under-eye, temples, inner eye corners): slightly cooler, faintly violet or bluish, fine veins where visible;
  - flushed areas (nose tip and wings, cheeks, ears, chin, knuckles, around nails): warmer and redder;
  - deeper areas (around the eyes, mouth corners, neck creases, knuckles, elbows): slightly darker in value;
  - oily zones (forehead, nose bridge, central face): finer sheen, larger pores on the nose; drier zones (outer cheeks, jaw, lip edge, backs of hands): matte and slightly rougher;
  - beard area on men, even clean-shaven: faint blue-grey shadow;
  - subsurface light: warm reddish glow where skin turns from light into shadow and through thin edges such as ears and nostrils.
  On deep skin tones the variation shows mostly in value and undertone: darker around eyes and mouth, ashier dry areas, warm reddish-brown sheen on high planes.
- Hair: individual strands and flyaways, natural density, root and color variation; brows, lashes and facial hair as individual hairs.
- Make-up and grime: real material on skin, with the intensity, smudging and wear described.
- Clothing and accessories: true fabric weave, knit or grain, real seams, stitching, creases and folds from the body underneath; material-correct response to light for cotton, wool, leather, waxed, synthetic and metal; wear, fading, stains and damage as described.

LAYOUT: Plain solid medium-gray seamless studio background across the entire sheet. Views in one horizontal row, left to right:
1. Head-and-shoulders portrait, near-frontal: head and shoulders turned only about 5 degrees from straight-on, face almost square to the camera, both ears visible, the far cheek line still visible beyond the nose, eyes looking into the lens, the character's own resting expression; 85 mm perspective at eye height, focus on the eyes. Larger than the other views.
2. Full-body front view, the character's natural standing posture, arms at the sides or slightly away when the outfit needs it, head to toe visible; camera at chest height, 50 mm perspective, no foreshortening.
3. Full-body back view, same stance, head to toe visible.
Identical outfit, proportions, height, scale and signature traits across all views; the back of the outfit consistent with its front in style, era, fit and condition.

LIGHT: Large soft key about 40 degrees to one side and slightly above, gentle fill about one stop under, faint separation from the background. Natural three-dimensional modelling of face, body and fabric while every feature stays readable. Same light on all views; no hard shadows, flat frontal light or colored light.

FINISH: Accurate color with natural hue variation in skin, restrained contrast, sharp at the focus plane with natural optical falloff, fine organic grain. Clean layout, generous spacing.

EXCLUDE: text, labels, borders, swatches, extra people or views; airbrushed, waxy, plastic or CGI-looking skin and fabrics; flat single-tone skin; blotchy or patchy redness; uniform noise in place of texture; fashion or glamour posing; any drift toward a more conventional, younger, cleaner or prettier person than described.
```
