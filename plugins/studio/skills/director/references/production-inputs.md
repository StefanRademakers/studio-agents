# Production inputs: own style, supplied sheets, location layouts, series bible

The user can hand over decisions before the run starts. Supplied inputs win over anything the skill
would propose; the skill only fills the gaps and says which gaps it filled.

## 1. Style: medium, director lens, or the user's own definition

Three inputs that may be combined; the intake always offers all three.

- **Director lens** from the list in `director_styles/` (21 modules), or any other director from
  general knowledge, structured the same way as a module (decoupage habits, staging, lens and
  move choices, light, rhythm, what the lens is NOT). Several modules are written in Chinese:
  read them, output stays English/Dutch.
- **Medium / render style** (live action, 3D feature animation, 2D, stop-motion, claymation...).
- **Own definition**: sentences, reference films or series, frames, a mood board, a previous
  episode, a saved series style.

### Medium plus lens

The lens decides **direction**: what the camera does and why (shot sizes, symmetry, lens length,
staging, cutting rhythm, light logic). The medium decides **rendering**: materials, shading,
character design, surface look. "3D feature animation directed by Kubrick" therefore means:
one-point symmetric frames, wide lenses, slow push-ins and long held wides in the shot plan, in a
stylized 3D animation look in the STYLE block. Adapt lens rules that the medium changes (in
animation "natural light only" becomes motivated light designed in the same spirit).

In prompts, describe the look instead of naming studios or directors ("stylized 3D feature
animation, soft subsurface skin, expressive proportions" rather than a studio name; "symmetrical
one-point perspective, wide-angle lens" rather than "Kubrick style"). Names are often ignored or
blocked by models; concrete visual language transfers.

Turn the result into the STYLE / LIGHT / CAMERA blocks (see `token-and-asset-rules.md`) and show
them back for confirmation. Once confirmed, they go into the series bible (§4).

## 2. Supplied sheets and images

Per token the user may give: a file path, a Studio media asset, a CharacterNux character, or a
photo of a real actor or location they have the right to use.

- Read the image when it is accessible. Write the identity/lock string and the anchor from what is
  actually visible; never invent unseen attributes. If it cannot be opened, keep the token and ask
  for a one-line description instead of guessing.
- Mark the sheet `supplied` and write no sheet prompt for it. Check coverage: does it give the views
  the shot plan needs (a profile, full body, the reverse side of a room)? Propose only the missing
  ones, derived from the supplied image (edit or reference generation, not a fresh design).
- Never "improve" a supplied sheet's look to match the STYLE block; the sheet is the identity
  authority, the blocks set the shot look.
- CharacterNux characters keep their own name as token (Studio lowercases it); reuse it.

## 3. Location layout (optional)

Only when the user supplies one or the series bible has one; never ask for it as a requirement.

A known location gets one fixed layout, used by every scene that plays there. It prevents the
room from re-arranging itself between scenes and between shot and reverse.

Accept: a floor plan or sketch image, photos of the real location, a previous bible entry, or a
text description. Store it in this text form (and keep the image as `layoutImage` if supplied):

```yaml
location: "@kamer"
size: "about 3.5 m wide, 4.5 m deep, 2.7 m high"
viewpoint: "standing in the doorway, looking in"   # defines left / right / back / front
walls:
  left:  "tall white-framed window, cast-iron radiator under it; pine desk right of the window, one bare nail above it"
  back:  "bare pine shelf at 1.4 m"
  right: "white door to the hallway (green-grey linoleum, overhead fluorescent)"
  front: "the doorway wall itself: light switch, coat hook"
floor: "pale worn pine boards"
lightSources: ["window, left wall: late-afternoon sun", "hallway fluorescent through the door"]
plates:   # one per main camera direction; supplied or to generate
  - { id: "plate-a", from: "near the door", facing: "left wall (window, desk)", file: null }
  - { id: "plate-b", from: "beside the window", facing: "right wall (door)", file: null }
```

Rules:
- The shot plan names, per setup, where the camera stands and which wall it faces, and which plate
  it binds. The OTS pair and every reverse use the opposite plate.
- Prompts describe positions relative to fixtures ("by the window", "in the doorway"), not only
  screen-left/right.
- Never move a fixture to make a shot easier. If the story needs a change (a box appears, the door
  is closed), it goes in the state ledger.
- Plates follow the layout; generate them from the layout text plus any supplied photo.

## 4. Series bible

For a series, keep one bible file next to the episodes (e.g. `bible/series-bible.json` or `.md`)
with the confirmed blocks, every asset (token, role, identity, anchor, sheet file and status),
every location with its layout and plates, and wardrobe variants.

- At intake, ask whether a bible exists; if so, read it first and reuse it: same tokens, same
  sheets, same layouts, same blocks. Ask only about what is new in this episode.
- After Checkpoint B, append new assets and locations. Never rename or silently change an existing
  token, sheet or layout; propose a change and let the user decide.
- `story.json` per episode refers to bible tokens; it does not copy the bible.
