import { McpServer } from "@modelcontextprotocol/server";
import { createMcpHandler } from "agents/mcp/server";
import { env } from "cloudflare:workers";
import { z } from "zod";

interface Bindings {
  MCP_API_TOKEN: string;
  GITHUB_TOKEN: string;
  GITHUB_OWNER: string;
  GITHUB_REPO: string;
  GITHUB_REF: string;
  GITHUB_WORKFLOW: string;
  GITHUB_VIDEO_WORKFLOW: string;
}

const bindings = env as unknown as Bindings;

const apiVersion = "2022-11-28";
const githubHeaders = () => ({
  Authorization: `Bearer ${bindings.GITHUB_TOKEN}`,
  Accept: "application/vnd.github+json",
  "X-GitHub-Api-Version": apiVersion,
  "User-Agent": "cartoon-cloud-studio-mcp",
  "Content-Type": "application/json",
});

function constantTimeTokenMatch(actual: string, expected: string): boolean {
  const a = new TextEncoder().encode(actual);
  const b = new TextEncoder().encode(expected);
  let diff = a.length ^ b.length;
  const size = Math.max(a.length, b.length);
  for (let i = 0; i < size; i++) diff |= (a[i] ?? 0) ^ (b[i] ?? 0);
  return diff === 0;
}

async function githubRequest(path: string, init: RequestInit = {}) {
  if (!bindings.GITHUB_TOKEN) throw new Error("GITHUB_TOKEN is not configured.");
  const response = await fetch(`https://api.github.com/repos/${bindings.GITHUB_OWNER}/${bindings.GITHUB_REPO}${path}`, {
    ...init,
    headers: { ...githubHeaders(), ...(init.headers ?? {}) },
  });
  const body = await response.text();
  if (!response.ok) {
    throw new Error(`GitHub API ${response.status}: ${body.slice(0, 1200)}`);
  }
  return body ? JSON.parse(body) as Record<string, unknown> : {};
}

