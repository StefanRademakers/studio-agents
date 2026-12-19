# Objects taken out of a scene image

Two prompts for getting props out of an existing image of a scene or location. Bind the scene image(s) in the composer.

- **Key objects board**: the few objects that matter, each isolated in its own panel. For props that shots will bind as references.
- **Props and scene dressing sheet**: everything movable, with clusters and shelf order kept. For rebuilding the same place from other angles.

## Before writing: read the image and propose the list

This is the step that makes the board work. Do it for both prompts, and always for the key objects board.

1. Look at the image(s) and list the movable objects you can actually see, one line each, in plain words that could only mean that object ("black flight case on castors, upright", "fresnel lamp with barn doors on a steel tripod").
2. Rank them by how much they matter for the production: what characters touch or use, what identifies the place, what will be seen close, what recurs across shots. Large and distinctive before small and generic.
3. Show the ranked list and ask: how many (propose a number that fits, usually 4 to 8), which to drop or add, and whether similar items count as one entry or as separate ones (two flight cases of different build are two objects).
4. Mark what you cannot see well enough. An object that is half hidden or tiny in the source will be partly invented: say so and let the user decide to keep it, give a better image, or leave it in the dressing sheet as part of a cluster.

Never list an object that is not visible. Leave out people and architecture. Furniture that only dresses the room stays out; a piece of furniture a character uses or that carries the scene (the audition chair, the jury table) is a prop: put it in the ranked list and mark it "furniture".

## Key objects board

Derived on 2026-12-19 from Stefan's example board (a costume rack, three flight cases, two fresnels on stands and a light bar, each alone on grey) and from the fidelity rules of his dressing sheet below. **Not yet tried.** Fill the numbered list from the agreed selection; keep the rest.

```text
Transform the reference image(s) into a high-resolution, source-accurate KEY OBJECTS REFERENCE BOARD of exactly these [N] objects from the scene, and no others:

1. [object, in plain words that identify it in the image, with the details that must survive]
2. [object]
3. [object]

One panel per object. Every panel shows one object alone, complete and uncropped, in a 3/4 view from slightly above its front corner. Not a moodboard, redesign or generic catalogue.

SOURCE EVIDENCE
Use all images together: wide views for size and proportion; close-ups for shape, material and detail; alternate angles for verified construction. One entry per physical object. Keep similar but separate objects distinct.

SOURCE FIDELITY
Preserve each object's identity, silhouette, proportions, apparent scale, construction, components, colors, materials, finish, patterns, texture, transparency, age, scratches, dents, stains, wear, fading and irregularities. Never redesign, modernize, beautify, clean, repair, simplify, standardize or replace an item. Do not invent logos, titles, text, artwork, packaging or product features. Do not merge objects.

OCCLUSION
Reconstruct hidden parts only as simple continuations strongly supported by evidence. No invented backs, handles, controls, patterns or text.

LAYOUT
One coherent 16:9 board, clean grid of panels with thin even gaps. The most important object may take a taller panel on the left; the others share the remaining space in equal panels. Objects keep their relative scale to each other where the grid allows.

STUDIO (every panel)
Professional photography studio, solid neutral mid-grey seamless backdrop and floor. Object placed directly on the floor, centered, filling the panel without cropping. Soft even lighting from all sides, every surface clearly visible, minimal soft contact shadow, no dramatic shadows, no ground reflections, no depth of field. Ultra sharp, neutral color grading. A lamp or light fixture keeps the on or off state it has in the source.

EXCLUDE
People, faces, body parts and silhouettes; walls, floors, doors, windows and other architecture; any object not in the list; duplicates of a listed object; text, labels, numbers, borders, graphics and watermarks; props, pedestals and decorative stages.
```

Making it specific:

- Each list line names the object and the two or three details a model would lose (the dented corner, the mismatched castor, the faded green dress on the rack).
- A set that belongs together (a rack with its costumes, a tray with its glasses) is one entry; say what it holds.
- Lettering that belongs to an object is named in its line, otherwise "no text" removes it.
- When the user wants names under the objects, replace "text, labels, numbers," in EXCLUDE by one line: "One short English label under each object, exactly as listed." Labels in generated images are often misspelled; say so.
- More than about eight objects: split into two boards rather than shrinking the panels.

A sheet of one object out of a scene: when the object is large and clear in the scene image, use the board prompt in [object-sheet.md](object-sheet.md) directly on the scene image, naming the object. When it is small, dark or half hidden, go in two steps: first the single-object prompt to get it alone and clean, let the user approve that image, then the board from it. An approved panel of a key objects board is also a good source.

## Props and scene dressing sheet

