# Cloud renderer benchmark results

Date: 2026-12-26 (UTC)

Branch: `feat/reference-visual-standard`

## Verified runs

| Renderer | GitHub Actions run | Result | Output |
|---|---:|---|---|
| Blender headless / EEVEE | 51867373232 | Success | 540×960 PNG, uploaded artifact |
| Blender headless / EEVEE | 51867340961 | Success | 540×960 PNG, uploaded artifact |
| Three.js 0.182 + Playwright Chromium | 51867545790 | Success | 540×960 PNG, uploaded artifact |

Three.js required a correction to the browser entry module path: `/scene.js` was changed to `/benchmarks/threejs/scene.js`. The corrected run completed dependency installation, browser render, PNG validation, and artifact upload.

## Artifact observations

The captured Blender PNG is 540×960 RGBA and approximately 501 KB. The captured Three.js PNG is 540×960 RGB and approximately 35 KB. File size is not a quality score; image encoders and output formats differ.

Whole-frame RGB statistics from the downloaded artifacts:

| Renderer | Mean RGB | RGB standard deviation |
|---|---|---|
| Blender | (134.9, 106.6, 110.0) | (76.3, 44.2, 43.0) |
| Three.js | (73.5, 29.5, 35.3) | (66.3, 26.3, 20.4) |

These statistics are diagnostic only. They do not establish visual fidelity or perceptual quality. The two renderers currently differ significantly in tone mapping, lighting, shadow softness, and edge treatment.

## Visual inspection

### Blender

- Warm/cool lighting transition is present and relatively smooth.
- Character, wall, window, doorway, and counter are visible at the expected vertical composition.
- The wall is mostly empty; environment storytelling and surface texture are sparse.
- Character is a primitive cutout-like model, not the final character style.
- This is a single still frame, not an animation test.

### Three.js

- Same broad scene layout is present.
- Shadows are substantially harder and more aliased than the Blender output.
- The image is much darker and more red-dominant.
- Edges and contact areas show harsh artifacts; lighting/tone mapping needs calibration.
- This is a single still frame, not an animation test.

## Acceptance status

- [x] Headless Blender cloud render can produce a PNG.
- [x] Three.js + headless Chromium cloud render can produce a PNG.
- [x] Both PNGs pass dimension and non-empty/image-variance validation.
- [ ] Visual parity between renderers.
- [ ] Match to the supplied visual references.
- [ ] Detailed environment materials, props, atmospheric depth, and polished character.
- [ ] Animation, camera motion, audio, and MP4 export.
- [ ] Remote MCP control and end-to-end mobile workflow.

## Next engineering actions

1. Establish one canonical scene contract so the Blender and Three.js backends receive equivalent camera, geometry, lighting, materials, and animation parameters.
2. Calibrate Three.js tone mapping, shadow filtering, and color management against the Blender preview.
3. Add visual regression checks beyond image dimensions and global variance: region composition, luminance distribution, silhouette bounds, and selected frame comparisons.
4. Improve environment detail and material variation before treating either preview as a production-quality sample.
5. Only after renderer behavior is reproducible, implement the hosted job runner and Claude-compatible remote MCP control plane.

## Limits and honesty

These tests use GitHub Actions hosted runners and software/headless rendering. They prove CI execution for small preview renders only. They do not prove GPU acceleration, unlimited free rendering, long-form animation capacity, persistent job orchestration, or a production video pipeline. GitHub Actions quotas and artifact retention apply.
