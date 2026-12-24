# Diagnosis, development notes and revision

Used for Diagnose and Coach mode, for the pass checks at each stop, and for revision.

## How to give notes

Write as a good development executive does: a short overall response first (what the story is, what works,
what the main problem is), then the problems in order of size, each as the **symptom** (what a reader feels),
the **likely cause** (why), and **one or two directions** (never the only fix). Notes name the problem; the
writer finds the solution. Praise what is specific. Do not pile notes: five sharp notes beat thirty small ones; the rest go in one line each
under `Smaller notes`. For each note offer the cheapest concrete fix in the writer's own material first. For a
writer who is not a professional: the notes fit one page, and process tables (ledger, `Gives`, timeline) come only
on request. The logic pass runs in Diagnose too (SKILL.md, The stop), on the draft as it stands.

Write notes on the script only on request, as `note.add` on the paragraph concerned; otherwise give them in chat.

A reader's report with a verdict is Coverage (`coverage.md`). Diagnose changes nothing; a rewrite is a switch to
Write mode, said out loud, and when the fix needs a story choice the writer picks the direction first.

## Checklist by level (ask, do not tick mechanically)

Use the short-film list for anything under about 20 minutes; the feature list misfires there.

**Short film**
- Is the situation specific, and does the upset land in the first minute?
- Is there one turn that changes the meaning, and does the final image differ from the first?
- Is the ending earned and fair on second viewing? Does it explain itself?
- Is it complete on its own, or the first act of a feature?
- Is it an overmade short (`short-film.md`), and if so, what is new?
- Cast and places: does each one earn its screen time?

**Feature**

**Premise and structure**
- In a short: map the beats onto the spine (`short-film.md`) by name, and say which one is missing.
- With a named genre: run its playbook's tests (`genres/`), each deadline engaged, each quiet beat asked what it gives.
- Can you say what the story is about in one sentence? Does the ending prove it?
- When does the upset land, and when is the story question clear (`middles-and-endings.md`, Openings)?
- Does the protagonist drive the turning points by choices?
- Is the opponent stronger than the protagonist at the start, and does the pressure rise?
- Does the middle change the goal or raise the stakes (midpoint)? Does the last act escalate?
- Is the genre's promise delivered?

**Character**
- Want, need and misbelief visible? Is the change shown by an action?
- Does every supporting character have a different job? Any two that can merge?

**Scene**
- Does every scene turn a value or give a named thing (landing, company, laugh, rest, knowledge)? Delete test passed?
- Do scenes start late and end early? Any pure exposition?

**Dialogue**
- Names covered: can you tell who speaks? Subtext present? Speeches short? Lines that echo the image?

**World**
- Are rules set up before they matter, with costs and limits? Any rule that rescues the ending?

**Form** (Scriptnux does the counting)
- `format_check` empty; `characters` and `locations` show each person and place once (no near-duplicates);
  `script` page count within about 15 percent of the target runtime.

**Logic pass (from the beats on, at every stop, and before any handoff)**

Four checks; at the stop show only the rows that found something, and name the clean ones in one line without their
working (SKILL.md, The stop). A check counts as clean only after it was really done:

| Check | Finding |
|---|---|
| Plans | the opponent's plan from their side, step by step, makes sense without the protagonist's help; the protagonist's plan, if it succeeds, actually achieves the goal ("does success pay?") |
| Clock and numbers | clock times and dates on every deadline and window, and every deadline set up is engaged by the climax; every number a character says recomputed (distance, speed, money, time) |
| Rules and places | each rule of the world or the threat checked scene by scene, the climax above all; who is where in each scene |
| Why not / the day after | "why doesn't she just..." for the hero and anyone in danger; coincidences that link hero and threat before page one; what is left the day after the ending |

