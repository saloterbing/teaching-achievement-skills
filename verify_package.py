from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
if manifest["version"] != version:
    raise SystemExit("VERSION and manifest.json do not match")

required = [
    ROOT / "README.md",
    ROOT / "AGENTS.md",
    ROOT / "CHANGELOG.md",
    ROOT / "install.sh",
    ROOT / "skills/vocational-accounting-award-writer/SKILL.md",
    ROOT / "skills/vocational-accounting-award-writer/assets/simple-revision-note-template.md",
    ROOT / "skills/teaching-achievement-diagram-designer/SKILL.md",
]
missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
if missing:
    raise SystemExit(f"Missing required files: {', '.join(missing)}")

sums_path = ROOT / "SHA256SUMS"
if sums_path.is_file():
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected, relative = line.split("  ", 1)
        target = ROOT / relative
        if sha256(target) != expected:
            raise SystemExit(f"Checksum mismatch: {relative}")

print(f"Package verification passed: teaching-achievement-skills v{version}")
