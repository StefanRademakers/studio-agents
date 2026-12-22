# story.json (schema `mediavibe.story` v0, draft)

One file per production unit (scene, commercial or episode). Markdown is for reading; this is
what tools read. v0 is a draft: no Studio code consumes it yet. Keep field names stable.

```json
{
  "schema": "mediavibe.story",
  "version": 0,
  "project": { "title": "De sleutel", "format": "drama scene", "durationSec": 45,
               "aspect": "16:9", "chatLanguage": "nl", "promptLanguage": "en" },
  "blocks": { "style": "…", "light": "…", "camera": "…" },
  "assets": [
    { "token": "@dochter", "role": "character", "name": "Lotte",
      "identity": "A 19-year-old Dutch woman …", "anchor": "small mole above the left corner of the mouth; moss-green cardigan",
      "sheet": { "type": "character-sheet", "prompt": "…", "status": "todo", "file": null, "mediaAssetId": null } }
  ],
  "bible": "bible/series-bible.json",
  "locations": [
    { "token": "@kamer", "viewpoint": "standing in the doorway, looking in",
      "walls": { "left": "…", "back": "…", "right": "…", "front": "…" }, "layoutImage": null,
      "plates": [ { "id": "plate-a", "from": "near the door", "facing": "left wall", "file": null } ] }
  ],
  "stateLedger": [
    { "token": "@sleutel", "states": [ { "shots": "sc01_sh01-sc01_sh08", "state": "in @vader's inside jacket pocket" } ] }
  ],
  "scenes": [
    { "id": "sc01", "title": "De sleutel", "location": "@kamer", "timeOfDay": "late afternoon",
      "durationSec": 45, "visualThesis": "…",
      "axis": "@dochter screen-left facing right; @vader screen-right facing left",
      "beats": [
        { "id": "B1", "function": "…", "stateIn": "…", "delta": 1, "agent": "…", "action": "…",
          "stateOut": "…", "family": "establishing", "sec": 5 }
      ],
      "shots": [
        { "id": "sc01_sh01", "beat": "B1", "startSec": 0, "durationSec": 5,
          "size": "WS", "lens": 32, "angle": "eye level", "move": "locked",
          "frame": "…", "blocking": "start → move → end", "endState": "…", "eyeline": "…",
          "tokens": ["@vader", "@dochter", "@kamer", "@kamerobjecten"],
          "prompt": "…", "videoNote": "…", "risk": "Green",
          "route": "V", "clip": "sc01_c01", "frameFile": null }
      ],
      "clips": [
        { "id": "sc01_c01", "shots": ["sc01_sh01", "sc01_sh04"], "durationSec": 13,
          "model": "seedance-2.5", "prompt": "… scene paragraph + time blocks …", "videoFile": null }
      ] }
  ]
}
```

Sheet `status`: `todo | generated | approved | supplied`. Locations follow `production-inputs.md` §3; a shot may add `"plate": "plate-b"`.

Rules: shot ids are stable (`sc01_sh04a` for a split, never renumber). `tokens` lists every
registry token the prompt names. `route` is `S` (stills) or `V` (timeline clip); route V shots carry their `clip` id and `prompt` holds the shot's own line, while `clips[].prompt` holds the assembled multishot text. `blocks` are referenced, not copied, per shot; tools append them.

## Mapping to Studio (Framenux timeline, existing concepts only)

| story.json | Framenux | MCP command (`api: framenux`) |
|---|---|---|
| shot boundaries (`startSec`, `durationSec`) | markers | `timeline.marker.create` |
| `shots[].prompt` | prompt block spanning the shot (`metadataBlock.kind: 'prompt'`) | `blocks.create`, `kind: "prompt"` |
| shot `tokens` + asset roles | assets in two or more shots of a run, and the whole cast in the room: references on the run's direction block; an asset of one shot only: on that shot's prompt block (`timeline-prompt-format.md`, "Where references go") | `references` on that block |
| `blocks` + `axis`, scene-wide references | direction block spanning the scene (`metadataBlock.kind: 'direction'`) | `blocks.create`, `kind: "direction"` |
| character assets that exist in CharacterNux | character callouts (sheets travel as cast references) | by hand in the app |
| `frameFile` | image clip on the top video track (animatic) | `import_media`, then `timeline.clip.insert` |
| `clips[]` (route V) | In/Out over the clip's first to last shot, "Send In/Out to GenAI"; `videoFile` lands as a clip on the video track | `timeline.export-point.set`, `prompt.send` |

All of it in one call: `studio-scripting.md`. A scene that came from Scriptnux keeps its id and
number in an extra `source` field on the scene (`scriptnux.md`).
