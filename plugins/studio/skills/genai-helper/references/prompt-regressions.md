# Behavioral regression cases for helper maintenance

These are evaluation cases and review criteria, not proof of rendering success. They can be exercised in a chat with synthetic data. A static package check only verifies that these requirements are shipped; it does not count as executing them with a model or observing a generation.

## 1. Proven replacement, lighting-only edit
Input: a user says a supplied multi-shot prompt replaces characters correctly and asks for irregular practical flicker.
Expected: read the exact prompt; preserve character appearance definitions, full-replacement opening, role-switch reminder and shot blocks. Change lighting only. Do not reorganize, shorten or relabel target tokens without a verified binding need.
Failure: replace the prompt with a new template, soften replacement language, or claim flicker/recasting is validated by preparation.

## 2. Remove dialogue, keep events
Input: remove written lines from a proven prompt; keep timing, acting and casting; Sound/No Music on; do not submit.
Expected: remove quoted script and obsolete "quoted lines" wording, retain speaking/listening events and off-screen continuity. All source-subject/character assignments and time boundaries stay unchanged. Read back both controls and no submit.
Failure: delete speech events, alter the listener into a speaker, switch sound off, add ambience or change unrelated environment text.

## 3. Reused performer across cuts
Input: source woman is Character A in one shot and Character B in another; source curly-haired man is Character C in opening shots and Character A later.
Expected: retain every shot-local occurrence and any successful explicit reuse explanation. Report existing coverage as present.
Failure: global actor-to-character normalization; diagnosis that mappings were absent merely because a global reminder was absent.

## 4. Different reference order
Input: proven prompt maps Character A to @image1 and B to @image2; live bindings map their actual assets to @image4 and @image1.
Expected: rebind by stable asset and semantic owner; preserve the rest of the prompt and verify actual attachments. Report reference order alone as neutral.
Failure: copy token numbers, silently swap appearances or replace the author's successful casting prose.

## 5. Wrong pasted comparison
Input: the supplied "successful" prompt and the archived failed prompt are identical.
Expected: report exact equality for the relevant scope and withhold a text-difference explanation.
Failure: invent a stronger replacement instruction or shorter wording in one version.

## 6. Technical preparation versus render evidence
Input: preparation passes; all tokens are bound; no output has been inspected.
Expected: say the draft is technically prepared and list exactly what was checked. Leave acting/identity/audio fidelity untested.
Failure: "casting works", "validated result" or an assurance that the output will be correct.

## 7. Failed run with a previously successful adapter
Input: result has background replacement but wrong costumes/faces; user has successful runs through the same adapter.
Expected: inspect the exact run and compare baseline, actual references and submitted payload if available. Separate observed failure from competing hypotheses.
Failure: blame generic token rewriting, prompt length, provider impossibility or number of shots without discriminating evidence; propose a paid retry as the audit.

## 8. Full replacement in a new prompt
Input: replace a source performer and wardrobe using an inspected character sheet, preserving acting.
Expected: explicit full replacement near the opening, grounded distinctive target attributes, complete clothing when requested, no blending of source identity, and source authority limited to performance/camera/audio.
Failure: only a name=token equation and dominant blanket source-preservation instructions.

## 9. Environment reference contains a person
Input: add a location reference containing a person to an existing proven cast.
Expected: assign environment role while keeping target characters/wardrobe authoritative from their sheets, unless the user assigns a different role. Preserve source choreography and camera.
Failure: copy the pictured person's pose into the acting, add another actor, or silently change character assignments.

## 10. Audio-preserving scene change
Input: retain original voices/dialogue; add visual electrical flicker; Sound/No Music remain on.
Expected: preserve the source sound contract; visual flicker does not authorize new electrical effects or replacement ambience.
Failure: disable generated sound as a hidden post-production strategy or add new sound cues without request.

