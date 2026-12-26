"""Dependency-free project scaffolding and diagnostics."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = ("references", "audio", "workflows", "keyframes", "clips", "renders", "logs")

def doctor():
    report = {"python": sys.version.split()[0], "tools": {n: shutil.which(n) for n in ("git", "claude", "ffmpeg", "ffprobe", "nvidia-smi")}, "torch_installed": importlib.util.find_spec("torch") is not None, "free_disk_gib": round(shutil.disk_usage(ROOT).free / 2**30, 1)}
    if report["tools"]["nvidia-smi"]:
        try:
            p = subprocess.run([report["tools"]["nvidia-smi"], "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"], capture_output=True, text=True, timeout=10)
            report["gpu"] = p.stdout.strip() if p.returncode == 0 else "query failed"
        except (OSError, subprocess.TimeoutExpired):
            report["gpu"] = "query unavailable"
    print(json.dumps(report, indent=2))
    return 0 if all(report["tools"][n] for n in ("git", "claude", "ffmpeg", "ffprobe")) else 1

def init(path):
    p = Path(path).expanduser().resolve()
    if p == ROOT or ROOT in p.parents:
        raise ValueError("Choose a private project outside the repository")
    p.mkdir(parents=True, exist_ok=False)
    for folder in FOLDERS:
        (p / folder).mkdir()
    (p / "script.md").write_text("# Original story\n", encoding="utf-8")
    (p / "manifest.json").write_text(json.dumps({"schema_version": 1, "shots": [], "target": {"width": 1280, "height": 720, "fps": 24}}, indent=2), encoding="utf-8")
    print(p)

def validate():
    skills = sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md"))
    errors = []
    if len(skills) != 12:
        errors.append("Expected 12 skills")
    for p in skills:
        parts = p.read_text(encoding="utf-8").split("---", 2)
        if len(parts) != 3 or parts[0].strip() or f"name: {p.parent.name}" not in parts[1].splitlines() or not any(x.startswith("description: ") and x[13:].strip() for x in parts[1].splitlines()) or not parts[2].strip():
            errors.append(str(p))
    print("\n".join(errors) if errors else "Basic skill structure OK")
    return int(bool(errors))

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor")
    sub.add_parser("validate")
    cmd = sub.add_parser("init")
    cmd.add_argument("path")
    args = parser.parse_args()
    try:
        if args.command == "init":
            init(args.path)
            return 0
        return doctor() if args.command == "doctor" else validate()
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
