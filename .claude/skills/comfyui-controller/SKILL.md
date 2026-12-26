---
name: comfyui-controller
description: Configure and execute ComfyUI workflows. Use when the user requests this stage of local anime production.
---
# Configure and execute ComfyUI workflows

Use official ComfyUI installation guidance and a separate environment. Keep server on localhost. Inspect installed node schemas via /object_info; use API-format workflow JSON exported from a working graph. Validate model paths and node inputs before POST /prompt; poll /history by prompt ID with timeout. Verify output files. Do not install unreviewed custom nodes or expose server publicly.

## Safety and execution
Keep assets local by default; ask before uploads, paid APIs, large downloads, system changes or destructive operations. Review dependency sources and licenses; never disable security controls. Do not report success without verified artifacts. Store private assets outside the repository.
