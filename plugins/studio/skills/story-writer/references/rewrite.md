# Rewrite: a new script from the Treatment

The writer has a Treatment (extracted from an old script with `extraction.md`, or developed here) and wants a new
draft, often in the style of a named writer. The rewrite works **clean room**: the old pages are not read again
until the final check. Writers start a big overhaul from a blank page for the same reasons: old sentences anchor the
new ones, the old scene order and lengths pull the draft back, and a new voice is only new when the prose is new. If
the Treatment cannot produce a scene, the Treatment is incomplete: fix it there.

## The brief (one stop before any page)

Agree these in one stop and write them at the top of `Decisions` as constraints:

| Item | Holds |
|---|---|
| Goal | one sentence: what the new draft must do that the old one did not |
| Level | polish, dialogue pass, character pass, structural, page one (table below) |
| Must not change | premise, ending, a character, a relationship, the runtime |
| Keep list | moments the writer wants to keep, each described in a sentence in the Treatment, never as old text |
| Voice | the writer's own, or one lens from `writer_styles/` with its strength (below) |
| Length | target pages (one page about one minute; a lens may run faster, see its parameters) |
| Known issues | from the extraction's issues list, the ones this draft must solve |
| Acceptance | which of the checks at the end matter most |

A request that already says all this ("herschrijf het als Sorkin, zelfde verhaal") needs no questions: fill the
brief, mark the guesses `to confirm`, and show it at the first stop.

## Levels

| Level | Changes | Stays | Clean room |
|---|---|---|---|
| Polish | line edits, trims, clarity | plot, scene order, relationships | no: works on the pages, tracked |
| Dialogue pass | speech only: voice, subtext, exposition | events, staging, structure | no: per scene, tracked |
| Redraft | every page new, in a new voice | every beat, its order, the ending | yes: the default for "zelfde verhaal, in de stijl van" |
| Character pass | an arc, a motivation, a relationship | the main spine where possible | yes for the scenes it touches |
| Structural | scene order, acts, beats, subplots | concept, main characters | yes |
| Page one | everything but the premise | premise | yes |

A character pass already changes the story; treat it as a rewrite, not a polish. Polish and dialogue pass are
Write mode on existing pages (`scenes-and-dialogue.md`), tracked; the rest of this file is for the clean-room levels.

## Lens strength

With a writer's lens (`writer_styles/README.md`), say which layer it may change:

| Strength | The lens changes | Example |
|---|---|---|
| Voice | dialogue and action lines; scenes keep their events and order | "same film, Sorkin's page" |
| Scene | also how each scene is built: where it enters, its engine, its out | "rebuild the scenes as Coen scenes" |
| Story | also the engine, structure and step outline | "what would Gilligan make of this" |

"Zelfde verhaal" with a named writer is a Redraft at strength Scene unless the writer says only the dialogue
(Voice). Voice and Scene keep the Treatment's step outline; Story runs the lens's `Story method` on the Treatment first
(backbone step included) and stops for the writer before any page. Sample then scale: whatever the strength, write
one key scene first, stop, and let the writer approve the voice before the whole script. An approved sample stays
as written unless a later act changes what it rests on.

Where the lens and the Treatment pull apart (a Coen lens and a hero who wins the argument, a lens that avoids a
mystery and a story that solves one), name it at the brief stop with one way to honour both. At Voice and Scene the
Treatment wins; at Story the lens may change it, as `to confirm` lines.

## Before the pages

1. **Step outline** from the Treatment (`treatment-and-outline.md`), one row per scene, with the lens's extra columns
   if it has them. The rhythm check runs here (`rhythm-and-breath.md`).
2. **Voice sheet** per speaking character, in the Treatment under Characters: register and vocabulary, sentence
   length, whether they interrupt, jargon or dialect, what they never say, how the voice shifts after the big turn,
   and three to five sample lines written new. With a lens, the sheet sets the character's voice inside the lens:
   not everyone gets the lens's signature (Sorkin's rally, a Coen register); the module says who does.
3. **The genre's playbook** (`genre.md`, `genres/`) and the Treatment's `Issues`: the brief's known issues come from
   there, so the old script stays closed.
4. **Running ledgers** ready, in the Treatment's Ledger and Facts: the fact register, the knowledge table, plants and payoffs, each character's goal and
   knowledge at every act break.

## Writing, act by act

- A new screenplay tab: `document.new`, then `file.new {template}` with the same title page plus "draft 2"; the old
  script's tab is never written to. Without Scriptnux: a Fountain file or block with that title page.
- New facts the pages invent go into the fact register; those that bear on the plot also get a `to confirm` line in
  `Decisions`.
- A story with a twist or a reveal gets the second read (`diagnosis.md`, Blind read) per act, not only at the end.
- One act per stop (a short: the whole script). Per act: write the scenes from the step outline and voice sheets,
  then update the ledgers (new facts, plants, who now knows what), then the checks below for that act, then the
  stop. The next act starts from the updated ledgers, not from memory of the previous pages.
- A change of plan in act two that touches act one: change the step outline first, list the act-one scenes it
  touches, and change them as tracked edits before going on.

## Checks per act and at the end

Silent; the stop shows only what they found.
1. **Brief:** everything under must-change is done, everything under must-not-change is intact (compare the beats).
2. **Outline:** a reverse outline of the new pages against the step outline: missing, added or moved scenes.
3. **Continuity:** names, ages, dates, objects, who knows what, story days, against the ledgers.
4. **Voice:** each character against their voice sheet; a scene where two people sound alike is a finding.
5. **Lens:** run `scripts/measure_script.py` on the export (it counts any cue extension, narration before the
   first heading and colon lead-ins; habits it does not count, such as pause lines, are counted by hand on a sample) (Scriptnux query `export`; without a shell, count a
   sample by hand) and set the numbers beside the lens's `Measured parameters`. A value far outside the range is a
   question for the writer, not a quota: the lens's own house rules and the writer's choices win.
6. **Clean room, at the end only:** now open the old script once and compare (`scripts/overlap_check.py <old> <new>
   --ignore <names>`): no run of six words or more carried over, unless it is on the keep list. A generic run ("he
   sits down in front of the") is not a finding; a run that is a line or an image of the old script is.
7. **Cold read:** write a logline and a five-line synopsis of the new draft without looking at the Treatment; if it
   does not match the intended story, name the gap.

## The stop, per act

1. The act, in its tab, and its page count against the target.
2. What the lens changed in this act, in three lines; the measure numbers against the lens's ranges.
3. The checks' findings, the biggest first.
4. The choices: go on, adjust the voice, go back to the step outline.

The last stop adds the cold read and the clean-room result, and offers the script to `studio:director`
(`handoff.md`).
