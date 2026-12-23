# Treatment and step outline

## Treatment

The story told in prose, present tense, without dialogue (a line of it only where the story turns on it).
It is a reading document for the writer and for a producer: it shows whether the story works before scenes
exist.

- **Length:** a short film half a page to two pages; a feature three to ten pages; a series a pilot story plus
  the season in a page.
- **Write what is seen and felt,** and what the characters want and hide (subtext may be named here, never in
  the script itself).
- **Beginning, Middle, End** headings in Scriptnux's Treatment template; keep each turning point visible as the
  first sentence of a paragraph.
- **Cut what does not move** the story. A paragraph that only describes is a candidate to cut.
- The treatment must agree with the beats on the board; when they disagree, ask the writer which is true and
  update the other.

## Step outline

One row per scene, before any page is written:

| Field | Holds |
|---|---|
| Heading | INT./EXT. place - time |
| One sentence | what happens |
| Value | in and out (hope to doubt); for a scene that gives rather than turns, `held: <value>` |
| Beat | which beat of the board it serves |
| Purpose | what this scene does that no other does |
| Gives | what the scene gives and its direction against the previous row (`rhythm-and-breath.md`); for a confrontation also its rung (`characters.md`) |
| Audience question | what the viewer should be asking at the end of the scene |

Then run the **delete test** on each scene: remove it and ask what the audience would miss. A change, but also a
feeling given time to land, company, a laugh, rest before a push, or knowledge they wanted. If they would miss
nothing, cut it or merge it. Check: every scene turns a value or gives one of those named things; no scene is pure
exposition; read the `Gives` column for rhythm (`rhythm-and-breath.md`, The rhythm check); no two neighbouring
scenes do the same job; the scene count fits the runtime (`short-film.md` for shorts).

For a short, a row is a **turn or a breath**, not necessarily a new heading: continuous action in one place stays one scene with
several rows. Where the outline simply follows from agreed beats, say so at the stop instead of inventing
alternatives; offer only the one or two places where it could go another way.

## Plant and payoff ledger

Under `Ledger` in the Treatment (`decisions.md`, heading order), a table kept from the outline on:

| Item | Planted (scene) | Pays off (scene) | Status |
|---|---|---|---|
| The spare key under the pot | 2 | 7 | open |

Status is `open`, `paid` or `cut`. Every payoff is planted before it is needed, and every plant pays off or is cut. Comedy runners and callbacks are
payoffs too.

## Knowledge table

Per sequence (features, thrillers, mysteries, anything with a twist): who knows what, the audience, the protagonist
and the opponent. Decide for each secret whether the audience knows it before the character (suspense) or with the
character (surprise). A twist is fair only if the clues were on screen.

| Secret | Audience | Protagonist | Opponent | From scene |
|---|---|---|---|---|
| The partner is alive | knows (suspense) | does not | knows | 18 |

Use it also to set the distance of a threat: telling the audience early that the victim is safe keeps a comic
mystery comic.

**Clue matrix** (mysteries, twists): a second table under `Ledger`, one row per clue.

| Clue | Planted (scene) | Reading A (innocent) | Reading B (true) | Who saw it | Revealed (scene) |
|---|---|---|---|---|---|

Every clue the reveal uses has a row; a clue with no Reading A glows and is spotted too early. Mark the first scene
where the audience could name the answer from the matrix: if that is more than one sequence before the protagonist
does, hide a clue or give a second suspect the same readings, so the lead is not left looking slow.

## Producibility

For Studio productions add, per scene, the producibility flags (`ai-producibility.md`) as a note for the
director.

## Lands in

The step outline becomes scenes in the script: `scene.add {heading}` per row, then `scene.title` and
`scene.summary` (one sentence, plus "Beat: ..."). Use one `batch` for the whole outline; tracking as in `scriptnux-landing.md`, Safety. A separate Step Outline document (template
`step-outline`) is an alternative when the writer wants it apart from the script.

## Pitch documents

When the writer needs to send the story out: a **one-pager** (title, logline, a paragraph of story, why now, tone, the
writer in two lines), a **query letter** (Scriptnux template `letter`), a **fund statement** (the fund's own questions,
usually why this story, why you, why now, and how it will look). Each is a Text Document tab; written from the
Treatment, never inventing facts about the writer.
