# Roadmap

## M0 — Foundation
- [x] Create clean repository.
- [x] Record product requirements and architecture boundaries.
- [ ] Verify provider quotas and Android-browser setup paths.
- [ ] Add threat model and provider decision record.

## M1 — Scene contract
- [ ] Define versioned JSON schema for project, scene, shots, animation, camera, lights, audio, subtitles, and output.
- [ ] Add valid and invalid fixtures.
- [ ] Add deterministic schema validation tests.

## M2 — Renderer proof of concept
- [ ] Benchmark Blender headless and Three.js/headless browser.
- [ ] Render a single environment with one character placeholder and camera move.
- [ ] Save preview frames and compare against expected framing and scale.
- [ ] Select renderer only after inspection.

## M3 — Hosted jobs
- [ ] Define job lifecycle and idempotency.
- [ ] Implement queue and hosted runner.
- [ ] Upload preview/final artifacts.
- [ ] Add status, logs, cancellation, retry, and retention behavior.

## M4 — Claude remote MCP
- [ ] Confirm current Claude remote MCP transport and OAuth requirements.
- [ ] Implement tools against the stable job contract.
- [ ] Test authentication from Claude on mobile browser.
- [ ] Keep MCP server separate from renderer.

## M5 — Media pipeline
- [ ] Add TTS provider adapter.
- [ ] Add voice timing and subtitle generation.
- [ ] Add FFmpeg assembly and MP4 validation.
- [ ] Add audio/video sync tests.

## M6 — Release readiness
- [ ] Complete Android-only setup guide.
- [ ] Run an end-to-end sample from Claude to downloadable MP4.
- [ ] Document exact quotas, limitations, and any paid requirements.
