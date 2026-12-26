<div align="center">

# CLAUDE ANIME STUDIO

**From script to screen — a local-first anime production toolkit.**

![License](https://img.shields.io/badge/license-MIT-blue) ![Version](https://img.shields.io/badge/version-0.2.0--alpha-orange) ![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux-lightgrey)

</div>

![Illustrative production concept](assets/studio-concept.svg)

*Original vector concept illustration, not a GPU-generated anime frame.*

## Start here

Claude Anime Studio combines 12 Claude Code skills with a dependency preflight and project scaffolding. It is not a standalone trained model. This alpha does not yet bundle validated image-to-video or lip-sync workflows.

```sh
git clone https://github.com/nikdesign1623-dotcom/claude-anime-studio.git
cd claude-anime-studio
```

Windows PowerShell: `./install.ps1` (review script first). Linux: `bash install.sh`. These scripts perform checks, not privileged installation. Follow the reported missing dependency instructions in [setup](docs/SETUP.md).

Create a private project outside this checkout:

```sh
python scripts/studio.py init ../my-anime
python scripts/studio.py doctor
claude
```

On systems with only python3, substitute python3. Invoke `/anime-production-director` and provide the project path, story and target duration.

## Production pipeline

```mermaid
flowchart LR
 A[Script] --> B[Storyboard] --> C[Character lock] --> D[Keyframes] --> E[Motion pilot] --> F[Audio] --> G[QC] --> H[Export]
```

## Skills

| Stage | Skill |
|---|---|
| Planning | anime-production-director, anime-storyboard |
| Hardware | local-gpu-optimizer, comfyui-controller |
| Visuals | anime-character-lock, anime-image-generator, cinematic-camera-director, horror-atmosphere |
| Motion and audio | anime-motion-generator, anime-lip-sync |
| Delivery | anime-quality-control, anime-video-renderer |

All skills live in [.claude/skills](.claude/skills).

## Hardware profiles

| VRAM | Starting profile | Verification |
|---|---|---|
| 4–8 GB | Low-resolution images, batch 1 | Not benchmarked |
| 12–16 GB | Larger images, short motion pilots | Not benchmarked |
| 24 GB+ | Larger video workflows if compatible | Not benchmarked |

These are planning heuristics, not supported-hardware guarantees.

## Examples and documentation

- [Fictional pilot](examples/pilot.md) and [six-shot storyboard](examples/storyboard.md)
- [Setup](docs/SETUP.md), [Safety](docs/SAFETY.md), [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Workflow integration](workflows/README.md), [Maintenance](docs/MAINTENANCE.md), [Roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md), [Security](SECURITY.md)

## Status and license

Alpha: source and scaffolding only. Real GPU rendering, model compatibility and end-to-end validation remain pending. Local rendering does not make Claude Code offline. MIT applies to repository content; third-party models and tools have separate terms. Independent project, not affiliated with Anthropic.
