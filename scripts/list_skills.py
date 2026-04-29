#!/usr/bin/env python3
"""
List all skills in .claude/skills/ with metadata.
"""

import os
import json
import re
from pathlib import Path
from datetime import datetime

SKILLS_DIR = Path(__file__).parent.parent.parent


def extract_frontmatter(content):
    """Extract YAML frontmatter from SKILL.md content."""
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return {}
    frontmatter = {}
    for line in match.group(1).split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            frontmatter[key.strip()] = value.strip().strip('"').strip("'")
    return frontmatter


def get_skill_info(skill_path):
    """Get metadata about a single skill."""
    skill_name = skill_path.name
    skill_md = skill_path / "SKILL.md"
    license_file = skill_path / "LICENSE.txt"

    # Defaults
    info = {
        "name": skill_name,
        "description": "",
        "license": None,
        "files": 0,
        "scripts": 0,
        "references": 0,
        "agents": 0,
        "last_modified": None,
    }

    # Read SKILL.md
    if skill_md.exists():
        content = skill_md.read_text(encoding="utf-8")
        fm = extract_frontmatter(content)
        info["description"] = fm.get("description", "")
        info["license"] = fm.get("license")
        info["last_modified"] = datetime.fromtimestamp(
            skill_md.stat().st_mtime
        ).strftime("%Y-%m-%d %H:%M")

    # Count files
    for root, dirs, files in os.walk(skill_path):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f.startswith("."):
                continue
            info["files"] += 1
            full_path = Path(root) / f
            rel_path = full_path.relative_to(skill_path)
            if rel_path.parts[0] == "scripts":
                info["scripts"] += 1
            elif rel_path.parts[0] == "references":
                info["references"] += 1
            elif rel_path.parts[0] == "agents":
                info["agents"] += 1

    return info


def list_skills():
    """List all skills and print as table."""
    if not SKILLS_DIR.exists():
        print("No .claude/skills/ directory found.")
        return

    skills = []
    for item in sorted(SKILLS_DIR.iterdir()):
        if item.is_dir() and not item.name.startswith("."):
            info = get_skill_info(item)
            skills.append(info)

    # Print as markdown table
    print()
    print(
        "| Skill".ljust(18)
        + "| Description".ljust(45)
        + "| Files | Scripts | Refs | Agents |"
    )
    print("|" + "-" * 18 + "|" + "-" * 45 + "|-------|---------|------|--------|")
    for s in skills:
        desc = s["description"][:42] + "..." if len(s["description"]) > 45 else s["description"]
        print(
            f"| {s['name']}".ljust(18)
            + f"| {desc}".ljust(45)
            + f"| {s['files']:5} | {s['scripts']:7} | {s['references']:4} | {s['agents']:6} |"
        )
    print()
    print(f"Total: {len(skills)} skill(s)")


if __name__ == "__main__":
    list_skills()
