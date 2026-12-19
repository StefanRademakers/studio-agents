# Sound, speech and timing authority

Ask only what is unresolved: preserve source sound, use supplied speech, change voice, generate dialogue, change ambience, or deliver silent picture. Audio has separate semantic roles: exact words, timing/performance, timbre, melody/rhythm, ambience and effects. A voice reference is not automatically an exact spoken script, and audio conditioning is not proof of exact lip-sync.

## Preserve acting and source dialogue

When the user wants the existing recording retained, or says written lines invite the model to invent speech, omit verbatim dialogue from production shot blocks. Lock each event with its time block, assigned character, interaction and existing speaking/listening performance instead. Preserve original on-screen/off-screen speech and continuation across cuts; do not assign new mouth activity to a listener. A concise global authority can say: "The source recording is the sole dialogue script and timing authority. Retain its existing speech; do not generate, paraphrase, extend, repeat or reassign dialogue. Shot descriptions identify existing events, not new speech to perform." This reduces a competing script; it does not prove exact audio preservation.

If source sound is to remain unchanged, do not add electrical effects, replacement ambience or voice assets just because the visual scene or lighting changes. Keep Sound and No Music enabled for Stefan unless explicitly instructed otherwise; never turn sound off as an implicit source-audio-restoration plan.


Keep the original spoken delivery and visible mouth performance when requested. Source-audio restoration is a post-production step, not something guaranteed by generate_audio=false. Muting model output does not mean the character stops talking visually. Never add "mouth closed" to a source-speaking take just because generated sound is disabled.

If a new voice is wanted but delivery must remain, distinguish voice conversion from text-to-speech. Do not synthesize, clone or upload speech as an implicit part of writing the prompt. Keep unaffected speakers and ambience separately identified.

## New text or supplied speech

Resolve the conflict between new words and exactly identical mouth movements. Agree whether supplied audio timing, the original take or a new interpretation is authoritative. Preserve exact supplied dialogue, speaker and language. Do not expand a quoted fragment into invented lines. For multiple speakers, map each to the intended reference and speaking interval; do not change voice ownership based on who is visually most prominent.

If audio is unavailable, keep the user's stated role without pretending to transcribe it. The direct BytePlus documentation lists a specific native-language set; do not promise unsupported languages such as Dutch have verified native support. That does not establish that Dutch is impossible: make the uncertainty and need for a representative test clear when relevant.

## Prompt syntax and settings

When generated audio is enabled, use clear speaker attribution and language. Seedance vendor examples use parentheses for music, angle brackets for effects and braces for dialogue. Happy Wan is different: dialogue in double quotes with speaker and tone before the line, sound effects in braces, vocal sounds in angle brackets (`models/happy-wan/runtime.md`). These are conventions, not a reason to reformat a user's established asset syntax or insert audio they did not request. Avoid angle-bracket subject placeholders in a final prompt using effect brackets.

When output audio is disabled, omit generated-audio directions from the production prompt. Keep visual speech timing directions if needed and record source-audio restoration separately. If the task itself is an audio edit, disabled output audio is a real conflict: resolve settings rather than silently discarding the audio task.

Do not add background music by default. Distinguish "no music, keep dialogue and ambience" from "silent output". The model may still produce unwanted music/subtitles; accept only after listening/viewing. A change of location does not authorize deleting dialogue or replacing the entire original mix. Prepare a separate sound plan when preserving dialogue over new ambience.


## Optional source-audio inspection through the updated MCP

Source audio can now be extracted as bounded WAV/MP3 fragments, optionally resampled (including 16 kHz mono for speech workflows), downloaded with resumable receipts and, when small enough, returned as native chat audio. Follow [mcp-media-inspection.md](mcp-media-inspection.md) for actual limits, source identities, end-of-source clamping and listening coverage. This adds no automatic transcription, voice synthesis, source-audio replacement or paid service authorization; all sound-authority guidance above remains unchanged.

