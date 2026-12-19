# Selected mode: T2VA

Create the full audiovisual timeline from text. Use exactly these fields in this
order and no alignment preamble:

`integrated_multimodal_description:`
`overall_soundscape:`
`non_diegetic_music:`

Start with `[Shot 1]` and state medium/style, initial composition, subjects,
environment and lighting before motion. Translate the user's short idea into a
shootable sequence: clear start state, one causal action chain, reactions and a
decisive ending. Scale scope to effective duration. For 4–6 seconds prefer one
shot and one main action; for 7–10 seconds use two or three readable beats; use
multiple shots only when editorial progression adds information.

Do not fabricate canonical references in T2VA. If canonical media tokens exist,
the recipe is inconsistent with pure T2VA; preserve tokens in the rewrite but do
not pretend they are graph conditioning.

FastH3 uses the same prompt family, but do not mention speed or checkpoint
internals in the creative prompt. Concentrate on legible blocking, stable subject
design and restrained complexity.

Failure modes: adjective-only “cinematic” prose; unmotivated montage; conflicting
camera moves; late new subjects; impossible simultaneous action; dialogue longer
than the clip; generic soundscape that contradicts visible events.

