# Range-based context and generation inputs

These are Framenux output contracts, not Seedance prompting requirements. Query the connected app and MCP schemas first; source implementation or this reference does not establish that the user's online build has the feature installed.

## Decide what each output is for

One captured In/Out range can supply multiple artifacts with independent roles:

- Context grid with authored call-outs/labels, for the assistant to understand the scene.
- Clean range video, for the chosen GenAI editing/reference workflow.
- Audio-only filtered mixes, for an explicitly selected speaker/dialogue/music track set.
- Prompt, authored character/location bindings, scene metadata and track/clip inventory.

Do not attach every artifact to the model. An annotated grid normally remains analytic context; a clean movie normally supplies the performance master only in an actual edit workflow. Ask which audio tracks to use when their semantic role cannot be established from authored data/user instructions. A track named A1 is not proof it contains dialogue. Do not infer a speaker's real identity from a face/voice.

For a clear request such as "grid met callouts en cleane video zonder muziek", discover track metadata, resolve only the unidentified music/dialogue tracks, and collect the requested variants. Do not require a full interview or a target look frame. Never temporarily mute tracks in the project as an export workaround.

## Current collection interface (discover before use)

`collect_scene_context` accepts optional `gridOutputFilter`, `movieOutputFilter`, `gridKinds` and up to eight `audioOutputs`. An output filter is:

```json
{
  "visualTrackIds": ["actual-video-track-id"],
  "audioTrackIds": ["actual-dialogue-track-id"],
  "excludeClipIds": ["actual-clip-id"],
  "overlays": "clean",
  "audio": "as-authored"
}
```

The shown IDs are examples, never executable bindings. Every field is optional. Omitted track lists select all; an empty list intentionally selects none. Use actual stable track/clip IDs from queries, not display labels. `audio: "none"` omits audio and must not be combined with `audioTrackIds`. Track selection does not override authored mute/solo. Warn if requested content remains muted/excluded by solo; do not unmute it without a separately requested project edit. These are filtered rendered mixes through existing gain/effects/routing, not guaranteed raw pre-fader stems or original source-channel files.

`overlays: "clean"` excludes Framenux-generated text/call-out assets per clip. It does not delete whole mixed tracks, recognize all possible graphic overlays or remove burned-in source text. Explicit `excludeClipIds` or track selection handles other identified graphics. `overlays: "as-authored"` on grids includes the authored composition rather than the legacy automatic call-out stripping; ordinary grid labels are separately controlled by the actual grid API. If a completely label-free image is needed, check both clip content and grid-label settings.

For the requested combination, choose `gridOutputFilter: {"overlays":"as-authored"}` and `movieOutputFilter: {"overlays":"clean"}`. Add `"audio":"none"` only when the user wants a silent movie. Never assume that disabling sound should remove visible speaking.

An audio output has a unique safe `id`, `format: "wav"` or `"mp3"`, and optional `outputFilter`. For example, after resolving the real dialogue-track ID:

```json
{
  "gridOutputFilter": {"overlays":"as-authored"},
  "movieOutputFilter": {"overlays":"clean", "audio":"none"},
  "audioOutputs": [
    {"id":"dialogue", "format":"wav", "outputFilter":{"audioTrackIds":["actual-dialogue-track-id"]}}
  ]
}
```

`gridKinds` optionally selects shots, character-mapping and/or movie-motion; `[]` requests no grids. Avoid unwanted passes if the user only needs a movie or inventory. `includeMovie: false` explicitly omits the movie. The collector binds output ranges to the captured In/Out. Do not change timeline In/Out merely to retry a partially completed collection.

## Evidence, partial results and reuse

The versioned collection manifest records instance, project, timeline, revision, exact range and each component's status, requested filter, actual output receipt and export job/artifact identity. Inventory includes source clip marks plus a separate intersection with In/Out; those original source marks are not newly conformed trims. Actual exports own retiming/take/effect evaluation.

Verify the receipt matches the requested filter/range before calling an output clean or ready. Selected-track IDs in a receipt do not prove muted/solo-suppressed tracks were audible. Use known duration/format facts; do not claim to have listened to an audio receipt.

`get_scene_collection` polls existing jobs and may start only the pending movie/audio outputs already authorized by this collection request, serially through the existing export owner. A temporarily unavailable exporter returns waiting with useful context; use reasonable backoff or report the waiting state, not a tight polling loop or another collection. Completed outputs are not re-rendered by polling. The editor stays usable; it is not locked while extracting. A changed context prevents later queued outputs from mixing revisions, but a previously frozen running job can still complete with its captured identity. Keep successful components and explain the precise missing/stale component.

An unavailable clean export does not block drafting a prompt or viewing successful context. It does block falsely attaching an annotated/unfiltered movie as the promised clean source. Offer an explicit supported alternative or connection update, not an invented export flag. Likewise, a missing optional grid is not a reason to discard a usable movie.

Reuse a completed collection only when its source scope/revision/range and output purpose/filter fit the current request. The current implementation reuses that collection's receipts/files; it does not promise a global cross-collection render cache, automatic durable storage or cross-chat memory. Content hashes identify encoded bytes, not semantic equality. For another output policy, request a new collection explicitly rather than relabeling an old artifact.

After ambiguous admission/disconnection, do not automatically resubmit. Preserve the saved job/collection evidence. `cancel_scene_collection` cancels pending outputs and requests cancellation of its known running export; keep completed files and report if cancellation was too late. A per-collection poll guard is not a project lock. If a previous process died while holding that guard, read-only evidence remains available: report interrupted ownership instead of deleting locks/restarting jobs automatically.

No automatic GenAI composer edits, model uploads, paid jobs, timeline insertion or source deletion follows extraction. Only requested reference publication to the existing host is part of the collection workflow. Seedance submission requirements are checked separately against the actual provider/workflow.
