#!/usr/bin/env python3
"""
Compare two skills side-by-side.
"""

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


def get_keywords(text):
    """Extract meaningful keywords from text."""
    stopwords = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by", "is", "are", "this", "that", "when", "what", "how", "from", "as", "or", "it", "if", "be", "will", "can", "has", "have", "had", "was", "were", "not", "all", "each", "any", "use", "using"}
    words = re.findall(r'\b\w+\b', text.lower())
    return set(w for w in words if w not in stopwords and len(w) > 2)


def compare_skills(skill_a, skill_b):
    """Compare two skills."""
    path_a = SKILLS_DIR / skill_a
    path_b = SKILLS_DIR / skill_b

    for name, path in [(skill_a, path_a), (skill_b, path_b)]:
        if not path.exists():
            print(f"Skill '{name}' not found.")
            available = [p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith('.')]
            print(f"Available: {', '.join(sorted(available))}")
            return

    md_a = (path_a / "SKILL.md").read_text(encoding="utf-8")
    md_b = (path_b / "SKILL.md").read_text(encoding="utf-8")

    fm_a = extract_frontmatter(md_a)
    fm_b = extract_frontmatter(md_b)

    desc_a = fm_a.get("description", "")
    desc_b = fm_b.get("description", "")

    keywords_a = get_keywords(desc_a)
    keywords_b = get_keywords(desc_b)

    overlap = keywords_a & keywords_b
    unique_a = keywords_a - keywords_b
    unique_b = keywords_b - keywords_a

    print()
    print(f"=== Comparison: {skill_a} vs {skill_b} ===")
    print()

    print(f"{'Feature':<20} | {skill_a:<20} | {skill_b:<20}")
    print("-" * 65)
    print(f"{'Description':<20} | {desc_a[:18]+'...':<20} | {desc_b[:18]+'...':<20}")
    print(f"{'Overlap keywords':<20} | {len(overlap):<20} | {len(overlap):<20}")
    print(f"{'Unique keywords':<20} | {len(unique_a):<20} | {len(unique_b):<20}")

    print()
    print("--- Shared Capabilities ---")
    if overlap:
        print(", ".join(sorted(overlap)[:15]))
    else:
        print("None")
    print()

    print(f"--- Unique to {skill_a} ---")
    if unique_a:
        print(", ".join(sorted(unique_a)[:10]))
    else:
        print("None")
    print()

    print(f"--- Unique to {skill_b} ---")
    if unique_b:
        print(", ".join(sorted(unique_b)[:10]))
    else:
        print("None")
    print()

    print("--- Recommendation ---")
    if len(unique_a) > len(unique_b):
        print(f"{skill_a} has more specialized capabilities for niche use cases.")
    elif len(unique_b) > len(unique_a):
        print(f"{skill_b} has more specialized capabilities for niche use cases.")
    else:
        print("Both skills offer similar coverage.")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python compare_skills.py <skill-a> <skill-b>")
        sys.exit(1)
    compare_skills(sys.argv[1], sys.argv[2])
