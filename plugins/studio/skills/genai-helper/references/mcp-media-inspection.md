# Inspect reference media through MCP

This adds non-generative inspection workflows. Preserve the original performance/prompt baseline and all existing consent, identity, lighting and audio boundaries. Inspection does not authorize changing references, a composer, project media or the timeline.

## Bind source and runtime first

Discover the actual connected instance, composer API and live schemas. Resolve `@video1` or another mention from that composer's CURRENT reference bindings; tokens are not stable across drafts. For a generated result, prefer its job/submission snapshot and stable result asset identity over a changed composer. Record providerId, assetId, assetRevision, refUid/token when applicable, and source duration/timebase information. Different chats and composers may use the same token for different media.

Studio's updated frontend and the registered MCP binary are both required. A new feature described in source code or this guide is not proof that it is available in the running host. If unavailable, retain the useful work and report only the missing operation. No automatic update, server installation, browser reload, new public endpoint or alternate paid service.

## Metadata, overview, then focused frames

The current new composer queries are `video.metadata` and `video.frames`, called through `query_api` with the explicit composer API. Use actual discovered schemas. Select the video by `refUid`, or providerId plus assetId, and pin assetRevision when supplied.

1. Read metadata: dimensions, duration, nominal/measured FPS and audio presence. Audio presence is not proof of audible speech, dialogue accuracy or sync.
2. Start with roughly 12–16 overview frames unless a known tiny interval already answers the question. `video.frames` supports an overview `count`, explicit `timestamps`, or `everyNthFrame`, and optional `startSeconds`/`endSeconds`. Use the sampling mode appropriate to the question rather than mixing modes speculatively.
3. Follow the returned pagination. The current schema supports `count`/timestamps up to 256, page `offset` and `limit` up to 32, and image bounds up to 4096 per edge; current output limits also bound total pixels/bytes. Prefer small readable pages over one giant grid. Derive the next offset from the response; do not confuse a page offset with a source frame number.
4. Inspect the returned native image content. Keep its machine-readable zero-based `frameIndex`, actual presentation timestamp, asset revision and sampling/range details. For variable framerate, actual presentation timestamps are authoritative; do not fabricate frame positions using seconds multiplied by nominal FPS. Source intervals are half-open in the current implementation. Requested timestamps and returned actual decoded-frame timestamps may differ.
5. For a pan, gesture, lip movement or touchdown, request a narrower interval with denser sampling or explicit times. Example intent: overview first, then 0.8–1.5 seconds every second SOURCE frame. For a face/text/detail question, request a readable single frame (`count: 1` or one explicit timestamp as supported) and use existing supported detail/crop tools if available. Do not invent crop parameters for this API.
6. A set of frames establishes sampled states only. Distinguish observed positions/actions from unverified smoothness, flicker, continuous timing and lip-sync. Never report 'watched the full clip' merely because every grid page or the metadata was inspected.

For 50 frames, use several pages with labels and adequate per-frame size; do not promise that squeezing 50 frames into one resized image retains facial detail. Local extraction/decoding is separate from model input: only forward images/audio needed for the decision, not binary payloads or repeated huge manifests. Do not claim fixed Codex-token, credit or quota savings from a particular frame count.

## Download original media locally

Use the discovered `download_original_media` tool when source bytes are needed for authorized local inspection. The tool copies the ORIGINAL bytes without transcoding, and can handle video, audio and image assets. Pass the correct instance, explicit composer `api`, source identity and a stable `requestId`; use an authorized explicit outputDirectory when needed. A download does not automatically attach the file to a provider or change the composer.

Retain the returned `downloadId`. Continue with `get_media_download_status` on that same operation after pending progress or interruption. Do not start a second download or new request ID merely to poll. A completed receipt provides the local path, byte count and SHA-256; a file/hash alone is not perceptual review. Honor changed-source, unavailable-source, lock-busy and changed-file errors; the host prevents competing processes overwriting one request's bytes. Do not bypass locks, overwrite paths, manually splice partial files or conceal a hash mismatch. Request IDs must represent the same source and options on resume.

Use the host's high-level download tools rather than printing `media.open/read/close` binary chunks. Never put base64, signed URLs, credentials or temporary capability handles in ordinary chat/log output. Do not upload source media to another service as an implicit part of inspection. A local path is on the MCP computer; report that host/path honestly and display supported returned media when useful.

## Source audio fragments

Use the discovered `extract_audio_fragment` tool with an explicit source identity/API, stable requestId and a bounded positive start/end interval. Current limit is 120 seconds per fragment. This is SOURCE audio, not an editorial timeline mix. Do not confuse source channels with timeline tracks or reconstruct a timeline mix from one reference.

- Default is WAV at 48 kHz. MP3 is also supported. Request 16 kHz mono explicitly only when preparing for a separately chosen speech-processing workflow; sampleRate/channelCount are format controls, not a transcript.
- The tool may clamp the requested end to the actual decoded source duration. Retain and report the returned actual interval, especially where container audio/video tails differ slightly. Do not claim the full requested interval was produced if the receipt says otherwise, and do not pad, stretch or fabricate missing audio.
- Small completed fragments can return native audio content (`includeAudio`); current host implementation limits native inclusion to 8 MiB. Larger/pending fragments remain local. Use `get_media_download_status` with the SAME downloadId and `includeAudio` when appropriate; do not re-extract to retrieve completion. Preserve actual returned MIME type and local path.
- Render/forward native audio content when present and supported. A waveform, file path or audio stream flag is not listening. State whether audio was actually available to hear, and distinguish listening coverage from frame coverage.
- AUTOMATIC TRANSCRIPTION IS NOT INCLUDED. Extraction/resampling does not produce recognized words. Do not invent a transcript or silently call a paid transcription/voice-generation provider. Any additional speech workflow needs its own actual capability and authorization.

## Report review coverage and keep boundaries

Report source identity and checked revision, metadata, sampled time coverage, actual audio range/listening coverage, and unresolved questions in proportion to the task. Original download, frame grids and source-audio extraction do not generate footage or insert/change timeline media. Do not rewrite an existing draft, replace takes, retime a clip or submit generation merely to complete an audit.

Small checks: a VFR sequence keeps actual presentation times; 50-frame inspection paginates without duplicating sources; interrupted download resumes the same downloadId; an audio tail clamp is reported; a silent video remains explicitly without source audio; no transcript or motion-fidelity claim is inferred from a grid.
