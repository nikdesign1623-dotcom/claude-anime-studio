# Setup guide

Target Windows and Linux with NVIDIA CUDA; other backends require separate validation. Install Git, Claude Code, Python as required by your chosen ComfyUI release, and FFmpeg from trusted sources. Check `nvidia-smi`, `python --version`, `ffmpeg -version`, and available disk space. Use an isolated environment. Follow official [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and [PyTorch](https://pytorch.org/get-started/locally/) instructions for your OS and driver. Do not blindly install a CUDA toolkit or change drivers.

Start ComfyUI on localhost and test its UI. Download only licensed compatible checkpoints from trusted publishers, preferring safetensors where supported. Export a tested API workflow from ComfyUI. Optional tools include [AnimateDiff](https://github.com/guoyww/AnimateDiff), [ControlNet](https://github.com/lllyasviel/ControlNet), [IP-Adapter](https://github.com/tencent-ailab/IP-Adapter), and [FFmpeg](https://ffmpeg.org/). Check compatibility before installing custom nodes. No model weights or executable workflows are bundled.

## Hardware starting points
- 4–8 GB VRAM: batch 1, SD 1.5-class images, short low-resolution motion tests; limited animation fallback if needed.
- 12–16 GB: test larger image models and short video workflows.
- 24 GB+: consider larger video models subject to actual requirements.

These are not guarantees. Benchmark peak VRAM, time and visual quality. Use CPU offload only where supported; expect slower rendering.

## Project layout
Keep a separate private project directory with script, references, audio, workflows, keyframes, clips, renders and manifest. Tell Claude the path. Start with a 2-second pilot. Save seeds, model hashes, settings and approved frames. For OOM reduce frames/resolution and unload unused models; for missing nodes inspect the workflow and install only reviewed compatible dependencies. For CUDA errors verify driver and PyTorch build. For FFmpeg errors inspect input streams with ffprobe. Do not batch render until pilot passes.
