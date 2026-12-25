# Reference Visual Standard

**Status:** normative production target, derived from the supplied ZIP's `references/STYLE_BIBLE.md` and `references/frames/` (20 shorts; 38 supplied frame samples).

This document translates the supplied reference material into engine-facing requirements. It does not replace the source frames: final approval must compare actual rendered frames against those references.

## 1. Core visual identity

- Flat 2D cartoon characters with simple expressive faces, thin dark outlines, and flat colors.
- Characters are composited into fully dimensional 3D toon environments; do not flatten the environment into vector art.
- Environments use hand-painted textures, saturated colors, readable geometry, and thin black ink outlines on 3D edges and creases.
- Characters must receive scene lighting and shadows (not pure/emissive unlit shading) and cast contact/ground shadows.
- Props must communicate the literal action or joke. Every sentence/beat should have a visual counterpart.

## 2. Environment, materials, and lighting

- Build environments with clear foreground, midground, and background depth.
- Use hand-painted material treatment with visible surface variation; avoid generic flat-color primitives as final assets.
- Apply thin ink lines to relevant geometric edges and creases without overwhelming the image.
- Use a warm key light with cool blue/purple shadow fill as a recurring baseline.
- Use motivated light pools (for example, window light) that also affect characters and nearby props.
- Lighting and palette should evolve with story beats (the source describes transitions such as noon, sunset, and blue night).
- Use soft depth of field on backgrounds while keeping the narrative subject legible.
- Preserve strong saturation and contrast. Source measurements: median saturation 0.38–0.65, luminance mean 0.43–0.54, luminance standard deviation 0.21–0.29, 2nd percentile luminance 0.03–0.11, and 98th percentile 0.9–1.0. These are reference-analysis bands, not unconditional per-pixel targets.

## 3. Camera and temporal language

- Delivery baseline: vertical 1080 × 1920, 30 fps.
- Camera is predominantly held: approximately 80% of frames are near-static (movement below 0.5 px/frame in the source measurements).
- Camera moves are short ease-out bursts, typically decelerating over roughly 8–10 frames.
- Prefer continuous transitions: follow a moving object, whip-pan with motion blur, fly-through, or a 6–8 frame dissolve when changing location.
- Use slow push-ins during holds, low camera heights, and occasional dutch tilts when motivated by the action.
- Hard cuts should be exceptional, not the default editing language.

## 4. Effects

Use effects as purposeful 2D overlays integrated with the 3D scene: dust puffs, sparks, glow/aura bursts, splash sprites, speed lines, smoke, stars, music notes, and light shafts. Effects should support the action and remain readable at phone size.

## 5. Audio and captions

- Reference audio mix: approximately -14 LUFS integrated, LRA around 2.4 LU, with music/SFX bed approximately 5–10 dB below speech.
- Reference narration pace: approximately 3.5–4.1 words/second.
- **Project rule:** do not generate captions unless the user explicitly asks for them. The source channel's one-word-at-a-time caption treatment is documented for reference only, not enabled by default.

## 6. Quality gates

A preview is not accepted merely because it renders. Inspect representative frames at phone display size and compare them with the supplied reference frames for:

1. 2D character treatment and legibility.
2. 3D environment depth, geometry, and hand-painted material richness.
3. Ink outlines on 3D edges and creases.
4. Shared lighting interaction between characters, props, and environment.
5. Warm/cool lighting separation, saturated palette, and shadow detail.
6. Camera framing, scale, and continuity.
7. Effects integration and visual readability.

A render that resembles flat vector art, uses unlit characters, or lacks dimensional environments fails the visual target even if the MP4 is technically valid.

## 7. Provenance and interpretation

All requirements above are derived from the supplied ZIP reference study. Numerical bands are reported measurements from that study; they are not claims that every frame has identical values. Engine-specific implementation choices remain open until the benchmark is rendered and inspected.
