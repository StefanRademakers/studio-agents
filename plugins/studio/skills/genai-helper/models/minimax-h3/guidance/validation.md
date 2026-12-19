# Silent quality and structure audit

Before output, silently verify:

- exact selected section set/order and required alignment line;
- every draft token remains exact; only authorized inventory tokens were added;
- no provider `<Picture>/<Video>/<Audio>` labels were manually substituted for
  canonical tokens; semantic `<Subject N>` meanings stay stable;
- every used reference has a defined, graph-supported role and appears where it
  takes effect; mask/guide-only inputs are not exposed improperly;
- retention markers match requested preservation/change/transfer;
- first/last/guide/source/control roles use correct times and no hidden role swap;
- shot numbers and cut times increase and fit effective duration;
- action, dialogue and camera load fit time; endpoint/continuation seam lands;
- identity, clothing, props, contacts, geometry, light and screen direction stay
  coherent except at explicit changes;
- camera terms describe compatible mechanics and a final composition;
- dialogue/lyrics/visible text are exact and in original language;
- soundscape/music/audio-reference semantics match recipe audio policy;
- no unavailable reference is described as inspected;
- no unrelated plot, extra subject, spectacle or late action was invented.

This audit improves the prompt and never appears in output. Advisory imperfections
do not block optimization. Only the execution layer may reject objectively invalid
graph inputs.
