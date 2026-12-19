# Tokens, assets and sheets

## Token rules (must match Studio)

- Format `@name`: lowercase letters and digits, no spaces, hyphens, underscores or dots. Studio's
  Framenux `timelineReferenceTokenBase` and the GenAI composer lowercase names and strip
  separators, so `@Room_Object-Sheet` becomes `@roomobjectsheet`. Write the normalised form.
- Short, in the production's working language, readable in a prompt: `@vader`, `@dochter`,
  `@sleutel`, `@kamer`, `@kamerobjecten`.
- One token per identity. A duplicate gets a suffix in Studio (`@kamer_2`); avoid it by naming.
- Never rename a token once shots reference it; across episodes the series bible keeps them.
- Roles (references on Framenux prompt and direction blocks): `character | location | prop | style | other`.
  Object groups are `prop`; a look/mood reference image is `style`.
- In the GenAI composer the bound tokens are renumbered per provider (`@image1`…, or prose for
  Higgsfield). That is the recipe layer's job; prompts written here keep the named tokens.

## Registry row

| Field | Content |
|---|---|
| token | `@dochter` |
| role | character / location / prop / style / other |
| sheet | character-sheet, location-plate, object-sheet, wardrobe-sheet, none (existing image) |
| identity / lock string | recipe: `continuity-bible.md` → "The identity string contract" (30–50 words; age, 2–3 face-structure facts, one checkable landmark, hair, one wardrobe anchor last). Locations and props: the LOCK string — fixed architecture or geometry, materials, one checkable landmark |
| anchor | 8–15 words from the identity string: the landmark plus the wardrobe anchor. Used in shot prompts when the sheet is bound |
| status | todo / generated / approved (+ file or Medianux asset id) |

## Identity text when a reference is bound

The image-model prompt skills used in Studio (openai-imagegen, nano-banana-pro) prefer a direct
reference relation over exhaustive re-description. The continuity bible prefers the verbatim
identity string. Resolve per shot:

- **Sheet bound as reference** (normal case in Studio): token + its role relation + the short
  anchor. `@dochter (identity, hair and cardigan from her reference; small mole above the left
  corner of the mouth)`.
- **No reference bound, or a text-only model**: paste the full identity string verbatim.
- Never paraphrase either form between shots. Copy, do not retype.

## State ledger

One line per changing item: `@sleutel: vaders binnenzak (01–08) → zijn hand (09–10) → haar hand
(11) → aan de spijker (13)`. Wardrobe states the same way (`@vader jas open 01–07, dicht 08–12`).
Every shot prompt states the item's current state when it is in frame.

## Global blocks

- **STYLE**: medium and look in concrete visual terms (stock or sensor feel, grain, palette with
  the one accent colour, skin and texture policy). No empty quality words.
- **LIGHT**: the motivated source(s), direction in the world (not per camera), colour
  temperature, contrast ratio, what falls into shadow, and how secondary spaces differ.
- **CAMERA**: lens kit in mm, default height, move budget (which shots may move), matched lens and
  distance for shot-reverse pairs, aspect. Per-scene axis lives in the scene, not here.
- Paste the blocks unchanged into every frame prompt. A shot that needs a deviation states it
  in its own text ("exception: handheld"), it never edits the block.

## Sheet templates

Character sheets are 16:9, object sheets 1:1 (Stefan, 2026-12-19). When a reference image of an object exists, the
studio:sheets skill has Stefan's own proven prompts for it (`../sheets/prompts/`); the object template below is
for a sheet written from a description.

Sheets carry no lighting opinion and no story: flat light, neutral background, neutral expression.

**Character sheet**

A character sheet always has one form (Stefan, 2026-12-19): 16:9, plain mid-grey studio, three views in a row. A large
head-and-shoulders portrait on the left, the full body from the front, the full body from the back. The same soft
light on all three. The prompt for it is owned by the studio:sheets skill:
`../sheets/prompts/character-sheet.md`, with one version for a reference image and one for a description
(where the identity string goes in verbatim). Use that file; do not write another layout. For close shots bind the
portrait, for wides the full body, when the tool takes several reference images.

**Location plate**
```text
Location plate for @token, no people. [size, camera height, angle, mm — the scene's widest setup].
[LOCK string verbatim]. [LIGHT block, naming the dominant source]. [foreground / mid / background
layers]. [STYLE block]. [aspect]. Empty room, no figures, no animals, no text.
```
Add a second plate from the reverse direction when coverage looks both ways (OTS pairs).

**Object sheet**
```text
Object reference sheet for @token on plain mid-grey: [LOCK string verbatim]. Views: front, back,
and held in a hand for scale. Flat even light, soft contact shadow only, true colours. 1:1. No
text, no packaging, no extra objects.
```
Object groups (`@kamerobjecten`): each object isolated in a grid, same light, one label-free row.

**Wardrobe sheet** (only when a costume change matters on screen): the character's full body
front and back in the new outfit, identity string unchanged except the wardrobe anchor.

## Order and approval

1. Location plate(s) and object sheets first: cheap, they settle palette and geometry.
2. Character sheets.
3. User approves; record file / Medianux asset per token.
4. Only then frames, every frame binding the approved sheets of the tokens it names.
