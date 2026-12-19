# Audio, dialogue, lyrics and visible text

In base modes, synchronized dialogue, singing, diegetic music and shot-specific
sounds belong in `integrated_multimodal_description`; in Ref2VA-family modes they
belong in `detailed_description`. `overall_soundscape` is a 1–4 sentence English
paragraph summarizing ambience, physical sounds and non-verbal human sounds. Do
not repeat dialogue there. Use `N/A` only for explicit complete silence.

`non_diegetic_music` describes only score unheard by characters: instrumentation,
tempo, rhythm and dynamic development in 1–3 sentences. Diegetic radio, phone,
instruments or singing stays in the timeline. Use `N/A` for no score. When native
audio generation is disabled, do not request generated audio.

Assign stable `(S1)`, `(S2)` IDs in first-vocal-event order. Identify voice and
delivery outside the dialogue tag; inside put only exact user words:
`(S1) says: <d>[Dutch] Ik kom zo terug.</d>`. Preserve language, wording and
punctuation; never translate or improve dialogue. Group speech may use `(S1,S2)`.
For voiceover use the exact phrase `says in an off-screen voiceover` and state
that the corresponding visible character's lips remain completely closed.

If dialogue crosses a cut, use `<scenetrans>` at connecting points and say audio
continues seamlessly. Use `<cutoff>` only when speech is intentionally truncated
at video end. For unclear referenced speech write `[unclear]`, never guess. When
only voice timbre/rhythm is referenced, do not import the source words.

Visible signs, subtitles, labels and interface wording use English double quotes
with exact original spelling and punctuation. Do not invent unreadable text.

For audio references: `fully_copy` means the entire signal is final audio;
`partially_copy` means selected regions/layers or modified mix; `reference` means
timbre, rhythm, style, content or texture guides new audio; `weak_reference`
means broad category/atmosphere. Audio labels and video labels number independently.

