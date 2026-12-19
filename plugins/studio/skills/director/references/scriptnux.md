# Scriptnux: the screenplay as source and as destination

Scriptnux is the screenwriting app of the suite (standalone, and the Script workspace in Studio).
When the user's story lives there, read it from the app instead of asking for a paste, and write
back only what they ask for. The craft does not change: this file only says where the text comes
from and where a result can go.

Reached through the same MCP as the rest (`api: "scriptnux"`); in a script `app("scriptnux")`
(`studio-scripting.md`). Read `query_api scriptnux guide` once per session: it is short and it is
the authority.

## Read (never changes anything)

| Need | Query |
|---|---|
| What is open: name, id, revision, pages | `script` |
| Scene list with stable ids and numbers | `scenes` |
| One scene complete, as Fountain and as paragraphs | `scene {number: "12"}` or `{scene: id}` |
| The whole script as Fountain | `text` |
| Cast with the scenes they are in; all lines of one character | `characters`, `speeches {name}` |
| Locations and how many scenes each has | `locations` |
| Beat board and outline | `board` |
| Notes and tags (props, wardrobe...) | `notes`, `tags` |
| What changed since you read it | `changes_since {revision}` |

How it feeds the production run (`storyboard-production.md`):
- **Intake:** `script` + `scenes` replace "paste your story". Ask only what the script does not answer.
- **Scenes and beats:** `scene` per scene; an existing `board` is the writer's own beat sheet, start
  from it rather than inventing a second one.
- **Bible:** `characters` and `locations` are the candidate token registry; `tags` often already
  lists props. A character `id` stays the same when the name changes: keep it beside the `@token`.
- **Ids:** keep the scene id and number in `story.json` (an extra field on the scene,
  `"source": {"app": "scriptnux", "script": id, "scene": id, "number": "12"}`) so a later rewrite can be
  matched with `changes_since` or the scene `fingerprint`, and only the changed scenes are redone.

A long script: read `scenes` first, then only the scenes in scope. Do not pull `text` for a feature
when the ask is one sequence.

## Write (only on request, and say what you will change first)

The script is the writer's. Reading is free; a change needs their ask.

| Ask | Command |
|---|---|
| Rewrite a scene | `scene.write {scene, text}` with Fountain text; only what differs is touched, notes and tags stay |
| Add a scene | `scene.add {heading, text, after?}` |
| Scene title, summary, color | `scene.title`, `scene.summary`, `scene.color` |
| Put the beat sheet on the board | `beat.add {beats: [{title, body?}]}`, `beat.update`, `outline.set` |
| A note for the writer on a paragraph | `note.add {paragraph, text}` |
| Make the cast in Characters (Studio only) | `characters.create` |

- Several edits that belong together: the `batch` command (`{steps: [{command, arguments}], label,
  tracked}`), all or nothing, one step in the writer's history. `tracked: true` lets the writer
  accept or reject each edit; use it for rewrites unless they say otherwise.
- `dryRun: true` first when unsure; `expectedRevision` from your last read, so you never overwrite
  what the writer typed in the meantime.
- Shot lists, camera and prompts do **not** go into the screenplay. They go to the reading document,
  `story.json` and the timeline. The one exception is a note (`note.add`) when the user wants a
  director's remark beside a line.
- Save As, export and printing need the writer.

## Limits

- One script is open at a time. Standalone Scriptnux is reachable on the desktop only; inside Studio
  it is reachable in the browser too and loads on first use.
- Ids of scenes and paragraphs live in `.scriptnux` files. A Fountain or FDX file gets new ids each
  time it is opened, so matching a later rewrite works by number and text there.
- Nothing links a scene to timeline markers automatically yet. The link is what you record in
  `story.json`.
