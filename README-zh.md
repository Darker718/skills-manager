# Skills Manager

Claude Code 技能管理工具，用于分析、查询和管理项目中安装的技能。

[English](./README.md) | 简体中文

## 概述

此技能提供了一套完整的工具，用于探索和理解 `.claude/skills/` 目录下的可用技能，包括：

- 列出所有已安装技能及元数据
- 分析单个技能的结构和功能
- 并排比较两个技能
- 根据任务找到最佳匹配技能
- 识别技能集中的能力缺口

## 安装

将此技能放置在你的项目 `.claude/skills/` 目录中即可使用。

## 快速参考

| 任务 | 命令 |
|------|------|
| 列出所有技能 | `python scripts/list_skills.py` |
| 分析单个技能 | `python scripts/analyze_skill.py <技能名>` |
| 比较两个技能 | `python scripts/compare_skills.py <技能A> <技能B>` |
| 根据任务查找技能 | `python scripts/find_skill.py "<任务描述>"` |
| 技能缺口分析 | `python scripts/gap_analysis.py` |

## 使用示例

### 列出所有技能

```bash
python scripts/list_skills.py
```

输出：
```
| 技能          | 描述                              | 文件数 | 脚本数 |
|----------------|------------------------------------------|-------|---------|
| docx           | Word 文档创建和编辑                   |   15  |    8    |
| pdf            | PDF 处理和提取                       |    8  |    5    |
| pptx           | PowerPoint 创建和编辑                |   12  |    6    |
| skill-creator  | 创建和改进 Claude Code 技能          |   18  |   10    |
| thesis-writer  | 学术论文写作辅助                     |    5  |    3    |
```

### 查找合适的技能

```bash
python scripts/find_skill.py "我想要创建一个带目录的 Word 文档"
```

返回：
- 最佳匹配技能及置信度分数
- 选择理由
- 局限性说明

### 技能缺口分析

```bash
python scripts/gap_analysis.py
```

扫描所有技能并识别：
- 能力缺口（没有技能处理的领域）
- 功能重叠（多个技能处理同一领域）
- 新技能建议

## 技能结构

技能遵循标准目录结构：

```
skill-name/
├── SKILL.md              # 必需：YAML frontmatter + 使用说明
├── LICENSE.txt           # 可选
├── scripts/              # 可选：可执行脚本
├── references/           # 可选：详细文档
├── agents/               # 可选：子代理定义
└── assets/               # 可选：图片、模板
```

### SKILL.md Frontmatter

```yaml
---
name: skill-name           # 唯一标识符
description: 使用场景     # 主要触发机制
license: 许可证类型       # 可选
---
```

## 依赖

- Python 3.6+
- 仅使用标准库（os, json, re, glob）
- 无需外部包

## 相关

- [Skill Creator](../skill-creator/) - 创建和改进 Claude Code 技能
- [技能结构规范](./references/skill_schema.md) - 技能结构规格说明