# Claude Anime Studio

**From Script to Anime. Powered by Your GPU.**

An independent, open-source suite of 12 Claude Code instruction skills for local anime production. Alpha v0.1.0: these are orchestration instructions, not trained models or a turnkey video engine. GPU execution has not yet been validated.

## Quick start

1. Install Git and Claude Code using their official instructions. Review this repository before running any commands.
2. Clone and open the project:

```sh
git clone https://github.com/nikdesign1623-dotcom/claude-anime-studio.git
cd claude-anime-studio
claude
```

3. Invoke `/anime-production-director` and supply your own script, target duration, aspect ratio and authorized character references stored outside the repository.
4. Follow [setup](docs/SETUP.md) and [precautions](docs/SAFETY.md). Approve a small pilot before rendering an episode.

## Skills

- [anime-production-director](.claude/skills/anime-production-director/SKILL.md): Coordinate script-to-video production
- [local-gpu-optimizer](.claude/skills/local-gpu-optimizer/SKILL.md): Detect hardware and tune local inference
- [comfyui-controller](.claude/skills/comfyui-controller/SKILL.md): Configure and execute ComfyUI workflows
- [anime-character-lock](.claude/skills/anime-character-lock/SKILL.md): Maintain reusable character identity
- [anime-storyboard](.claude/skills/anime-storyboard/SKILL.md): Convert scripts into timed shots
- [anime-image-generator](.claude/skills/anime-image-generator/SKILL.md): Generate anime keyframes
- [anime-motion-generator](.claude/skills/anime-motion-generator/SKILL.md): Animate approved keyframes locally
- [cinematic-camera-director](.claude/skills/cinematic-camera-director/SKILL.md): Plan cinematic framing and camera movement
- [horror-atmosphere](.claude/skills/horror-atmosphere/SKILL.md): Design suspense and genre atmosphere
- [anime-lip-sync](.claude/skills/anime-lip-sync/SKILL.md): Synchronize dialogue with animation
- [anime-quality-control](.claude/skills/anime-quality-control/SKILL.md): Inspect generated frames and clips
- [anime-video-renderer](.claude/skills/anime-video-renderer/SKILL.md): Assemble and export final video

## Creator

Nikhil Angadi — ZERO DOSSIER — [Instagram @nikkkhil.gg](https://www.instagram.com/nikkkhil.gg/).

MIT license for repository content; third-party software and models have separate terms. Not affiliated with Anthropic or model vendors. Claude Code access may incur charges even when rendering locally.
