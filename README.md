# Cartoon Cloud Studio

Cloud-first toolkit for producing short 3D cartoon videos from a mobile browser with Claude as the creative and orchestration interface.

## Project status

**Stage: foundation / architecture definition.** This repository is newly created. No renderer, MCP server, deployment, or end-to-end video export is currently verified.

## Product goals

- Mobile-first operation: author, configure, and monitor production from an Android browser; no local PC or command-line setup.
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
- [ ] M1 — Minimal scene schema and deterministic validation.
- [ ] M2 — Headless preview renderer and visual regression fixtures.
- [ ] M3 — Hosted render job runner with artifacts and resumable status.
- [ ] M4 — Remote MCP server with Claude-compatible authentication and tools.
- [ ] M5 — Audio, TTS integration boundary, subtitles, and FFmpeg assembly.
- [ ] M6 — End-to-end Android-browser setup guide and tested sample production.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Development plan](docs/ROADMAP.md)
- [Mobile-first operating model](docs/MOBILE_WORKFLOW.md)

## Current limitations

This repository is a clean starting point. It does not yet deploy anything or produce video. Free-tier availability, quotas, execution time, storage retention, and GPU availability must be checked before selecting a production runner.
