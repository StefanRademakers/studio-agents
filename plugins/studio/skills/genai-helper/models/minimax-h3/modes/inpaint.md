# Selected mode: Video inpaint / masked regeneration

Use the six Ref2VA-family sections. The source video defines retained pixels,
timing, framing, camera, motion and context. The mask is a technical region
selector and must never appear as a prompt-visible picture or semantic subject.

State the requested content inside the selected region positively and precisely:
identity/object, geometry, pose, material, lighting, occlusion, contact, motion
and entry/exit at mask boundaries. Protect everything outside: original camera,
timing, background, unmasked subjects, performances, shadows, reflections and
audio unless explicitly changed. The inserted/replaced content must inherit the
plate's perspective, lens, exposure, light direction, grain, motion blur and
occlusion order. Track the region over time without edge shimmer or identity
reset. For removal, describe the plausible background/revealed surface that
continues through the hole rather than describing “nothing”.

Use `[video editing]` in summary. Define source-video structure and any replacement
subject from authorized references. Retention should mark source plate/camera/
timing fully preserved and the target region partially preserved or transferred
as appropriate. Describe the edit, not a wholesale remake.

Failure modes: naming the mask as an asset; global restyle; changing unmasked
performance; ignoring contact shadows/reflections; replacement floating above
the plate; inconsistent scale/occlusion; vague “replace character” with no roles.

