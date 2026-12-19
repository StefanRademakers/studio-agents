# Shot prompt format (storyboard keyframes)

## Anatomy, in this order

1. **Shot spec**: size, lens mm, camera height/angle, `locked` or the one move. For an OTS: whose
   shoulder, which lower corner, soft.
2. **Staging with tokens**: each token with screen position (frame-left/centre/right, thirds),
   body orientation, gaze direction including height (`looking slightly up and off-screen right`),
   and the action frozen at the moment this frame shows. Bound assets get token + short anchor
   (see token-and-asset-rules.md); never a fresh description.
3. **Location and props in frame**: the location token plus the two or three elements that must
   be visible; props with their current state from the ledger.
4. **Shot-specific light note**: only what this frame adds (which side of the face is lit from the
   window, hallway spill). The world direction comes from the LIGHT block.
5. **Blocks**: STYLE, LIGHT, CAMERA verbatim.
6. **Avoid clause**: only this shot's real risks, as named instances (`no knocking, hand does not
   touch the door`), never a generic blacklist.

Behaviour, not emotion: write what the body does (`short laugh through the nose, eyes
glistening`), never `she is moved`.

## Example

```text
Reverse over-the-shoulder medium close-up, 50mm, eye level, locked, same distance as shot 05.
@vader's navy shoulder soft in the lower-right foreground. @dochter (identity and cardigan from
her reference; small mole above the left corner of the mouth) frame-left, three-quarter to camera,
looking slightly up and off-screen right at him, small expectant nod. @kamer: bright window
behind her left shoulder, white wall. Window light rims her left cheek; her right side in soft
shadow. [STYLE] [LIGHT] [CAMERA]. Avoid: her looking at camera, a second person in frame.
```

## Model adaptation

Studio's GenAI has prompt skills per model (`AINux/packages/provider-host/data/prompt-skills/`;
source of truth on the StoryBuilderOnline server; the same files travel with the studio:genai-helper
skill under `models/`). Write the prompt in the anatomy above; the
composer's Improve Prompt can then apply the model's skill. Shape notes:

| Model family | Shape |
|---|---|
| GPT Image (openai-imagegen) | Natural language, labelled lines for complex frames; state what each reference contributes; photoreal realism without automatic film grain unless STYLE asks for it |
| Nano Banana Pro | Relational reference language (`Use @image1 for identity…` once tokens are bound); describe physical contact explicitly (hands, objects); no quality tags |
| Seedream | Concise, subject-first; keep token relations explicit |
| Local ComfyUI (Flux / Qwen class) | No reference binding unless the workflow has it: paste full identity strings; keep under ~120 words; one subject per sentence |

When the target model is unknown, write for GPT Image / Nano Banana style (they share the
reference-relation approach) and keep tokens named.

## Video note (when the frame will be animated)

One line per shot: the single primary action with its end state, the camera behaviour, the
duration, and the risk (`production-workflow.md` rubric). Hands
passing objects, doors and walking are the usual Reds: plan first+last frames or split the shot.
Seedance prompts themselves come from the studio:genai-helper skill (`models/seedance-2-5/runtime.md`).
