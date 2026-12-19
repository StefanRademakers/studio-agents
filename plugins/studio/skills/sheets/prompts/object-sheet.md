# Object reference board and single object in studio (from a reference image)

Stefan's proven prompts, given 2026-12-19. Baselines: keep every line. Bind the reference image in the composer.

Canvas: the 2×2 board is **1:1**, four views fill a square best. The three-view row is **16:9**. The single object follows the user's choice, 1:1 when none is given.

## Object reference board, 2×2

```text
Create an ultra-realistic studio reference board of the object shown in the reference image.

The board must present the same object with identical design, proportions, materials, and details.
Do not redesign, modify, or invent any features.

All views must represent the same object identity.

Overall Layout

Clean 2×2 grid layout
Panels evenly spaced
Solid neutral grey professional studio environment
Seamless studio backdrop and floor
Minimalist presentation
No graphics
No labels
No text
No watermark
No decorative elements

Studio Environment (for every panel)

Professional photography studio
Minimalist solid grey seamless backdrop
Object placed directly on the studio floor
Soft cinematic studio lighting
Even illumination from all sides
Every surface clearly visible
No dramatic shadows
No ground reflections
No depth of field
Ultra sharp image
High detail
Neutral color grading
Object perfectly centered in each panel
Object fills the frame without cropping

Grid Views (2×2)

Top Left — Front View
Straight front-facing view
Camera aligned to the object centerline
Object fully visible
Symmetrical perspective
Preserve exact proportions and materials

Top Right — Right Side View
Perfect right profile view
Camera perpendicular to the object
Entire object visible
Preserve silhouette and geometry

Bottom Left — Top View
Direct top-down orthographic style view
Camera positioned above the object
Object centered and fully visible
Preserve surface layout and proportions

Bottom Right — 3/4 Hero View
Important 3/4 view angle
Camera positioned slightly above front corner
This is the natural perspective hero view
Object fully visible
Preserve shape, depth, and surface materials

Identity Rules

Preserve exact:
shape
proportions
surface materials
color
wear patterns
manufacturing details
panel lines
scratches or imperfections

No stylization
No reinterpretation
No design changes

Technical Quality

Ultra-realistic product photography
High resolution
Studio-grade lighting
Sharp focus
Professional industrial photography look
Clean composite grid presentation
```

## Object reference row, three views, 16:9

A variant of the board above for a wide canvas, asked for by Stefan on 2026-12-19 and derived from his board: the same text, with the layout changed to one row and the top view left out. **Not yet tried on a real object.** Offer it when the sheet has to sit beside 16:9 character sheets or the top view adds nothing; ask which view to drop when the top view matters more than the side.

```text
Create an ultra-realistic studio reference board of the object shown in the reference image.

The board must present the same object with identical design, proportions, materials, and details.
Do not redesign, modify, or invent any features.

All views must represent the same object identity.

Overall Layout

Three panels in one horizontal row
Panels evenly spaced
Solid neutral grey professional studio environment
Seamless studio backdrop and floor
Minimalist presentation
No graphics
No labels
No text
No watermark
No decorative elements

Studio Environment (for every panel)

Professional photography studio
Minimalist solid grey seamless backdrop
Object placed directly on the studio floor
Soft cinematic studio lighting
Even illumination from all sides
Every surface clearly visible
No dramatic shadows
No ground reflections
No depth of field
Ultra sharp image
High detail
Neutral color grading
Object perfectly centered in each panel
Object fills the frame without cropping

Views (left to right)

Left — Front View
Straight front-facing view
Camera aligned to the object centerline
Object fully visible
Symmetrical perspective
Preserve exact proportions and materials

Middle — Right Side View
Perfect right profile view
Camera perpendicular to the object
Entire object visible
Preserve silhouette and geometry

Right — 3/4 Hero View
Important 3/4 view angle
Camera positioned slightly above front corner
This is the natural perspective hero view
Object fully visible
Preserve shape, depth, and surface materials

Identity Rules

Preserve exact:
shape
proportions
surface materials
color
wear patterns
manufacturing details
panel lines
scratches or imperfections

No stylization
No reinterpretation
No design changes

Technical Quality

Ultra-realistic product photography
High resolution
Studio-grade lighting
Sharp focus
Professional industrial photography look
Clean composite row presentation
```

## Single object in studio

For one clean view of an object, or as the first step before a board when the source image is cluttered.

```text
A full view of the main subject in the image placed directly on the studio floor in a professional studio environment. 3/4 view, important 3/4 view. Perfectly centered. Well-lit with soft cinematic lighting. Even lighting from all sides, every surface clearly visible. No dramatic shadows. Minimalist solid grey background, seamless backdrop, clean floor. No props, no pedestal, no extra elements. No ground reflection. No depth of field. 
Fill the frame without cropping the object. Ultra sharp image.
remove any distracting labels or text.
```

## Making it specific to the supplied image

Look at the image before writing. Keep the baseline and make these changes only:

- **Name the object** where the prompt says "the object" or "the main subject", in a few plain words taken from the image ("the bentwood chair with the cracked seat"), so the model cannot pick another item in the picture. Say what is not the object when the image holds several things. In the single-object prompt, which has no identity rules of its own, the naming sentence also carries the two or three details and the colours that must survive.
- **Identity Rules**: add the two or three details of this object that must survive (a dent, a maker's badge, a mismatched leg), as extra lines under "Preserve exact".
- **Board or row.** Default is the 2×2 board in 1:1. Use the three-view row when the user asks for 16:9.
- **Views that fit the object.** Front, right side, top and 3/4 suit most props. Ask before swapping one: a back view for something with a designed back, an open view for a case or a bag, an underside for a shoe. Change only that panel's block.
- **Text on the object.** "No text" and "remove any distracting labels" are about the board and about clutter. When a label or lettering belongs to the object (a cigarette pack, a sign), say so in one line, otherwise the model removes it.
- **A scale view** (held in a hand) only when the user asks: these boards deliberately show the object alone.
