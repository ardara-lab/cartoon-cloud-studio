# Three.js reference scene benchmark

This reproduces the Blender smoke-test layout in a browser WebGL renderer: 9:16 camera, rear wall, door/window recesses, counter, foliage, flat cutout character, warm key, cool fill, shadows and edge accents. It is a first-pass parity scene, not a final art-quality result. Browser rendering uses Chromium SwiftShader in CI, so performance is not representative of a hardware GPU.

Run from the repository root:

```bash
cd benchmarks/threejs
npm install
npx playwright install chromium
cd ../..
mkdir -p artifacts
node benchmarks/threejs/render.mjs
```

Output: `artifacts/threejs-reference.png` relative to the repository root.

Compare against `artifacts/blender-reference.png` only after both are generated. Compare composition, silhouettes, color/luminance distribution, render duration and output size; record the execution environment. Do not choose a renderer from one technical smoke test.
