#!/usr/bin/env python3
"""
Analyze skills directory and identify gaps and overlaps.
"""

import re
from pathlib import Path
from collections import defaultdict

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


def gap_analysis():
    """Analyze skills for gaps and overlaps."""
    skills = []
    keyword_to_skills = defaultdict(list)

    for skill_path in sorted(SKILLS_DIR.iterdir()):
        if not skill_path.is_dir() or skill_path.name.startswith("."):
            continue
        skill_md = skill_path / "SKILL.md"
        if not skill_md.exists():
            continue

        content = skill_md.read_text(encoding="utf-8")
        fm = extract_frontmatter(content)
        desc = fm.get("description", "")
        keywords = get_keywords(desc)

        skills.append({
            "name": skill_path.name,
            "description": desc,
            "keywords": keywords,
        })

        for kw in keywords:
            keyword_to_skills[kw].append(skill_path.name)

    print()
    print(f"=== Skills Gap Analysis ({len(skills)} skills) ===")
    print()

    # Find overlaps (keywords used by multiple skills)
    overlaps = {kw: skills_list for kw, skills_list in keyword_to_skills.items() if len(skills_list) > 1}
    if overlaps:
        print("--- Overlaps (keywords handled by multiple skills) ---")
        for kw, skill_list in sorted(overlaps.items(), key=lambda x: len(x[1]), reverse=True)[:10]:
            print(f"  '{kw}': {', '.join(skill_list)}")
        print()

    # Find keywords used by only one skill (unique capabilities)
    unique_keywords = {kw: skills_list for kw, skills_list in keyword_to_skills.items() if len(skills_list) == 1}
    if unique_keywords:
        print(f"--- Unique Capabilities ({len(unique_keywords)} unique keywords) ---")
        for kw, skill_list in list(sorted(unique_keywords.items(), key=lambda x: x[0])[:15]):
            print(f"  '{kw}': {skill_list[0]}")
        print()

    # Identify potential gaps (common computing tasks not covered)
    common_tasks = ["spreadsheet", "excel", "csv", "data", "database", "api", "web", "html", "css", "json", "xml", "email", "image", "video", "audio", "compress", "encrypt", "code", "programming", "debug", "test"]
    gaps = [task for task in common_tasks if task not in keyword_to_skills]
    if gaps:
        print(f"--- Potential Gaps ({len(gaps)} common tasks not covered) ---")
        for g in gaps[:10]:
            print(f"  - {g}")
        print()

    # Skills that may need improvement (few keywords)
    print("--- Skills with Limited Triggers ---")
    for s in sorted(skills, key=lambda x: len(x["keywords"])):
        if len(s["keywords"]) < 5:
            print(f"  {s['name']}: only {len(s['keywords'])} keywords - consider expanding description")
    print()


if __name__ == "__main__":
    gap_analysis()
