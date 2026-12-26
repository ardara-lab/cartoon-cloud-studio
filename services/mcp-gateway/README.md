# Remote MCP gateway

This Worker is the lightweight control plane for Cartoon Cloud Studio. It exposes Streamable HTTP at `/mcp` and delegates still-preview rendering to GitHub Actions. It does not render frames inside the Worker.

## MCP tools

- `service_health` — gateway readiness.
- `submit_preview_render` — dispatch the existing GitHub Actions still-preview workflow.
- `submit_animation_render` — dispatch a Blender MP4 render using a selected semantic action and duration.
- `recent_animation_jobs` — list recent animation render jobs.
- `get_animation_job_status` — inspect an animation run and its artifact metadata; the current GitHub artifact is a ZIP requiring authentication, not a direct MP4 download.
- `recent_render_jobs` — list recent preview runs.
- `get_render_job_status` — inspect a run and its artifact metadata.

The worker now dispatches both still previews and semantic-action MP4 renders. Story-to-scene planning, arbitrary scene JSON, audio/TTS/subtitles, and direct artifact streaming are not implemented yet.

## Configuration

1. Create a Cloudflare account and Worker.
2. In the Cloudflare Worker settings, add the non-secret variables from `wrangler.toml`: repository owner/name, branch ref, and workflow filename.
3. Add secret `MCP_API_TOKEN` and secret `GITHUB_TOKEN`. The GitHub token must have Actions write permission for the configured repository. Never put either secret in source control.
4. The workflow file `.github/workflows/cloud-render-job.yml` must exist on the repository's default branch before GitHub's workflow-dispatch endpoint can run it. The selected `GITHUB_REF` is the branch whose source will be rendered.
5. Install dependencies and type-check from this directory:
   `npm install`
   `npm run typecheck`
6. Deploy with `npm run deploy`. Set the secrets using Wrangler or the Cloudflare dashboard.
7. Add the resulting HTTPS `/mcp` URL as a custom connector in Claude. Configure the connector to send the Worker API token as a Bearer token.

## Security notes

- The MCP route fails closed if the bearer token is missing or incorrect.
- Use a unique, high-entropy token and rotate it if exposed.
- The GitHub token is stored only as a Worker secret.
- This gateway is single-operator and uses one configured GitHub repository/branch. Multi-user identity, per-project authorization, quotas, cancellation, and audit logs are not implemented.
- Do not deploy with an empty token or a broad GitHub token.
- The public `/healthz` route reveals only a generic liveness response.

## Verification status

Source scaffold only. Deployment, Cloudflare secret setup, Claude connector handshake, GitHub dispatch, and artifact retrieval have not yet been run end-to-end.
