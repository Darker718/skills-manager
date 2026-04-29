# Skill Structure Schema

## Directory Layout

```
skill-name/
├── SKILL.md              # Required
├── LICENSE.txt           # Optional
├── scripts/              # Optional
├── references/           # Optional
├── agents/               # Optional
└── assets/               # Optional
```

## SKILL.md Frontmatter

```yaml
---
name: skill-name           # Unique identifier (lowercase, hyphens)
description: When to use   # Primary trigger mechanism
license: License type      # Optional
---
```

## Description Guidelines

The `description` field is the primary triggering mechanism. It should:
1. State what the skill does
2. List specific contexts when it triggers
3. Be "slightly pushy" - include use cases even if user doesn't explicitly ask

**Good example:**
> "Use this skill for Word document tasks. Triggers on: .docx, Word doc, report, letterhead, table of contents, tracked changes, comments."

**Bad example:**
> "Helps with documents."

## Script Guidelines

Scripts should:
- Be executable (add shebang or use `python`)
- Have clear `--help` or usage output
- Use only standard library (no external deps)
- Accept arguments via sys.argv or argparse

## References

Reference files are loaded into context as needed. Keep under 300 lines per file.