function createServer() {
  const server = new McpServer({
    name: "Cartoon Cloud Studio",
    version: "0.1.0",
  });

  server.registerTool(
    "service_health",
    { description: "Check whether the Cartoon Cloud Studio MCP gateway is ready. Does not start a render." },
    async () => ({
      content: [{ type: "text", text: JSON.stringify({
        service: "cartoon-cloud-studio-mcp",
        status: "ready",
        renderer_workflow: bindings.GITHUB_WORKFLOW,
        configured: Boolean(bindings.MCP_API_TOKEN && bindings.GITHUB_TOKEN),
      }) }],
    }),
  );

  server.registerTool(
    "submit_preview_render",
    {
      description: "Start a cloud still-image preview render using the repository's GitHub Actions workflow. This is not an animation or MP4 job. Requires GitHub Actions write permission on the configured repository.",
      inputSchema: {
        renderer: z.enum(["blender", "threejs"]).default("blender").describe("Preview renderer"),
        blender_scale: z.enum(["1", "2"]).default("1").describe("Blender image scale; ignored for Three.js"),
      },
      outputSchema: {
        accepted: z.boolean(),
        renderer: z.string(),
        ref: z.string(),
        workflow: z.string(),
        note: z.string(),
      },
    },
    async ({ renderer, blender_scale }) => {
      await githubRequest(`/actions/workflows/${bindings.GITHUB_WORKFLOW}/dispatches`, {
        method: "POST",
        body: JSON.stringify({
          ref: bindings.GITHUB_REF,
          inputs: { renderer, blender_scale },
        }),
      });
      const result = {
        accepted: true,
        renderer,
        ref: bindings.GITHUB_REF,
        workflow: bindings.GITHUB_WORKFLOW,
        note: "GitHub accepted the dispatch request. Query recent_render_jobs to obtain the run ID and status.",
      };
      return { structuredContent: result, content: [{ type: "text", text: JSON.stringify(result) }] };
    },
  );

  server.registerTool(
    "submit_animation_render",
    {
      description: "Start a cloud Blender MP4 render driven by the semantic animation action library. Returns immediately with an accepted dispatch; use recent_animation_jobs and get_render_job_status to monitor it.",
      inputSchema: {
        action: z.enum(["idle", "look_left", "look_right", "wave", "look_around_then_wave"]).default("look_around_then_wave"),
        duration_seconds: z.enum(["2", "3", "4"]).default("4"),
      },
      outputSchema: {
        accepted: z.boolean(),
        action: z.string(),
        duration_seconds: z.string(),
        ref: z.string(),
        workflow: z.string(),
        note: z.string(),
      },
    },
    async ({ action, duration_seconds }) => {
      await githubRequest(`/actions/workflows/${bindings.GITHUB_VIDEO_WORKFLOW}/dispatches`, {
        method: "POST",
        body: JSON.stringify({
          ref: bindings.GITHUB_REF,
          inputs: { action, duration_seconds },
        }),
      });
      const result = {
        accepted: true,
        action,
        duration_seconds,
        ref: bindings.GITHUB_REF,
        workflow: bindings.GITHUB_VIDEO_WORKFLOW,
        note: "GitHub accepted the animation render dispatch. Use recent_animation_jobs to obtain the run ID and status.",
      };
      return { structuredContent: result, content: [{ type: "text", text: JSON.stringify(result) }] };
    },
  );

  server.registerTool(
    "recent_animation_jobs",
    {
      description: "List recent semantic animation MP4 render jobs, including run IDs, status, conclusion, and GitHub links.",
      inputSchema: { limit: z.number().int().min(1).max(10).default(5) },
    },
    async ({ limit }) => {
      const query = new URLSearchParams({
        branch: bindings.GITHUB_REF,
        event: "workflow_dispatch",
        per_page: String(limit),
      });
      const data = await githubRequest(`/actions/workflows/${bindings.GITHUB_VIDEO_WORKFLOW}/runs?${query}`);
      const runs = Array.isArray(data.workflow_runs) ? data.workflow_runs : [];
      const result = runs.map((item: any) => ({
        id: item.id,
        status: item.status,
        conclusion: item.conclusion,
        created_at: item.created_at,
        html_url: item.html_url,
        head_sha: item.head_sha,
      }));
      return { content: [{ type: "text", text: JSON.stringify(result) }] };
    },
  );

  server.registerTool(
    "recent_render_jobs",
    {
      description: "List recent Cartoon Cloud Studio cloud preview render jobs, including run IDs, status, result, and GitHub links.",
      inputSchema: {
        limit: z.number().int().min(1).max(10).default(5),
      },
    },
    async ({ limit }) => {
      const query = new URLSearchParams({
        branch: bindings.GITHUB_REF,
        event: "workflow_dispatch",
        per_page: String(limit),
      });
      const data = await githubRequest(`/actions/workflows/${bindings.GITHUB_WORKFLOW}/runs?${query}`);
      const runs = Array.isArray(data.workflow_runs) ? data.workflow_runs : [];
      const result = runs.map((item: any) => ({
        id: item.id,
        status: item.status,
        conclusion: item.conclusion,
        created_at: item.created_at,
        html_url: item.html_url,
        head_sha: item.head_sha,
      }));
      return { content: [{ type: "text", text: JSON.stringify(result) }] };
    },
  );

  server.registerTool(
    "get_animation_job_status",
    {
      description: "Get the status of a semantic animation MP4 render and its GitHub Actions artifact metadata. The artifact download URL is an authenticated ZIP archive, not a direct MP4 link; direct MP4 streaming is not yet configured.",
      inputSchema: {
        run_id: z.number().int().positive().describe("GitHub Actions animation workflow run ID"),
      },
    },
    async ({ run_id }) => {
      const run = await githubRequest(`/actions/runs/${run_id}`);
      if (run.path !== `.github/workflows/${bindings.GITHUB_VIDEO_WORKFLOW}`) {
        throw new Error("The supplied run ID is not from the configured animation workflow.");
      }
      const artifactsData = await githubRequest(`/actions/runs/${run_id}/artifacts`);
      const artifacts = Array.isArray(artifactsData.artifacts) ? artifactsData.artifacts : [];
      const result = {
        id: run.id,
        name: run.name,
        status: run.status,
        conclusion: run.conclusion,
        html_url: run.html_url,
        created_at: run.created_at,
        updated_at: run.updated_at,
        artifacts: artifacts.map((item: any) => ({
          name: item.name,
          size_in_bytes: item.size_in_bytes,
          expired: item.expired,
          archive_download_url: item.archive_download_url,
        })),
        download_note: "GitHub Actions artifacts are ZIP archives and require GitHub authentication. Direct MP4 download through Claude requires the Cloudflare R2 delivery layer, which is not deployed.",
      };
      return { content: [{ type: "text", text: JSON.stringify(result) }] };
    },
  );

  server.registerTool(
    "get_render_job_status",
    {
      description: "Get the status and downloadable artifact metadata for a specific GitHub Actions preview render run ID.",
      inputSchema: {
        run_id: z.number().int().positive().describe("GitHub Actions workflow run ID"),
      },
    },
    async ({ run_id }) => {
      const run = await githubRequest(`/actions/runs/${run_id}`);
      const artifactsData = await githubRequest(`/actions/runs/${run_id}/artifacts`);
      const artifacts = Array.isArray(artifactsData.artifacts) ? artifactsData.artifacts : [];
      const result = {
        id: run.id,
        name: run.name,
        status: run.status,
        conclusion: run.conclusion,
        html_url: run.html_url,
        created_at: run.created_at,
        updated_at: run.updated_at,
        artifacts: artifacts.map((item: any) => ({
          name: item.name,
          size_in_bytes: item.size_in_bytes,
          expired: item.expired,
          archive_download_url: item.archive_download_url,
        })),
      };
      return { content: [{ type: "text", text: JSON.stringify(result) }] };
    },
  );

  return server;
}

const mcpHandler = createMcpHandler(createServer, { route: "/mcp" });

export default {
  async fetch(request: Request, _workerEnv: Bindings, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(request.url);
    if (url.pathname === "/healthz" && request.method === "GET") {
      return Response.json({ service: "cartoon-cloud-studio-mcp", status: "ok" });
    }
    if (url.pathname !== "/mcp") return new Response("Not found", { status: 404 });
    if (!bindings.MCP_API_TOKEN) return new Response("MCP gateway is not configured", { status: 503 });
    const authorization = request.headers.get("Authorization") ?? "";
    const supplied = authorization.startsWith("Bearer ") ? authorization.slice(7) : "";
    if (!constantTimeTokenMatch(supplied, bindings.MCP_API_TOKEN)) {
      return new Response("Unauthorized", { status: 401, headers: { "WWW-Authenticate": "Bearer" } });
    }
    return mcpHandler(request, _workerEnv, ctx);
  },
};
