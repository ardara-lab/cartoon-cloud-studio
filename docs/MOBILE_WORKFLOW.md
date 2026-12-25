# Mobile-first workflow

The project must be usable from an Android phone using browser-based dashboards.

## Intended user flow
1. Open Claude in the mobile browser and connect the remote MCP service.
2. Describe the video and approve a structured shot plan.
3. Run validation and preview generation.
4. Inspect preview frames/video and request revisions.
5. Submit final rendering.
6. Receive job status and download the MP4 artifact.

## Setup constraints
- No requirement to install Blender, Node.js, Python, FFmpeg, Git, or a terminal on the phone.
- Repository changes must be possible through GitHub's web editor.
- Cloud provider setup must be possible through provider dashboards.
- Secrets must be entered into provider secret stores, never pasted into source files.
- Setup instructions must name every external account, quota, and billing condition.

## Acceptance test
A user with only an Android phone and browser can connect Claude, submit a sample project, inspect a preview, request a revision, and download a validated MP4 without running local commands.
