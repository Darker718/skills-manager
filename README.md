# Skills Manager

A Claude Code skill for managing, analyzing, and querying the skills installed in your project.

[English](./README.md) | [简体中文](./README-zh.md)

## Overview

This skill provides utilities for exploring and understanding the skills available in `.claude/skills/`. It can:

- List all installed skills with metadata
- Analyze individual skill structure and capabilities
- Compare two skills side-by-side
- Find the best skill for a given task
- Identify capability gaps in your skill set

## Installation

This skill is typically installed as part of the Claude Code setup. Place it in your project's `.claude/skills/` directory.

## Quick Reference

| Task | Command |
|------|---------|
| List all skills | `python scripts/list_skills.py` |
| Analyze one skill | `python scripts/analyze_skill.py <skill-name>` |
| Compare two skills | `python scripts/compare_skills.py <skill-a> <skill-b>` |
| Find skill for task | `python scripts/find_skill.py "<task description>"` |
| Show skill gaps | `python scripts/gap_analysis.py` |

## Usage Examples

### List All Skills

```bash
python scripts/list_skills.py
```

Output:
```
| Skill          | Description                              | Files | Scripts |
|----------------|------------------------------------------|-------|---------|
| docx           | Word document creation and editing       |   15  |    8    |
| pdf            | PDF processing and extraction            |    8  |    5    |
| pptx           | PowerPoint creation and editing          |   12  |    6    |
| skill-creator  | Create and improve Claude Code skills    |   18  |   10    |
| thesis-writer  | Academic thesis writing assistance       |    5  |    3    |
```

### Find the Right Skill

```bash
python scripts/find_skill.py "I want to create a Word document with a table of contents"
```

Returns:
- Best matching skill with confidence score
- Why it fits the task
- Any limitations or notes

### Gap Analysis

```bash
python scripts/gap_analysis.py
```

Scans all skills and identifies:
- Capability gaps (nothing handles X)
- Overlaps (multiple skills handle the same thing)
- Recommendations for new skills

## Skill Structure

Skills follow a standard layout:

```
skill-name/
├── SKILL.md              # Required: YAML frontmatter + instructions
├── LICENSE.txt           # Optional
├── scripts/              # Optional: executable helpers
├── references/           # Optional: detailed docs
├── agents/               # Optional: sub-agent definitions
└── assets/               # Optional: images, templates
```

### SKILL.md Frontmatter

```yaml
---
name: skill-name           # Unique identifier
description: When to use   # Primary trigger mechanism
license: License type      # Optional
---
```

## Dependencies

- Python 3.6+
- Standard library only (os, json, re, glob)
- No external packages required

## License

See LICENSE.txt for terms. If no LICENSE.txt exists, this skill is Proprietary.

## Related

- [Skill Creator](../skill-creator/) - Create and improve Claude Code skills
- [Skill Schema Reference](./references/skill_schema.md) - Skill structure specification