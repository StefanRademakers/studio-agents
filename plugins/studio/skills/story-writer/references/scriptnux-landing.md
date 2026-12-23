# Where each stage lands in Scriptnux

Scriptnux is reached through the same MCP as the rest of Studio (`api: "scriptnux"`). Read `query_api scriptnux
guide` once per session; it is the authority, and this file only maps the stages to it. Standalone Scriptnux is
reachable on the desktop; inside Studio (Script workspace) also in the browser.

## The documents

Scriptnux holds several documents, each in a tab. The development record lives in documents of its own, the
way a writer keeps a treatment beside the script:

| Document | Template id | Holds |
|---|---|---|
| Treatment | `treatment` | the template's headings, then Facts and checks, Ledger, Decisions, For the director (order in `decisions.md`) |
| Series Bible | `series-bible` | Logline, World and Tone, Characters, The Pilot, The Season, Episodes, Beyond the First Season; arc parts added as headings (`world-building.md`, The bible) |
| Step Outline | `step-outline` | only when the writer wants the outline apart from the script |
| Text Document | `text` | an AV script for a commercial (video and audio as alternating `VIDEO:` and `AUDIO:` paragraphs, since the template has no table), pitch documents, research notes |
| Vertical Drama | `vertical` | a micro-drama series, episode headings in one script |
| The screenplay | a film or TV template | board (beats), scenes with title and summary, pages |

- `documents` lists the open tabs; `document.activate {document}` brings one to the front; every other command
  goes to the document in front.
- A new document: `document.new`, then `file.new {template: "treatment"}` in that new tab (`templates` lists the
  ids). Never `file.new` over a document with unsaved work.
- Saving and naming a new file is the writer's (Save As opens a window). Say that the document needs saving, and
  under which name ("<Title> - Treatment"). Inside Studio it is saved as a project file.

## Importing a draft from chat

A draft pasted in chat goes into a tab of its own: `document.new`, then `file.new {text, format: "fountain"}` (or
`"fdx"`). Then read it like any script.

## Writing into a text document

Read `paragraphs` to find each heading's id. Write the text into the empty paragraph below a heading with
`paragraph.write {paragraph, text}`; more paragraphs with `paragraph.add {at, element: "general", text}`.
One `batch` per stage; tracking as in Safety below.

## Stage by stage

| Stage | Command |
|---|---|
| Read where the writer is | `documents`, `script`, `board`, `notes`, `scenes`, `characters`, `locations` |
| Premise, logline, characters, world, treatment | Treatment or Series Bible document, as above |
| Structure on the board | `templates` (group Structure), `board.structure {structure}` |
| Beats | `beat.add {beats: [{title, body, color}]}` (the value change in the body, a color per story line), `beat.update`, `beat.delete {beats}`, `outline.set` for lanes over the pages |
| Character sheet facts | first `character.traits {traits: ["Age", "Want", "Need", "Misbelief", "Contradiction"]}`, then `character.trait {name, trait, value}` per value (travels in FDX as Final Draft traits) |
| A character who never speaks | `scene.silent {scene, characters}` |
| Step outline as scenes | `scene.add {heading, text?, after?}`, `scene.title`, `scene.summary` (name the beat there) |
| Reorder, cut, merge scenes | `scene.move {scenes, before?}`, `scene.delete {scenes}` (tracked in a batch), `scene.heading` |
| Pages | `scene.write {scene, text}` with Fountain text; read `writing` first |
| Notes for the writer or the director | `note.add {paragraph, text}` |
| Cast in Studio | `characters.create` (Studio only) |
| Final check | `format_check`, `characters`, `locations`, `script` (page count), `scenes` (length per scene) |

## Safety

- Read before write; pass `expectedRevision` from the last read so nothing the writer typed meanwhile is
  overwritten; `dryRun: true` when unsure.
- Several edits that belong together: one `batch` (`{steps, label, tracked}`), all or nothing, one step in the
  writer's History.
- Always pass `tracked: true`, so the writer accepts or rejects each edit, except for structure the writer asked for
  on an empty script (the first beats, the first scene headings): then pass nothing and say at the stop that it
  follows the writer's Track Changes switch.
- "Write it all": one batch per stage still, so each stage is one step the writer can undo.
- Without Scriptnux: give the same structure in chat, the script as Fountain.

## Form without Scriptnux

`format-norms.md`. Show proposed changes in chat as `[+ added text]` and `[- cut text]`; whole new scenes go as plain Fountain, marked
`new` above the heading.
