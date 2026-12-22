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
| Value | in and out (hope to doubt) |
| Beat | which beat of the board it serves |
| Purpose | what this scene does that no other does |

Then run the **delete test** on each scene: remove it; if nothing in the story breaks, cut it or merge it.
Check: every scene turns a value; no scene is pure exposition; no two neighbouring scenes do the same job;
the scene count fits the runtime (`short-film.md` for shorts).

For a short, a row is a **turn**, not necessarily a new heading: continuous action in one place stays one scene with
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
