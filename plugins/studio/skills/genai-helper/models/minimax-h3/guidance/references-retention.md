# Reference composition and retention reasoning

Build a content graph before writing:

1. List output subjects and environment units.
2. Attach each desired attribute to its authorized source token.
3. Attach temporal roles—performance, camera, cuts, source plate, endpoint,
   guide, pose, audio—to the asset supplying them.
4. State collisions explicitly: if identity comes from one source and clothing
   from another, identity source does not also donate its clothes.
5. Choose retention per defined role, not per whole file.

`subject_definitions` lines must say what the subject is, which canonical sources
supply which aspects, and the important observable traits. Example pattern:
`<Subject 1> is the woman whose facial identity and hair come from @image1, whose
burgundy coat comes from @image3, and whose walking performance follows @video1.`
One picture may produce `<Subject 1>` person, `<Subject 2>` handbag and `<Subject
3>` station environment. One subject may combine many sources.

Use a standalone picture definition only for a concrete first/last/keyframe,
edited keyframe, storyboard or composition anchor. Use a video definition for
direct edit, continuation or whole-video temporal structure. Subject content
inside video remains separately defined. Use audio definitions only for authorized
signals.

`summary` is one short paragraph with exact task prefix. `retention_analysis`
then records every used label and where it applies:

- `fully_preserved`: all characteristics included in that definition remain;
- `partially_preserved`: the role remains but named characteristics change;
- `attribute_transfer`: named traits transfer to another identifiable subject;
- `weak_reference`: broad style/category/composition only;
- audio: `fully_copy`, `partially_copy`, `reference`, `weak_reference`.

For character replacement: source video performance/camera/timing can be fully
preserved while source actor appearance is deliberately not retained; new identity
is attribute-transferred or fully preserved from its image. For wardrobe transfer:
preserve target identity/body/performance and transfer only garment cut, material,
color and fit. For style transfer: mark style weak/attribute transfer rather than
claiming source scene geometry is preserved. For environment replacement: preserve
subject trajectory/scale/contacts and transfer environment geometry/light from
the environment source.

Never say fully preserved and then alter the definition. Never use “everything
from @image1” when only identity is wanted. Never introduce labels in summary or
timeline that were not defined. Mention each reference where its effect becomes
visible/audible, not merely in the header.

