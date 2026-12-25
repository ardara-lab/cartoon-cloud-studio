# Architecture

## High-level system

```text
Android browser
   | edit story / monitor job
   v
Claude + remote MCP endpoint
   | validate request / create job
   v
Control plane (lightweight API)
   | enqueue immutable job spec
   v
Hosted render runner
   | scene build -> frames -> audio/subtitles -> encode
   v
Object storage / artifact store
   | status + signed download link
   v
Claude reports result to user
```

## Service responsibilities

### Claude and MCP interface
- Accept structured story, shot, asset, and render settings.
- Expose tools for schema validation, job submission, status, cancellation, and artifact listing.
- Return compact progress and downloadable artifact references.
- Keep provider-specific OAuth and transport configuration isolated.

### Control plane
- Authenticate callers and enforce authorization.
- Validate and version every job specification.
- Create an idempotent job record and enqueue work.
- Never render frames or encode video in the API request process.

### Render runner
- Fetch an immutable job specification.
- Build a deterministic scene from versioned assets and parameters.
- Render preview frames first; run quality checks before final output.
- Assemble video, audio, and subtitles; validate the resulting MP4.
- Upload artifacts and report structured status/logs.

## Initial renderer evaluation

Evaluate two implementation paths with small reproducible benchmarks before committing:
1. Blender headless for full 3D scene and animation capabilities. Confirm runner compatibility, memory/runtime limits, and whether GPU acceleration is available; do not assume it is.
2. Three.js with a headless browser for web-native scene rendering. Verify WebGL availability and software-rendering performance in the hosted runner.

The chosen path must pass a sample scene benchmark and visual inspection. A browser-based 3D viewer alone is not a video renderer.

## Job contract

Each job should contain:
- schema_version
- job_id and idempotency_key
- project metadata and target duration
- scene/environment and asset references
- shot list with camera, timing, animation, and lighting
- audio and subtitle tracks
- output profile (resolution, fps, codec, audio codec)
- quality gates and preview/final mode

Jobs must be immutable after submission. Changes create a new job version.

## Security

- Never commit API keys, OAuth secrets, signing keys, or storage credentials.
- Use repository/environment secrets only where required.
- MCP tools must authorize each job and artifact access.
- Validate uploaded JSON size, schema, asset URLs, and allowed file types.
- Use short-lived signed artifact URLs where supported.
- Treat story text and external asset metadata as untrusted input.

## Cost and reliability

Do not select a provider based on a headline free tier alone. Record:
- free quota and billing trigger
- max job duration and memory/CPU
- GPU availability
- artifact/storage quota and retention
- concurrency limits
- cold-start and timeout behavior
- whether public repositories receive different CI minutes than private repositories

Rendering workloads may exceed free-tier limits. The architecture must expose limits and fail safely rather than silently switch to paid usage.
