# Creative routes and useful questions

From the former `framenux-genai-guide` skill. Where a route mentions "the old preset", "legacy Python scripts" or "PASS thresholds", it means the separate scenario-alter skill, which was only a design reference: do not invoke it, run its scripts or inherit its limits. It does not mean this package's own `scripts/`.

Use only the relevant route. These are prompt-design patterns, not provider capability specifications. The available workflow and actual assets decide what can execute.

## Preserve performance / replace a character

Establish which source subject becomes which authored character. Keep movement, timing, camera, clothing, environment and source sound only as requested; character identity is the deliberate exception to preservation. Ask whether source clothing or reference clothing should win when they differ. A character sheet supports identity; a target frame can show how the replacement belongs in this shot. Do not demand a paid target-frame generation before writing a useful draft.

If supplied speech changes the timing, explain that identical mouth movement and new dialogue may conflict. Choose the timing authority with the user. Never promise perfect lips or frame-exact motion from prompt wording alone.

## Product / prop / wardrobe / hair

Ask what changes into what and where it appears. For an object, preserve contact, grip, scale, occlusion, material behavior and interaction as appropriate. For wardrobe, preserve body performance while allowing fabric geometry to change. Describe the subject without making the old garment part of the identity to preserve.

A product sheet defines design; a target frame demonstrates placement and integration. Offer either using supplied references or preparing a separate target-frame brief. Do not silently generate it. Preserve requested branding/text; do not inherit the old preset's blanket ban on logos and letters. Acknowledge that exact typography may need compositing.

## Environment / weather / time

Choose which elements move to the new setting and which remain. Keep performer position, scale, ground contact and camera path when preserving the take. Adapt naturally motivated light and shadows to the new setting without adding fill lights. Ask about source ambience only if sound matters; do not discard dialogue when changing ambience. A source environment is enough when no change is requested.

## Whole-shot restyle

Describe both subjects and background in the chosen medium. Preserve choreography and composition, not every photographic surface. Avoid contradictory "nothing changes" instructions. A restyled target-look frame can help, but is optional and is not a guaranteed endpoint. Photoreal/noir requests need not remove all photographic detail. For this user, use natural available light rather than automatically importing studio-noir lighting.

## New shot / image animation / start-end

Determine whether media are identity/style references, an actual starting composition, or two mandatory endpoints. For image animation, preserve relevant source geometry and specify the visible motion. For actual endpoints, describe a plausible continuous transition within the duration. Do not invent cuts, actions, characters or dialogue. A selected timeline gap supplies a desired duration, not automatic permission to insert or ripple anything.

## Speech / lip-sync

Distinguish written dialogue from an actual supplied audio asset. Ask whether the original voice, supplied recording, or a separately produced voice is intended. Check whether the chosen workflow accepts audio and provides the necessary operation; an audio reference alone is not a promise of exact lip-sync. Keep speaker/reference assignments explicit. When source timing wins, avoid introducing a contradictory new spoken performance. Prompting does not authorize voice cloning, speech generation or uploading recordings elsewhere.

## Variants / multiple changes / long clips

For variants, agree on the dimensions to vary and keep the shared brief/references stable. Draft multiple prompts only when requested; this is not permission for batch paid jobs. Independent variants normally derive from the original source. A deliberate chain of edits can accumulate drift; explain that trade-off rather than forcing one change per generation.

For long or multi-shot material, inspect actual model limits. Propose shot-based planning when needed; do not automatically split, transcode, trim, retime or stitch customer footage. Preserve the requested length; trimming drift is an explicit editorial choice, not a hidden cleanup step.

## Reviewing a result later

When asked to assess supplied results, compare the intended change, preserved performance, identity, object contact, motion continuity, beginning/end, audio and changed-region details. Use actual viewable media. Automated similarity scores are clues, not identity verification or proof of success. Do not run the legacy Python scripts by default or inherit their numerical PASS thresholds. If a result fails, explain what was observed and offer a revised prompt; do not regenerate automatically.
