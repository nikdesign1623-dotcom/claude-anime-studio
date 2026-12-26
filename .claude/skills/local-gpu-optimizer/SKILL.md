---
name: local-gpu-optimizer
description: Detect hardware and tune local inference. Use when the user requests this stage of local anime production.
---
# Detect hardware and tune local inference

Run nvidia-smi if available and inspect RAM, disk and OS. Verify PyTorch CUDA availability in the actual environment. Start batch size 1, short clips and low resolution. Use supported offloading and precision only. On OOM stop, release models, reduce frame count or resolution and retry once. Never promise a VRAM threshold guarantees compatibility.

## Safety and execution
Keep assets local by default; ask before uploads, paid APIs, large downloads, system changes or destructive operations. Review dependency sources and licenses; never disable security controls. Do not report success without verified artifacts. Store private assets outside the repository.
