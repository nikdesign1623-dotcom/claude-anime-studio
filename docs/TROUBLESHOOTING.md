# Troubleshooting

Run python scripts/studio.py doctor. Missing tools: install from official sources and reopen terminal. Missing GPU: check driver and hardware; do not assume CUDA is available. Torch detected does not prove CUDA support; check torch.cuda.is_available() inside the ComfyUI environment. OOM: stop, unload unused models, reduce resolution or frame count and retry once. Missing nodes: compare exported graph to installed node schemas. Failed rendering: inspect logs and ffprobe streams. Preserve approved files and rerun only failed shots. Sanitize logs before reporting issues.
