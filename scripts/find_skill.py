#!/usr/bin/env python3
"""
Find the best skill for a given task description.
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
    stopwords = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by", "is", "are", "this", "that", "when", "what", "how", "from", "as", "or", "it", "if", "be", "will", "can", "has", "have", "had", "was", "were", "not", "all", "each", "any", "use", "using", "i", "want", "need", "my", "me", "some", "do", "so", "just", "like", "get", "make", "create", "read", "write", "edit", "modify", "add", "remove", "extract", "convert", "generate", "build"}
    words = re.findall(r'\b\w+\b', text.lower())
    return set(w for w in words if w not in stopwords and len(w) > 2)


def score_match(task_keywords, skill_description):
    """Score how well task matches a skill's description."""
    skill_keywords = get_keywords(skill_description)
    if not task_keywords:
        return 0
    matches = task_keywords & skill_keywords
    return len(matches), matches


def find_skill(task_description):
    """Find the best matching skill for a task."""
    if not task_description:
        print("No task description provided.")
        return

    task_keywords = get_keywords(task_description)
    print()
    print(f"Task: {task_description}")
    print(f"Keywords: {', '.join(sorted(task_keywords))}")
    print()

    results = []
    for skill_path in sorted(SKILLS_DIR.iterdir()):
        if not skill_path.is_dir() or skill_path.name.startswith("."):
            continue
        skill_md = skill_path / "SKILL.md"
        if not skill_md.exists():
            continue

        content = skill_md.read_text(encoding="utf-8")
        fm = extract_frontmatter(content)
        desc = fm.get("description", "")

        score, matches = score_match(task_keywords, desc)
        if score > 0:
            results.append({
                "name": skill_path.name,
                "description": desc,
                "score": score,
                "matches": matches,
            })

    # Sort by score descending
    results.sort(key=lambda x: x["score"], reverse=True)

    if not results:
        print("No matching skills found.")
        return

    print(f"Found {len(results)} matching skill(s):")
    print()

    for i, r in enumerate(results, 1):
        confidence = min(95, 50 + r["score"] * 10)
        print(f"{i}. **{r['name']}** (confidence: {confidence}%)")
        print(f"   Description: {r['description'][:100]}...")
        print(f"   Matched: {', '.join(sorted(r['matches']))}")
        print()

    if results:
        print(f"Best match: **{results[0]['name']}**")
        print(f"Runner up: **{results[1]['name']}**" if len(results) > 1 else "")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python find_skill.py \"<task description>\"")
        sys.exit(1)
    find_skill(sys.argv[1])
