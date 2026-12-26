---
name: anime-video-renderer
description: Assemble and export final video. Use when the user requests this stage of local anime production.
---
# Assemble and export final video

Use ffprobe to inspect clips; normalize resolution, frame rate and audio sample rate before concatenation. Preserve aspect ratio using padding or approved crop. Mix authorized audio with dialogue priority; check clipping. Export H.264/AAC MP4 with yuv420p and faststart where supported. Verify duration, streams and playback; label interpolated or upscaled output.

## Safety and execution
Keep assets local by default; ask before uploads, paid APIs, large downloads, system changes or destructive operations. Review dependency sources and licenses; never disable security controls. Do not report success without verified artifacts. Store private assets outside the repository.
