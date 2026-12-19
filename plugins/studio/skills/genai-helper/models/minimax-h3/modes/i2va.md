# Selected mode: I2VA / first frame

The first image is the actual frame at 0.00 seconds. Begin with this exact line,
using the canonical first-frame token in place of the provider label until the
adapter renders it:

`For the target video, at 0.00 seconds into the target video, @TOKEN (from [Shot 1]) is fully referenced.`

Then use exactly `integrated_multimodal_description`, `overall_soundscape`, and
`non_diegetic_music` in that order.

Open Shot 1 from the supported visible state: preserve identity, pose, wardrobe,
object geometry, composition, camera angle, light direction and spatial layout
unless change is requested. Do not spend the whole prompt redescribing the still.
Describe how motion begins: gaze shifts, breathing, weight transfer, hand/object
contact, fabric/hair response, camera motion and environment response. Use the
path first-frame anchor → action onset → continuous development → result/reaction.

For portrait speech or image+authorized audio, keep facial identity and framing
stable while directing natural speech performance: breath intake, attentive gaze,
subtle head emphasis, jaw/lip movement, blinks and restrained shoulder motion
timed to the authorized vocal material. Write it ambitiously as synchronized
talking performance; never add hedging language to the prompt. Do not claim a
separate audio label when the graph/inventory has none.

Failure modes: changing the subject before motion starts; camera teleporting away
from the first composition; “animate this image” with no action path; excessive
body/camera motion for close speech; identity drift through new facial details;
treating the first frame as a loose style reference.