Stefan's proven prompt, given 2026-12-19. Baseline: keep every line.

```text
Transform the reference images into a high-resolution, source-accurate PROPS AND SCENE DRESSING REFERENCE SHEET documenting movable objects and arrangements. Recreate the same scene from new angles. Not a moodboard, redesign or generic catalogue.

SOURCE EVIDENCE
Use all images together: wide views for placement, size and grouping; close-ups for shape, material and detail; alternate angles for verified construction. One canonical entry per physical object. Keep similar but separate objects distinct, and rooms separate. Resolve conflicts using clearest visible evidence, not invention.

INCLUDE MOVABLE DRESSING
Sculptures, figurines, masks, ceramics, ornaments, collectibles; framed art, prints, posters, photos, mirrors, signs; books, magazines, binders, notebooks, papers; computers, monitors, peripherals, cameras, phones, speakers and electronics; lamps, tools, office/craft supplies, loose cables; cups, bottles, kitchen/utility/hobby objects; toys, games, models; cushions, blankets, curtains, bags, loose rugs and textiles; baskets, boxes, trays, bins, organizers and containers; complete plants with planters, flowers, branches, fruit, shells, stones and natural decorations. Include other clearly visible props; never add unseen items.

EXCLUDE
All people, faces, body parts, clothing and silhouettes; architectural walls, floors, ceilings, doors, windows, beams, columns, stairs, fixed radiators, structural pipes and installations; complete desks, tables, chairs, sofas, beds, wardrobes, cabinets, shelving and other large furniture; material swatches. Simplified supports allowed only in context panels.

SOURCE FIDELITY
Preserve each object's identity, silhouette, proportions, apparent scale, construction, components, colors, materials, finish, patterns, texture, transparency, reflections, orientation, construction character, age, scratches, dents, stains, wear, fading and irregularities. Keep authentic clutter. Never redesign, modernize, beautify, clean, repair, simplify, standardize or replace an item. Do not invent logos, titles, text, artwork, packaging, screen interfaces or product features. Do not merge objects.

THREE EXTRACTION LEVELS
1. HERO OBJECTS: Isolate distinctive, readable objects individually using one source-supported canonical view. Add a second verified angle only when essential.
2. RELATED SETS: Keep naturally associated items together (pens in holders, matching ceramics, stacked notebooks, bowls and contents, toys, plants and pots). Preserve arrangement and scale.
3. DENSE CLUSTERS: Keep crowded shelves, baskets, containers and displays grouped when isolation requires invention. Preserve approximate count, recognizable forms, color rhythm, size variation, density, spacing, empty areas, stacking, overlap, orientation and silhouette. Never tidy clusters.

SHELF AND DISPLAY CONTINUITY
Use contextual panels for shelves, cabinets, walls and displays. Preserve exact compartment, horizontal/vertical order, relative height and spacing, overlap, stacking, orientation, colors, density and negative space. Do not redistribute, center, symmetrize, remove clutter or fill gaps.

OCCLUSION
Reconstruct hidden parts only as simple continuations strongly supported by evidence. No invented backs, handles, controls, patterns or text. Keep tiny/ambiguous items inside their source cluster rather than creating imagined individual objects.

TEXT, ART AND SCREENS
Preserve observable composition, shapes, colors, frames, mounting and packaging. Reproduce only clearly legible text; otherwise use indistinct source-like marks. No invented brands, titles or replacement artwork. Retain screen geometry, bezel, brightness and broad UI colors without invented readable UI.

BOARD CONTENT
One coherent professional 16:9 board with applicable labeled sections: Hero Props; Decorative Objects and Art; Books and Paper; Electronics and Functional Objects; Household/Hobby Items; Storage; Plants and Natural Elements; Clusters and Shelf Dressing; Placement and Context; Relative Scale. Isolate hero cutouts, retain contextual clusters and meaningful placement. Don't force tiny objects into separate cutouts.

PRESENTATION
Neutral mid-grey background, clean grid, concise English labels, even neutral lighting, minimal soft contact shadows, sharp detail, consistent group scale and restrained production styling. No dramatic product photography, decorative stages, unrelated imagery, stock replacements, idealized arrangements, people or duplicated props.

FINAL
Props and scene dressing only. Preserve the actual individual objects, groupings, shelf arrangements, plants, relative scale, density, negative space and lived-in character, enabling faithful reconstruction from other viewpoints.
```

Making it specific: this prompt is written to work on any room, so change little. Add one line after the first paragraph that names the hero objects from the agreed list ("Hero objects in this scene: ..."), and remove from BOARD CONTENT only the sections this scene clearly has nothing for. A piece of furniture the user wants as a prop is named as an exception to EXCLUDE.
