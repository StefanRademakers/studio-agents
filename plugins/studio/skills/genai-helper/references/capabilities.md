# Provider-aware capability checks

Snapshot reviewed 2026-10-25. Live provider schemas and account eligibility govern actual preparation. These notes describe direct BytePlus unless stated otherwise; do not copy them blindly into Higgsfield, Scenario, Runway or another adapter.

## Workflow semantics

Editing, extension and true first/last-frame roles constrain settings. For the direct BytePlus edit route, the tutorial documents a reference video, edit intent, duration=-1 and ratio=adaptive. Where exposed, omni_reference_task_type=edit moves some validation earlier; prompt intent still has to match. Reference conditioning alone does not mean editing. Extension locks ratio to source but allows a new-segment duration. True endpoints use first_frame/last_frame content roles; semantic image references do not lock the same properties.

Use explicit host workflows/roles when available, not guessed raw fields. A different target ratio or duration can require cropping/conforming outside the model or new reference generation. Explain the trade-off; do not silently abandon acting preservation. Parameters are separate from prompt prose.

## Hard limits versus guidance

The reviewed direct API describes generation of 4-30 seconds and up to 30 images, 10 videos and 10 audio clips (50 assets total); the combined reference-video and combined reference-audio durations are each limited to 30 seconds. Editing input requires 4-30 seconds; non-edit reference clips can start at 2 seconds. These must be checked against the active provider, which may expose less.

The prompt guide recommends shorter edits and few relevant reference images for stability. Exceeding a recommendation is a risk/warning, not an unsupported-action error. Reference-image guidance mentions 4K while the API describes separate dimension/pixel constraints: do not conflate a best-practice size with a universally enforced maximum. Avoid upscaling/transcoding originals as a default.

## Duration, encoding and retention

The prompt guide describes about 0.3-second edit shortening; the current tutorial says up to 0.4 seconds. Neither is an exact frame-alignment promise. The guide's 8n+1 input-frame workaround is a vendor recipe requiring tests for our chosen FPS/adapter, not permission to alter timeline timing. Preserve requested In/Out and record any derivative transform.

BytePlus recommends MOV for editing/extension color and audiovisual continuity. Its professional outputs may not play in every browser. Keep the original generation master and use a playback derivative only if needed and authorized. MP4 remains useful for compatible previews. Inspect actual codec metadata; do not infer bit depth from a filename.

BytePlus documents 480p drafts and separately billed finalization to 1080p with a seven-day draft-task lifetime. Do not confuse draft finalization with upscaling, or a 480p ordinary job with a reusable draft. Query current support before recommending. This helper does not submit either step.

Returned remote URLs are not durable asset IDs. Save authorized receipts and import through the existing host asset system. Never expose signed URLs or keys as portable cross-chat references, and do not promise indefinite retention.

## Faces, access and failure

The direct ModelArk route has special rules for real-face assets and trusted/authorized portrait workflows. Check actual provider requirements and user rights; never reword around a moderation rejection or use another account to bypass it. Do not turn a provider restriction into a universal statement about every Seedance host.

Native language support, draft availability, roles, limits and prices differ by provider and change over time. If no live schema exists, continue prompt drafting with clearly unverified execution settings. Do not invent cost quotes or fake validation. A dry-run is safe only when the actual tool contract establishes it is non-billed/non-mutating. Ambiguous generation outcomes must not trigger new submissions.
