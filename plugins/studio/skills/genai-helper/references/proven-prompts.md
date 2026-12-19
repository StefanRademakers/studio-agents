# Proven prompts and bounded revisions

Use this workflow when the user provides a prompt that worked, asks for a narrow change to an existing prompt, or compares a failed render with prior successful work. It is not a mandatory template for fresh, simple prompting.

## Start with evidence and the requested scope

1. Read the actual supplied file/text and identify the behavior the user says worked: casting, environment, audio, or another specific dimension. Accept that report as the working baseline without extending it to unreported dimensions.
2. Compare the actual texts before proposing explanations. If the supplied prompt is identical to the failed run, say so; do not invent differences. A wrong paste is possible, but ask narrowly only after checking.
3. Mark the requested edit and the protected material. For "remove dialogue but keep events/casting", protect all shot boundaries, source-subject assignments, target identities and reference roles. For "use these environment refs", protect casting and performance language; modify the environment bindings/descriptions.
4. Apply the smallest change that fulfils the request. Do not replace the proven structure with a generic template. Do not weaken "fully replace the source face and clothing" to "change the cast" or collapse specific target appearance into names/tokens alone.
5. If a successful baseline's tokens differ from the active composer, map each semantic character/asset to the actual live binding. Do not reuse a token number by position or find-and-replace without verifying the corresponding asset. If identity cannot be resolved, retain the text as a draft and identify the binding uncertainty.
6. Compare baseline and candidate directly. Check protected blocks, every shot/subject occurrence, boundaries, reference identity and the requested change. Report any necessary out-of-scope alteration rather than hiding it. Never regenerate a baseline from memory to compare against.
7. For requested composer setup, read back the exact saved prompt, effective controls and bindings, then use only non-paid preparation. If the user made concurrent changes, reconcile against the fresh revision rather than overwrite them.

## Official grounding and limits

The official BytePlus prompt guide documents replacement using image references and edits at selected times. Its official sd25-pe skill prioritizes authored mappings, concrete observed target features, an explicit source/target edit scope and inheritance of the replaced subject's movement slot. Those principles support combining source performance with a replacement cast; they do not prove this helper's generated result.

Keep live host contracts separate: Higgsfield's video-edit endpoint takes a source video and optional image/audio/video references. Direct BytePlus controls must not be inserted into that adapter by analogy. A documented preference for shorter edits or fewer refs is a stability recommendation, not a ban or a causal explanation for a particular failed run. Read [sources.md](sources.md) for the verified source version and intentional differences.

## Keep replacement and preservation distinct

For full character replacement, the target references define complete identity/appearance and the requested wardrobe. The source defines performance and cinematography. Source faces and garments are identification evidence, not invariant appearance. Explicitly preserve the user's successful statement that replacements begin at each cut and include profile, rear, occluded and cropped counterparts.

Use shot-local subject mappings even when a global character inventory exists. A general reminder about reused actors can reinforce those mappings; it does not replace them. If the current prompt already contains them, do not diagnose their absence. Do not turn different roles across cuts into an identity morph within a shot.

## Example: remove a competing dialogue script

Baseline fragment:
> Shot B: Replace the source woman approaching the camera with the assigned reference character. Preserve the approach and delivery of a quoted line.

Requested revision:
> Shot B: Replace the source woman approaching the camera with the same assigned reference character. Preserve the approach and existing speaking performance, mouth movements, gestures and pauses. Retain this interval's original dialogue audio unchanged.

In a real revision keep the baseline's actual subject description, character token and time boundaries verbatim; the labels here illustrate scope, not a production template. Retain listening behavior and off-screen speech across cuts. Remove obsolete statements referring to quoted lines when the lines are removed.

## Failure comparison

Keep these evidence layers separate:
- User-reported successful behavior and its actual baseline prompt.
- Captured author prompt, token-to-asset inventory and source master of each run.
- Archived submitted workflow, adapter-transformed prompt, ordered reference inputs and effective parameters.
- What was observed in the result: sampled frames, continuous motion, audio or source/result comparison.

Make one comparison table of measured differences, with "unavailable" where evidence is missing. A reference order change with correctly rebound tokens is not automatically an error. Rewriting tokens in an adapter is not automatically a defect. A saved source snapshot does not establish the exact provider request unless the submitted snapshot is available.

Tie any hypothesis to a concrete output mismatch and name the evidence that would distinguish it from alternatives. Do not assert a causal explanation from one failed run, unsupported stereotypes about model complexity, or prompt length alone. Do not propose splitting, reducing or changing the workflow as a necessity when the user has successful evidence of the intended combined task. A small diagnostic render is an optional experiment requiring separate generation authorization, not a substitute for reading existing evidence.

## Report actual status

Use precise claims such as:
- "Casting assignments and timing match the captured metadata."
- "The saved draft and seven bound references were read back; Sound and No Music are on."
- "The provider submission snapshot contains six image inputs; their actual visual influence is not established."
- "The sampled result keeps the source garment where the target sheet specifies a different one."
- "This is a hypothesis; the cause is not established."

Do not say "works", "validated", "ready to render correctly" or equivalent merely because preparation or explicit-field checks passed. Do not bury an unresolved casting ambiguity beneath a successful technical setup message. A known-good prompt is useful evidence, not a guarantee of another render.

For maintenance, exercise the scoped cases in [prompt-regressions.md](prompt-regressions.md); keep static packaging checks separate from model-behavior evaluations and actual rendered-output tests.

