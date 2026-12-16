#!/usr/bin/env python3
"""Validate the unpacked Novel Writing Skill package.

Run from any directory: python scripts/validate_package.py [PACKAGE_ROOT]
The default root is the parent folder of this script.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    skill_path = root / "SKILL.md"
    readme_path = root / "README.md"
    manifest_path = root / "MANIFEST.md"

    for p in (skill_path, readme_path, manifest_path):
        if not p.is_file():
            errors.append(f"Missing required file: {p.name}")
    if errors:
        return errors

    skill = skill_path.read_text(encoding="utf-8")
    fm = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", skill, re.S)
    if not fm:
        errors.append("SKILL.md must begin with YAML frontmatter.")
        metadata = ""
    else:
        metadata = fm.group(1)
    name = re.search(r"(?m)^name:\s*([^\n]+)\s*$", metadata)
    desc = re.search(r"(?m)^description:\s*(.+)$", metadata)
    if not name or name.group(1).strip() != "novel-writing":
        errors.append("Frontmatter must define name: novel-writing.")
    if not desc:
        errors.append("Frontmatter must define a non-empty description.")
    else:
        d_raw = desc.group(1).strip()
        if len(d_raw) > 1024:
            errors.append(f"Frontmatter description exceeds 1024 characters ({len(d_raw)}).")
        d = d_raw.lower()
        for trigger in ("humanize", "make this sound less like ai", "remove the ai tells", "de-ai"):
            if trigger not in d:
                errors.append(f"Frontmatter description is missing trigger phrase: {trigger}")

    readme = readme_path.read_text(encoding="utf-8")
    if r"\n" in readme:
        errors.append("README.md contains a literal \\n sequence; use a real line break.")

    manifest = manifest_path.read_text(encoding="utf-8")
    declared: set[str] = set()
    for line in manifest.splitlines():
        m = re.match(r"\|\s*`([^`]+)`\s*\|\s*(.*?)\s*\|\s*$", line)
        if m:
            path, purpose = m.groups()
            declared.add(path)
            if not purpose or purpose.lower() in {
                "task-specific reference or supporting resource",
                "supporting resource",
            }:
                errors.append(f"Manifest purpose is missing or generic: {path}")
            if not (root / path).is_file():
                errors.append(f"Manifest lists a missing file: {path}")

    actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p.suffix != ".pyc" and "__pycache__" not in p.parts}
    if declared != actual:
        missing = sorted(actual - declared)
        extra = sorted(declared - actual)
        if missing:
            errors.append("Manifest omits: " + ", ".join(missing))
        if extra:
            errors.append("Manifest has non-package entries: " + ", ".join(extra))
    total = re.search(r"(?m)^Total files:\s*(\d+)\s*$", manifest)
    if not total or int(total.group(1)) != len(actual):
        errors.append(f"Manifest total must equal {len(actual)} files.")

    # Check cross-file version consistency across SKILL.md, README.md, and MANIFEST.md.
    skill_ver = re.search(r"(?m)^#\s+Novel Writing Framework\s*\(v([^)]+)\)", skill)
    readme_ver = re.search(r"(?m)^#\s+Novel Writing Skill,\s*Version\s+(\S+)", readme)
    manifest_ver = re.search(r"(?m)^Version\s+(\d+\.\d+\.\d+)\.", manifest)
    versions = {
        "SKILL.md": skill_ver.group(1) if skill_ver else None,
        "README.md": readme_ver.group(1) if readme_ver else None,
        "MANIFEST.md": manifest_ver.group(1) if manifest_ver else None,
    }
    if any(v is None for v in versions.values()) or len(set(versions.values())) != 1:
        errors.append(f"Version mismatch across core docs: {versions}")

    section_numbers = {
        int(m.group(1)) for m in re.finditer(r"(?m)^##\s+(\d+)\.", skill)
    }
    for doc in root.rglob("*.md"):
        if doc.name == "CHANGELOG.md":  # Historical section numbers are intentional.
            continue
        text = doc.read_text(encoding="utf-8")
        for m in re.finditer(r"SKILL\.md section\s+(\d+)", text, re.I):
            n = int(m.group(1))
            if n not in section_numbers:
                errors.append(f"Stale section reference in {doc.relative_to(root)}: section {n}")
        for m in re.finditer(r"`((?:references|modules|templates|scripts|evals)/[^`\s*]+)`", text):
            target = m.group(1)
            if not (root / target).exists():
                errors.append(f"{doc.relative_to(root)} references missing path: {target}")

    # Check ## Contents TOC consistency in references/*.md.
    for doc in (root / "references").glob("*.md"):
        text = doc.read_text(encoding="utf-8")
        toc = re.search(r"(?ms)^## Contents\s*\n(.*?)(?=^## |\Z)", text)
        if not toc:
            continue
        toc_items = {
            int(m.group(1))
            for m in re.finditer(r"(?m)^(\d+)\.\s+(.+)$", toc.group(1))
        }
        headings = {
            int(m.group(1))
            for m in re.finditer(r"(?m)^##\s+(\d+)\.\s+(.+)$", text)
        }
        if toc_items and headings and toc_items != headings:
            errors.append(
                f"TOC section numbers in {doc.relative_to(root)} do not match headings: "
                f"TOC={sorted(toc_items)} vs headings={sorted(headings)}"
            )

    return errors


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors = validate(root)
    if errors:
        for error in errors:
            print("FAIL:", error)
        print(f"Package validation failed with {len(errors)} error(s).")
        return 1
    print(f"Package validation passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
