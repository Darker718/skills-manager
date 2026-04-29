#!/usr/bin/env python3
"""
Analyze a single skill in depth.
"""

import os
import re
import sys
from pathlib import Path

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


def extract_triggers(description):
    """Extract potential trigger keywords from description."""
    # Remove common stopwords
    stopwords = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by", "is", "are", "this", "that", "when", "what", "how"}
    words = re.findall(r'\b\w+\b', description.lower())
    triggers = [w for w in words if w not in stopwords and len(w) > 2]
    return list(set(triggers))[:10]


def analyze_skill(skill_name):
    """Perform deep analysis of a single skill."""
    skill_path = SKILLS_DIR / skill_name
    if not skill_path.exists():
        print(f"Skill '{skill_name}' not found.")
        print(f"Available skills: {', '.join(sorted([p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith('.')]))}")
        return

    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        print(f"SKILL.md not found in {skill_name}/")
        return

    content = skill_md.read_text(encoding="utf-8")
    fm = extract_frontmatter(content)

    # Count files by type
    file_counts = {"scripts": 0, "references": 0, "agents": 0, "assets": 0, "other": 0}
    script_files = []
    reference_files = []

    for root, dirs, files in os.walk(skill_path):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f.startswith("."):
                continue
            full_path = Path(root) / f
            rel_path = str(full_path.relative_to(skill_path))
            if rel_path.startswith("scripts"):
                file_counts["scripts"] += 1
                script_files.append(rel_path)
            elif rel_path.startswith("references"):
                file_counts["references"] += 1
                reference_files.append(rel_path)
            elif rel_path.startswith("agents"):
                file_counts["agents"] += 1
            elif rel_path.startswith("assets"):
                file_counts["assets"] += 1
            else:
                if f.endswith(".md"):
                    file_counts["other"] += 1

    # Get line count of SKILL.md
    lines = content.count('\n') + 1

    # Extract coverage from body (look for headers)
    headers = re.findall(r'^##?\s+(.+)', content, re.MULTILINE)

    print()
    print(f"=== Skill: {skill_name} ===")
    print()
    print(f"Description: {fm.get('description', 'N/A')}")
    print(f"License: {fm.get('license', 'Not specified')}")
    print()
    print(f"--- Structure ---")
    print(f"SKILL.md: {lines} lines")
    print(f"Files: {sum(file_counts.values())} total ({file_counts['scripts']} scripts, {file_counts['references']} refs, {file_counts['agents']} agents, {file_counts['assets']} assets)")
    print()

    if script_files:
        print("Scripts:")
        for s in sorted(script_files):
            print(f"  - {s}")
        print()

    if reference_files:
        print("References:")
        for r in sorted(reference_files):
            print(f"  - {r}")
        print()

    print(f"--- Quality Indicators ---")
    has_full = bool(fm.get("description") and file_counts["scripts"] > 0)
    has_references = file_counts["references"] > 0
    has_agents = file_counts["agents"] > 0
    print(f"Has description: {'[Y]' if fm.get('description') else '[N]'}")
    print(f"Has scripts: {'[Y]' if file_counts['scripts'] else '[N]'} ({file_counts['scripts']})")
    print(f"Has references: {'[Y]' if file_counts['references'] else '[N]'} ({file_counts['references']})")
    print(f"Has agents: {'[Y]' if file_counts['agents'] else '[N]'} ({file_counts['agents']})")
    print(f"Comprehensive: {'[Y]' if has_full and has_references else '[partial]'}")
    print()

    triggers = extract_triggers(fm.get("description", ""))
    print(f"--- Trigger Keywords ---")
    print(", ".join(triggers) if triggers else "None extracted")
    print()

    if headers:
        print(f"--- Sections ({len(headers)}) ---")
        for h in headers[:15]:
            print(f"  - {h.strip()}")
        if len(headers) > 15:
            print(f"  ... and {len(headers) - 15} more")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_skill.py <skill-name>")
        sys.exit(1)
    analyze_skill(sys.argv[1])
