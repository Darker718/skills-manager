---
name: skills-manager
description: Use this skill to manage, analyze, and query the Claude Code skills installed in this project. This includes listing all available skills, analyzing individual skills for their capabilities and quality, comparing two skills side-by-side, finding the best skill for a given user task, and identifying gaps in the current skill set. Trigger whenever the user asks about "what skills exist", "which skill should I use for X", "analyze skill X", "compare skills X and Y", or similar queries about the skills infrastructure.
license: Proprietary. LICENSE.txt has complete terms
---

# Skills Manager

Manage and analyze Claude Code skills in this project.

## Overview

This skill provides utilities for exploring and understanding the skills available in `.claude/skills/`. It can list all skills, analyze their content and structure, compare capabilities, and recommend the best skill for a given task.

## Quick Reference

| Task | Command |
|------|---------|
| List all skills | `python scripts/list_skills.py` |
| Analyze one skill | `python scripts/analyze_skill.py <skill-name>` |
| Compare two skills | `python scripts/compare_skills.py <skill-a> <skill-b>` |
| Find skill for task | `python scripts/find_skill.py "<task description>"` |
| Show skill gaps | `python scripts/gap_analysis.py` |

## List All Skills

```bash
python scripts/list_skills.py
```

Output: A table showing each skill's name, description, file count, and last modified date.

## Analyze a Skill

```bash
python scripts/analyze_skill.py <skill-name>
```

Performs a deep analysis of one skill:
- **Metadata**: name, description, license from frontmatter
- **Structure**: files, directories, scripts, references
- **Coverage**: what the skill claims to handle
- **Quality indicators**: has scripts? has references? has agents?
- **Triggers**: keywords that should activate this skill

## Compare Two Skills

```bash
python scripts/compare_skills.py <skill-a> <skill-b>
```

Side-by-side comparison showing:
- Overlapping capabilities
- Unique features of each
- Complementary areas
- Recommendation for different use cases

## Find Skill for Task

```bash
python scripts/find_skill.py "<user task description>"
```

Given a natural language description of what the user wants to do, returns:
1. The best matching skill(s)
2. Why each is a good fit
3. How well it matches (confidence score)
4. Any limitations or notes

## Gap Analysis

```bash
python scripts/gap_analysis.py
```

Scans all skills and identifies:
- Capability gaps (nothing handles X)
- Overlaps (multiple skills handle the same thing)
- Recommendations for new skills to create

---

## Skill Structure Reference

Skills follow this standard layout:

```
skill-name/
├── SKILL.md              # Required: YAML frontmatter + instructions
├── LICENSE.txt           # Optional
├── scripts/             # Optional: executable helpers
├── references/          # Optional: detailed docs
├── agents/              # Optional: sub-agent definitions
└── assets/              # Optional: images, templates
```

### SKILL.md Frontmatter Schema

```yaml
---
name: skill-name           # Unique identifier
description: When to use   # Primary trigger mechanism
license: License type      # Optional
---
```

### Triggering Notes

Skills are invoked when Claude's LLM decides the description matches a user's query. To find relevant skills:

1. Read all SKILL.md files in `.claude/skills/`
2. Parse the `description` field from frontmatter
3. Match against user query keywords
4. Consider additional context (file types involved, tools needed)

---

## Examples

### Example 1: Listing Skills

```bash
$ python scripts/list_skills.py

| Skill          | Description                              | Files | Scripts |
|----------------|------------------------------------------|-------|---------|
| docx           | Word document creation and editing       |   15  |    8    |
| pdf            | PDF processing and extraction            |    8  |    5    |
| pptx           | PowerPoint creation and editing          |   12  |    6    |
| skill-creator  | Create and improve Claude Code skills    |   18  |   10    |
| thesis-writer  | Academic thesis writing assistance       |    5  |    3    |
```

### Example 2: Finding the Right Skill

```bash
$ python scripts/find_skill.py "I want to create a Word document with a table of contents"

Best match: docx (confidence: 95%)
- Supports: Document creation, TOC, tables, headings
- Notes: Use HeadingLevel for TOC, see SKILL.md for table formatting

Runner up: skill-creator (confidence: 30%)
- Unlikely to be the primary choice for this task
```

---

## Dependencies

- Python 3.6+
- Standard library only (os, json, re, yaml, glob)
- No external packages required
