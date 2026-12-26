# Cartoon Cloud Studio

Cloud-first toolkit for producing short 3D cartoon videos from a mobile browser with Claude as the creative and orchestration interface.

## Project status

**Stage: foundation / renderer proof-of-concept.** Both Blender headless/EEVEE and Three.js 0.182 + Playwright Chromium preview workflows have completed successfully on GitHub Actions. The cloud-render job also completed a Blender 540×960 PNG render, validation, metadata generation, and artifact upload. A two-second Blender H.264 MP4 smoke test now passes in GitHub Actions (540×960, 30 fps, 60 frames). This proves the silent video encoding path only; the rendered character motion still needs visual rig correction and quality review. The renderers currently have visible differences in lighting, shadows, and color treatment.

## Product goals

- Mobile-first operation: author, configure, and monitor production from a mobile browser; no local PC or command-line setup.
- Claude-compatible remote MCP interface, kept separate from the rendering backend.
- Structured story and shot plans that can be validated before rendering.
- 3D scenes, environment, props, animation, camera, lighting, sound, subtitles, and MP4 output.
- Prefer open-source components and free tiers where practical; document quotas, limits, and paid dependencies honestly.
- Preview and final-render modes, job status, logs, and downloadable artifacts.

## Architecture principles

1. **Control plane is not the renderer.** The remote MCP service validates requests and queues jobs; it must not perform heavyweight 3D rendering inside a request-limited serverless function.
2. **Hosted workers do the heavy work.** Rendering and encoding run in a separate hosted execution environment.
3. **Mobile-first setup.** Configuration must be possible through web dashboards and repository files edited in GitHub's browser UI.
4. **Provider boundaries.** MCP transport/authentication, job queue, renderer, storage, and media pipeline are replaceable modules.
5. **Quality gates.** A successful job means more than a generated MP4: validate duration, resolution, frame rate, audio, subtitles, and inspect preview frames.
6. **No unverified claims.** A feature is not called working until a reproducible test passes.

## Planned milestones

- [ ] M0 — Repository foundation, requirements, threat model, and cost/limit matrix.
- [x] M1 — Minimal scene schema and deterministic validation.
- [ ] M2 — Headless preview renderer and visual regression fixtures (**partial**: Blender and Three.js cloud PNG renderers pass; visual quality, renderer parity, and reference match are not approved).
- [ ] M3 — Hosted render job runner with artifacts and resumable status (**partial**: GitHub Actions still-preview job and artifact upload pass; job queue/resume/cancel are not implemented).
- [ ] M4 — Remote MCP server with Claude-compatible authentication and tools.
- [ ] M5 — Audio, TTS integration boundary, subtitles, and FFmpeg assembly (**partial**: silent H.264 MP4 smoke test passes; audio/TTS/subtitles are not implemented).
- [ ] M6 — End-to-end mobile-browser setup guide and tested sample production.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Development plan](docs/ROADMAP.md)
- [Mobile-first operating model](docs/MOBILE_WORKFLOW.md)
- [Reference visual standard](docs/REFERENCE_VISUAL_STANDARD.md)
- [Cloud renderer benchmark results](docs/RENDER_BENCHMARK_RESULTS.md)
- [Cloud render job workflow](.github/workflows/cloud-render-job.yml) — still-preview job for Blender or Three.js.
- [Cloud video smoke test](.github/workflows/cloud-video-smoke-test.yml) — two-second silent H.264 encoding proof-of-concept; codec, 540×960, 30 fps, and duration validation pass.
- [Semantic animation actions](animation/README.md) — renderer-neutral action names expanded into semantic pose keyframes; renderer/rig integration remains pending.
- [Remote MCP gateway scaffold](services/mcp-gateway/README.md) — authenticated Streamable HTTP control plane; deployment and end-to-end connector tests are pending.

## Current limitations

The Blender and Three.js benchmark workflows produce still previews. A separate Blender smoke test also produces a short silent MP4, but this is not yet a complete animated-scene pipeline. The images are technical smoke tests and still have composition, material, lighting, and asset-detail gaps; they are not visual-quality approvals. There is no deployed MCP service, job queue, persistent production storage, audio pipeline, or verified end-to-end mobile workflow. GitHub Actions is a CI/benchmark runner with quotas and artifact retention limits, not a promise of unlimited free production rendering. Provider free-tier availability, quotas, execution time, storage retention, and GPU availability must be checked before selecting a production runner.
