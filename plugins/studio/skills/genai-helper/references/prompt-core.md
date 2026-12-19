# Prompt construction

Preserve creative intent, character count, event order, spatial relationships, exact requested words and ending. Improve clarity rather than adding plot, camera flourishes or spectacle. Do not turn Shot 45 into a 45-degree camera instruction. Names on a grid are not executable token bindings.

## Compile, do not decorate

A user's successful prompt is the baseline for the behavior they demonstrated; read [proven-prompts.md](proven-prompts.md). For a requested local edit, make a local edit. Do not shorten, reorganize, "clean up" or recompile unrelated working sections. A long working prompt is not defective because it is long, and length alone does not establish a failed run's cause.


For a new shot, establish subject/action, relevant surroundings, movement or stages, framing when useful, visual treatment and intended ending. Omit irrelevant fields. Give actions enough time to read, but do not impose a universal number of beats per duration. Existing footage need not be rewritten as a newly timed screenplay. Use numeric ranges when the user supplies or requests them, keep them continuous, and treat them as pacing guidance, not frame-exact events. A requested duration informs density; the actual duration/ratio/resolution belong to settings, not a parameter dump in the prompt.

For a complex task, useful sections are Goal; Reference roles; Change scope or event sequence; Continuity. These are optional task content, not mandatory wrappers. Finish on the requested state without an invented hold, fade, cut or logo.

When the input provides shot-scoped casting, retain explicit export-relative time blocks and the source-subject-to-character assignment inside each block; see [shot-casting.md](shot-casting.md). Do not merge blocks solely because they share a character or actor. Translate raw `target at` coordinates into natural screen-position/subject language grounded in the relevant frame. Keep percentages in the evidence ledger, not the production prompt, and do not turn an identification point into a request to move the performer.

## Reference authority

Preserve the exact token syntax supplied by the user or host: @image1, @Image 1, @video2, @audio1 and named tokens are not interchangeable strings. Existing tokens may be retained without accessible media. Do not add a new token unless it is in the authoritative inventory. If live bindings contradict a pasted token, resolve the mapping before panel submission; never silently renumber the prompt. Host canonical rebinding is different from arbitrarily editing token numbers.

For each used asset specify semantic owner and adopted attributes. Distinguish identity, wardrobe, product, environment, style, action, camera, dialogue, timbre and true endpoint. Say what NOT to inherit when there is a concrete cross-contamination risk (a sheet's white backdrop, motion video's actor identity, annotations). Several views of one character describe one entity, not a crowd. Preserve explicit group counts and prop ownership through handoffs and occlusion. Describe positions relative to stable objects, not just screen-left/right across camera reversals.

Unassigned collected evidence is not automatically generation input. In a fresh composer, attach only needed assets. If an existing composer contains unused attachments, preserve unrelated work; explain which are inactive and, when helpful, explicitly exclude their actual tokens from this prompt. Do not invent an unused-assets list or silently detach them.

## Filmable direction

When inventing a requested performance, connect emotion to a visible cause/reaction and a few readable cues. Do not add every microexpression. For source-performance preservation, inherit it instead of inventing a new emotion arc. Common camera language is sufficient; clarify niche terms with the visible effect. Preserve the requested camera rather than always adding movement. Natural light is a visual decision, not a synonym for glossy studio illumination.

Use positive direction first. Add concise relevant constraints, not a universal negative-prompt wall. No-subtitle/no-music instructions may help but are not guarantees. Do not ban branding, speech or visible text that the user specifically needs. Exact typography can require prepared graphics or post-production.

Treat lighting as a scene-level choice, not an automatic cinematic embellishment. If it has not been discussed, use [lighting.md](lighting.md) to ask a concise question before finalizing; reuse a clear existing choice across matching shots. Name only supported or explicitly proposed motivated sources. Do not automatically paste an ARRI/look paragraph, overhead light pools or an environment heading into every prompt.

## Final check

- Task and scope match the requested workflow, with one identified master for an edit.
- Reference roles, subject counts, clothing choices and speaker ownership do not conflict.
- No source actions or dialogue were fabricated from sparse/unavailable evidence.
- Requested changes are exceptions to preservation, not contradictions.
- Actual first/last-frame roles are distinguished from semantic keyframe suggestions.
- Audio settings and visual speaking behavior agree; silent output does not imply closed mouths.
- No guarantee of perfect identity, acting, exact lip-sync, timing or pixel equality is made.
- Prompt contains no credentials, signed URLs, diagnostics, fake tokens or unfilled templates.

When a missing fact blocks execution but not text rewriting, provide the useful rewrite and identify the narrow setup issue separately when appropriate. Do not label an unverified setup validated.

