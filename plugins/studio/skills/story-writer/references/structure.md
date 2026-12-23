# Structure and beats (features, episodes)

For anything up to about 20 minutes use `short-film.md` instead.

## Choose a structure by the story, then let Scriptnux lay it out

Scriptnux knows the structures and their proportions; do not carry percentages here. Query `templates` (group
Structure) and put the chosen one on the board with `board.structure`; it lays out acts and steps as beats with
their questions. Pick by what the story is:

| Story | Structure |
|---|---|
| A goal pursued against growing opposition | Three Acts, or Four Acts when the middle sags |
| A feature with many movements, a road or a heist | Eight Sequences: each sequence a small film with its own question |
| A mainstream genre feature where every beat must land | Fifteen Beats |
| A journey out and back, change through trial | Hero's Journey (use it as a checklist, never as a formula) |
| An episode, a character who returns changed | Story Circle |
| A short film or a commercial | Short Film Beats (`short-film-beats`, see `short-film.md`) |

## Work in this order

1. **The ending first.** The final image and what it proves (the controlling idea). Everything aims at it.
2. **The opening**, as the mirror of the ending: what is different at the end must be visible at the start.
3. **The two turning points**: the event that ends the beginning (no way back) and the one that starts the end
   (the lowest point, the last chance).
4. **The midpoint**: a reversal or revelation that changes the goal or raises the stakes; often the mirror of
   the low point (false victory or false defeat).
5. **Fill the middle** with attempts that fail for reasons that come from character and opponent, each raising
   the cost.

The last act is usually the shortest; a long last act needs escalation of its own. Named structures (Hero's
Journey, Story Circle, Fifteen Beats) describe stories, they do not make them: readers mark down scripts that feel
built from a formula. A sagging middle: `middles-and-endings.md`, The engine of the middle.

## A beat

A beat is a change in the value of a scene or a sequence (safe to threatened, together to alone, ignorant to
knowing). Each beat on the board gets: a title, one sentence of what happens, and the value in and out. If the
value does not change, it is not a beat. (`studio:director` uses the same definition when it breaks scenes into
beats: `../director/assets/beat-sheet-template.md`.)

## Genre and television

Every genre has a promise and obligatory scenes: `genre.md`. Pilots, episodes and series: `television.md`; arcs
across episodes and series of shorts: `series-arcs.md`. The middle, the crisis, endings, openings and payoffs:
`middles-and-endings.md`. Rhythm across scenes: `rhythm-and-breath.md`.

## Lands in

The board: `board.structure {structure}` for the frame, `beat.add` and `beat.update` for the beats, `outline.set`
for lanes over the pages (`scriptnux-landing.md`). There is no link from a scene to a beat yet: name the beat in
the scene summary.
