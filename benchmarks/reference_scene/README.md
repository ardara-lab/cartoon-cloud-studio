# Reference Scene Renderer Benchmark

This benchmark is a technical smoke test, not a final quality claim. It creates one vertical scene containing a dimensional toon street/interior-style environment, layered depth, hand-painted-like procedural surface variation, a flat 2D character card, ink-like edge accents, warm key light, cool fill, shadows, and depth of field.

## Run Blender

```bash
blender --background --factory-startup --python benchmarks/reference_scene/blender_scene.py -- --output artifacts/blender-reference.png
```

The output is 540x960 for fast CI iteration (same 9:16 composition as the 1080x1920 delivery profile). Increase `--scale` to 2 for 1080x1920.

## Acceptance checks

- PNG exists and is 9:16.
- Output is not blank and has measurable luminance variation.
- Inspect the artifact visually. Passing technical checks does not establish visual similarity to the supplied frames.

## Renderer decision

Do not select Blender or Three.js based on this smoke test alone. The next comparison must reproduce the same camera, geometry, materials, lighting, and output dimensions in Three.js/headless Chromium, then compare render time, memory, WebGL availability, and visual results. Both implementations must use the same scene contract.