- **Price test:** does the climax cost the protagonist something for good?
- **Agency audit:** who causes each turn? If an outside device (a letter, a dead person's plan, luck) makes most of
  them, the protagonist is a passenger.

**Information**
- Is every payoff planted and every plant paid off or cut (the ledger)? Does any twist cheat?

**Specificity**
- Clichés, generic phrasing, the cliché list of `scenes-and-dialogue.md`; does any scene feel like another film's?

**Producibility** (Studio): `ai-producibility.md`.

**Rhythm, middle and ending** (detail in `rhythm-and-breath.md`, `middles-and-endings.md`)
- Does the story breathe after its big turns? Any flat run of equal intensity? A breath before the climax?
- Does the nature of the obstacle change in the middle? What did each failure teach?
- Is the crisis a real dilemma, and is the climax the protagonist's own act?
- Does the ending cost something, without explaining itself? Does it stop close to the answer?

**Series** (`series-arcs.md`)
- Does each episode work alone, and does the arc move, hold or fall back as its row says? Ledger overdue items? For a
  locked episode, entry equals previous exit?

## Story-level model tells

Model-written stories repeat the same faults above the sentence level. A match means reread, not a verdict:
- The meaning is said out loud, in a line, a speech or a closing voice-over.
- Characters debate the theme in alternating positions.
- Feelings shown as a stock body reaction plus matching weather (a clenched jaw in the rain).
- Conflict softened all the way through: nobody really loses anything.
- An ending that is tidy, explained or softened (the failures in `middles-and-endings.md`, Endings).
- Writing past the brief: extra aftermath, reconciliation, a moral.
- One thread only; no B story or counterpoint over a feature or a season.
- Humourlessness, also from over-correcting into stiff minimalism.
- Everyone equally articulate and emotionally fluent; every character sounds like the writer.
- Default names and trades (Elias, Mara, Elara; the lighthouse keeper, the clockmaker, the librarian) and default
  places (a small coastal town, a rainy city). Use role placeholders (`[the ferryman]`) until a name is chosen for a
  reason.
- House style across projects: leads of the same age and obsession (numbers, counting, routine), a defining object
  on a cord or in a pocket, a catchphrase as the button of every scene, minute-exact invented figures everywhere,
  a spoken count as the climax, every plant paid, the same first names, the same past year, the same reason the
  lead must act (often a partner who can no longer do it). Compare with the writer's earlier projects in this session.
- The first idea for every choice: run the shared-assumption test (`exploration.md`) on the premise and the ending.

## Cut to runtime

When a draft is long for its target (Scriptnux `script` gives the page count; about a page a minute):
1. **Removability pass:** for each scene ask what the audience would miss (`treatment-and-outline.md`, delete test).
   Cut whole scenes before trimming lines; trimming every scene a little keeps all the problems.
2. **Merge** two scenes that do one job, or two characters with one function.
3. **Enter later, leave earlier** in every remaining scene.
4. **Cut the first and last line** of speeches; cut action that describes what the reader already pictures.
5. Keep the breaths that carry feeling (`rhythm-and-breath.md`): runtime pressure is not a reason to cut the landing
   after the main turn.
Separate the cuts that need no story choice from those that do: a cut that depends on an open structural note (one
of a repeated set the note wants changed in kind) waits for the writer's pick. Without pages, use the writer's
estimates or about 200 words per page. Report what was cut and how many pages it saved, as a tracked proposal.

## Blind read

A second, cold reading of the outline or the pages, separate from your own diagnosis. In a fresh context (a
subagent where available, or a clearly separated pass) give only the text, a persona (the intended audience, a
festival reader, a child of eight) and what that reader knows. No intentions, no notes, no outline purposes. Ask for:
where they leaned in, where they drifted, what they inferred, what they wanted to know (curiosity) and what they did
not believe (snags). Then compare with the `Audience question` column of the step outline; for a writer's draft
without one, write the intended questions per scene yourself before the blind read, and compare with those. Run it
in Diagnose of a full outline or draft, and before pages and handoff (SKILL.md). Trust where and what they
felt over their explanations; a snag both you and the reader found is a high-confidence note. When the reader loved a
scene your diagnosis calls a fault, keep what they enjoyed and change the cause (the gag stays, the protagonist now
triggers it); never cut a loved scene on structural grounds before the structural note is decided.

## When stuck

Signals: two takes rejected for the same reason; a fix that only swaps words or props; the blind reader still
misreads a turn that was fixed; excuses piling up for why a scene must stay. Then step up a level instead of
polishing:
- Separate the bedrock (the writer's spark, the feeling they want the audience to have) from the scaffolding that
  was only inherited from the first draft.
- Offer two or three new foundations at the stop: one that simplifies in place, one that changes point of view, start
  or ending, and one that throws away the most and keeps only the spark. For each: what is kept, what is thrown away,
  which problem it solves, what it costs.
- Or redraft the scene cold, from its row in the step outline and the lines worth saving, without the old text.

## Notes from others

When the writer brings notes from a producer, a fund or a reader: sort them into the note behind the note (what the
reader felt), the cause in the script, and the reader's proposed fix, which is often not the best one. Group notes
that share a cause, mark those that conflict, and let the writer choose which to answer. Never apply notes unasked.

## Coach mode

The writer writes; you ask and diagnose. Coaching is not agreeing:
- Ask **open** questions ("What does she want when she walks in?"), not leading ones ("Wouldn't it be stronger if
  she lied?"). When you notice yourself leading, say the observation as a note instead.
- Still name the problem plainly when it is there, including a cliché or an overmade premise: the writer chose to
  write, not to be spared.
- One or two questions per stop, aimed at the biggest weakness. Never your own lines or alternatives, unless the
  writer asks; then say you are leaving Coach mode for that answer.

## Revision

One goal per pass, in this order: structure (act two first), character, scenes, dialogue, format. Make a list of
revision goals from the notes, agree it with the writer, then do one pass at a time: every rewrite tracked, with
a one-line summary of what changed. Symptoms often sit far from causes: a dull scene in act two may be a weak
opponent in act one; dialogue that will not come may be an unclear want.

## When a draft already exists

Fill stages 1 to 5 backwards from the pages: premise, logline, characters, structure and beats as the draft
actually has them (not as it should). The difference between what it has and what it needs is the revision list.
Do not rewrite anything before the writer agreed the list. When the writer wants the story out of the script as a
document of its own, or a new draft from it with the old pages closed, that is Extract (`extraction.md`) and Rewrite
(`rewrite.md`), not this.
