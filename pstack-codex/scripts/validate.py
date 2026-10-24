"""Offline structural validation of this repository, not agent-behavior proof."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


SKILLS = {"pstack-plan", "pstack-review", "pstack-verify"}
REQUIRED = (
    "README.md", "AGENTS.md", "LICENSE", "upstream-lock.json",
    "docs/BOUNDARIES.md", "docs/CAPABILITIES.md", "docs/PROVENANCE.md",
    "docs/CHANGES.md", "docs/DEPENDENCIES.md", "docs/ACCEPTANCE.md",
)


def inside(root, relative):
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"path escapes package: {relative}")
    return path


def validate(root):
    root = Path(root).resolve()
    errors = []
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f"missing required file: {name}")
    try:
        lock = json.loads((root / "upstream-lock.json").read_text())
        if not re.fullmatch(r"[0-9a-f]{40}", lock["revision"]):
            errors.append("upstream revision must be a full commit SHA")
        if lock["repository"] != "https://github.com/cursor/plugins" or lock["subdirectory"] != "pstack":
            errors.append("unexpected upstream identity")
        if lock["license"] != "MIT" or lock["copyright"] != "Copyright (c) 2026 Lauren Tan":
            errors.append("upstream attribution changed")
        seen = set()
        for entry in lock["files"]:
            name = entry["snapshot_path"]
            if name in seen:
                errors.append(f"duplicate snapshot: {name}")
            seen.add(name)
            if name != "upstream/" + entry["upstream_path"] + ".txt" or not entry["upstream_path"].startswith("pstack/"):
                errors.append(f"invalid snapshot mapping: {name}")
            data = inside(root, name).read_bytes()
            blob = b"blob " + str(len(data)).encode() + b"\0" + data
            if hashlib.sha1(blob).hexdigest() != entry["git_blob_sha1"]:
                errors.append(f"Git blob mismatch: {name}")
            if hashlib.sha256(data).hexdigest() != entry["sha256"]:
                errors.append(f"SHA256 mismatch: {name}")
        actual = {str(p.relative_to(root)) for p in (root / "upstream").rglob("*") if p.is_file()}
        if actual != seen:
            errors.append("snapshot inventory differs from lock")
        if (root / "LICENSE").read_bytes() != (root / "upstream/pstack/LICENSE.txt").read_bytes():
            errors.append("root license differs from upstream notice")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"invalid upstream lock/snapshot: {exc}")

    skill_files = list((root / ".agents/skills").glob("*/SKILL.md"))
    if {p.parent.name for p in skill_files} != SKILLS:
        errors.append("expected exactly the three adapter skills")
    for path in skill_files:
        content = path.read_text()
        match = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
        if not match:
            errors.append(f"missing frontmatter: {path.relative_to(root)}")
            continue
        fields = dict(re.findall(r"^(name|description): (.+)$", match[1], re.M))
        if fields.get("name") != path.parent.name or not fields.get("description", "").strip():
            errors.append(f"invalid skill metadata: {path.relative_to(root)}")
        if "disable-model-invocation" in match[1]:
            errors.append(f"Cursor-only metadata: {path.relative_to(root)}")

    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if any(part in {".git", "__pycache__"} for part in rel.parts):
            continue
        if path.is_symlink():
            errors.append(f"symlink not supported in package: {rel}")
            continue
        if not path.is_file():
            continue
        if rel.parts[0] == "upstream":
            if path.suffix != ".txt" or path.stat().st_mode & 0o111:
                errors.append(f"upstream snapshot is active/executable: {rel}")
            continue
        if rel.parts[0] in {".cursor", ".cursor-plugin", ".codex"} or path.name in {"mcp.json", "plugin.json", "hooks.json"}:
            errors.append(f"unexpected active integration config: {rel}")
        if path.suffix != ".md":
            continue
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text()):
            target = target.strip("<>")
            if urlsplit(target).scheme or target.startswith("#"):
                continue
            relative = unquote(target.split("#", 1)[0])
            try:
                resolved = inside(root, str(path.parent.relative_to(root) / relative))
                if not resolved.exists():
                    errors.append(f"broken local link in {rel}: {target}")
            except ValueError:
                errors.append(f"escaping local link in {rel}: {target}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        print("\n".join("FAIL " + error for error in errors))
        return 1
    print("PASS: upstream snapshots, license, skill metadata, package references and inactive upstream packaging")
    print("LIMIT: static validation only; no agent trial or app runtime checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
