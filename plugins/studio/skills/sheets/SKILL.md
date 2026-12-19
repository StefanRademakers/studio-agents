---
name: sheets
description: Make reference sheets for a MediaVibe Studio production - character sheet, location plate, object or prop sheet, wardrobe sheet - from a description, a photo, an existing image or the characters of a screenplay, each with a ready sheet prompt made specific to the supplied image. Asks first what is wanted. Use for "maak een character sheet", "object sheet", "location plate", "sheets voor deze personages", "haal de belangrijkste objecten uit dit beeld", "props sheet", "scene dressing", "turnaround", "reference sheet", "maak assets voor deze scene". Inside a full story-to-storyboard run the studio:director skill makes the sheets itself with the same templates; this skill is for sheets on their own. Prepares prompts and, when asked, the GenAI composer in Studio. Does not submit paid generations.
metadata:
  version: "0.4.0"
---

# Studio Sheets

A sheet is the ground truth for one identity: one character, one location, one object or object group. It exists so that every later frame can bind it as a reference and so that a person can check a result against it. A sheet carries no story, no mood and no scene lighting.

Chat in the user's language; sheet prompts are in English. Keep it short: a table of assets, then the prompts.

## Two routes

**From a reference image** (a photo, a still, a rough generation of the person or object). This is the usual route. Use Stefan's own proven prompts, which are baselines: every line stays, only the marked places change.

| Sheet | Prompt |
|---|---|
| Character reference sheet, always one form: large portrait, full body front, full body back, 16:9 | [prompts/character-sheet.md](prompts/character-sheet.md) |
| Object reference board, 2×2 in 1:1: front, right side, top, 3/4 hero | [prompts/object-sheet.md](prompts/object-sheet.md) |
| Object reference row, three views in 16:9: front, right side, 3/4 hero | [prompts/object-sheet.md](prompts/object-sheet.md), second prompt |
| One object, clean, 3/4 in the studio | [prompts/object-sheet.md](prompts/object-sheet.md), third prompt |
| Key objects board: the most important objects of a scene image, each alone in its own panel | [prompts/props-from-scene.md](prompts/props-from-scene.md) |
| Props and scene dressing sheet: everything movable in a scene image, clusters and shelf order kept | [prompts/props-from-scene.md](prompts/props-from-scene.md), second prompt |

**From a description only** (no image yet): a character sheet uses the description version in the same `prompts/character-sheet.md`, so it has the same form. Objects, location plates and wardrobe sheets use the templates of the director, in [token-and-asset-rules.md](../director/references/token-and-asset-rules.md) ("Sheet templates"). They need an identity string or LOCK string first, written by the contract in [continuity-bible.md](../director/references/continuity-bible.md) ("The identity string contract"). That file belongs to the studio:director skill, installed beside this one; if it is missing, say so in one line and do not write those templates from memory.

Character sheets are 16:9. The object board is 1:1, the three-view object row 16:9. Location plates take the aspect of the production.

## Ask what is wanted

Ask before writing, in one short batch, each question with a proposed answer. Skip what the request or the image already answers. **At most four questions.** Everything else you decide yourself and list in one line as "I assumed", so the user can correct it without being quizzed.

- **Which sheet**: character sheet, object board, single object, key objects from a scene, props and dressing sheet, location plate, wardrobe sheet. For several identities: one sheet each.
- **From what**: which image belongs to which identity. Without an image, say that the sheet will be written from the description and offer to wait for one.
- **For a character**: which person, when the image shows several; is the outfit in the image the outfit of the sheet; does something held or worn belong to the character (a prop in the hand, lettering on a shirt). The form of the sheet is fixed and is not a question.
- **For an object**: which thing in the image is the object; the 2×2 board in 1:1 or the three-view row in 16:9; do the standard views fit or is another view needed (back, open, underside); does lettering on it belong to it.
- **For objects out of a scene image**: first read the image and show a ranked list of the objects you see, then ask how many and which. The steps are at the top of `prompts/props-from-scene.md`.
- **The look**, only when the production is not photoreal.
- **The model** is not a question. A sheet from a reference image is an edit-type job: propose GPT Image 2 with its edit workflow (the director's routing table names it for character and object sheets), mention Nano Banana Pro edit as the alternative, and use what the user has selected when they have.

## Make the prompt specific to the image

When an image is supplied, look at it and adapt the prompt to that person or object. Each prompt file ends with the places that may change and how. The rule in short: the baseline carries the craft, the image supplies the particulars.

- Name what is in the image in plain words where the prompt has a slot or a generic noun.
- Write down the particulars a model tidies away first: the signature traits of a person, the dents and badges of an object.
- Add only what the image does not show and the user told you. Never guess, and never describe a real person beyond what is visible or name who it might be.
- Do not rewrite, shorten or reorder the baseline. If a line of it does not fit this image, say which line and why, and let the user decide.

The baselines are finished prompts: do not reshape them to a model's rule file. Take only one thing from the rule file of the chosen model ([models/index.md](../genai-helper/models/index.md) in studio:genai-helper): how that model wants a bound reference named.

**A source in coloured or low light** (a stage spot, amber lamps, near darkness): true colours cannot be read from it. Say so, name the colours you assume in the prompt, and offer to wait for a better lit image when colour matters.

## The run

1. **Registry.** One row per identity: token, kind (character, object, object group, location), sheet type and canvas, source image, status. Use the production's existing token when the user or a director run supplies one; otherwise propose a lowercase name without spaces from the role (`@zangeres`, `@jurylamp`) and mark it as a proposal. An identity string or LOCK string is only needed on the description route.
2. **Order.** Locations and objects first, then characters.
3. **One prompt per sheet**, specific to its image. In a sheet prompt the token is only the name of the sheet; do not write `@token` as if a reference existed when none is bound.
4. **Several characters who share scenes**: record each height, and offer one extra line-up image (all on one ground line, same light) so relative size is fixed before any shot.
5. **Stop.** Show the registry and the prompts. Sheets are approved by the user, not by this skill.

When the views of a character disagree with each other, make the views as separate images from the same reference and compose the sheet; say so instead of retrying the same prompt. Why sheets drift is in sections 4 and 5 of `image-model-adapters.md`.

## In Studio

Only when the user asks to put it into Studio. How to operate Studio is not written here: read the guide in the system (`query_api framenux guide`, job `genai.compose`) and the live catalog.

- Prepare the GenAI composer with the sheet prompt and the chosen workflow. Attach the reference image(s) the sheet is made from and use the token the composer gives them; set the aspect ratio that belongs to the sheet.
- **Never submit.** Generating costs money; the user presses Generate, or gives an explicit count for a batch. A request for sheets is not a request to generate.
- After approval, record where each sheet lives (the file or the asset id in the project's library) in the registry row, under a name that is the role or the token.
- A sheet that is replaced gets a new asset id. Composer drafts and blocks that bound the old one are then stale: list them and rebind, do not assume the name is enough.

## Check before calling a sheet good

Compare the picture with its prompt line by line: everything it asks for is there, and nothing it excludes. Beyond that:

- Character: the sheet has the fixed form (16:9, large portrait left, full body front, full body back, grey, nothing else); it is the same person as the reference in every view; the signature traits are present and not tidied.
- Object: the same object as the reference in every panel, with its particular details.
- Location plate: the dominant light source can be seen in its effect.
- Every sheet: no story, mood or camera move in the prompt.

Judge the picture when there is one, and say when there is not. A checked prompt is not a checked sheet.

## Deliver

The registry table, then one prompt per sheet under its token, then what is still open (approval, missing sources, sheets skipped because an image exists). No rationale per sheet unless a choice is not obvious.
