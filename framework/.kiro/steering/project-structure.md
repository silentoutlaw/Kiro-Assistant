---
inclusion: auto
name: project-structure
description: Project folder skeleton and filing conventions — knowledge vs codebase project types, where sources/guides/created/scripts/data go, the project index.md standard, codebase boundary rules, and when to create a project folder. Use when creating a new project, organizing or restructuring project files, or filing new docs.
---

# Project Structure Standard

> Consistent skeleton for all workspace projects. Keeps things findable when revisiting after
> weeks.

---

## Two Project Types

### Type 1: Knowledge Projects (default)

Research, analysis, automation scripts, API discovery, process documentation. These follow all
workspace rules (frontmatter, source immutability, lint checks).

```
projects/<name>/
├── README.md              # Landing page — purpose, status, contacts, doc inventory, next actions
├── docs/
│   ├── sources/           # Immutable raw inputs (scraped, pasted, downloaded)
│   ├── guides/            # Reference docs we wrote (how-tos, API refs, methodology)
│   └── created/           # Self-authored deliverables (analyses, reports, publish-ready docs)
├── scripts/               # Automation (Python, PowerShell)
├── data/                  # Outputs, exports, DBs (large files gitignored)
└── timeline-next-steps.md # (optional) For long-running approval/access projects
```

### Type 2: Codebase Projects

Contain a shared/distributable codebase tied to git. The inner codebase lives in a subfolder
(`repo/`, `codebase/`, `template/`, or the git repo name) and follows its own conventions.

```
projects/<name>/
├── README.md              # Your project-level README (workspace rules apply here)
├── docs/                  # (optional) Your notes, meeting docs, planning — workspace rules apply
└── <codebase-folder>/     # Inner codebase — has its own .git, .kiro, README, etc.
    ├── .git/
    ├── README.md          # The repo's README (NOT workspace-managed)
    └── ...                # Repo contents — no frontmatter, no workspace conventions
```

---

## Codebase Boundary Rules

When a project contains an inner codebase (identifiable by `.git/` folder):

1. **No frontmatter tagging** inside the codebase folder — it has its own conventions
2. **No source immutability rules** — the codebase is mutable, that's the point
3. **No workspace lint** on codebase contents — lint only applies to the project-level README
   and `docs/`
4. **The project-level README** (outside the codebase folder) still follows workspace rules —
   frontmatter, doc inventory, status tracking
5. **`index.md`** tracks the project at the top level only — doesn't catalog individual files
   inside the codebase

**How to detect:** If a folder contains `.git/`, treat everything inside it as a foreign
codebase. Workspace rules stop at that boundary.

---

## README Standard (Knowledge Projects)

Every knowledge project README follows this outline:

```markdown
---
type: Readme
title: Project Name
description: One-line summary of what this project is.
tags: [project-name, topic1, topic2]
timestamp: YYYY-MM-DDTHH:MM:SSZ
status: active | complete | archived | draft | blocked
created: YYYY-MM-DD
project: project-folder-name
---

# Project Name

## Purpose
(2-3 sentences — what this project is and why it exists)

## Status
(One line — current state, what's blocking, what's next)

## Architecture / How It Works
(If applicable — system diagrams, data flow, key decisions)

## Contacts
| Person | Role | Context |
|--------|------|---------|
| Name | Title | Why they matter |

## Doc Inventory
| File | Location | Purpose | Status |
|------|----------|---------|--------|
| filename.md | docs/guides/ | What it is | Active/Complete/Draft |

## Scripts
| File | Purpose |
|------|---------|
| script.py | What it does |

## Next Actions
1. First thing
2. Second thing
```

### Doc Inventory Rules

- **Every file** in `docs/` (and subfolders) gets a row in the inventory table
- **Update the table** when adding a new file — don't let it drift
- **Lint check:** files on disk that aren't in the inventory = orphan docs
- **Location column** uses the subfolder path: `docs/sources/`, `docs/guides/`, `docs/created/`
- **Status column** matches frontmatter status: Active, Complete, Draft, Archived, Source

### Sections Are Optional

Not every project needs every section. Small projects might just have Purpose + Status + Doc
Inventory + Next Actions. The outline is a menu, not a mandate. But Doc Inventory is always
required if the project has any docs.

---

## Issue Tracker Linking (Optional)

If the team uses an issue tracker (Jira, GitHub Issues, Linear, etc.), record the relevant
ticket/epic the project maps to in a **Relevant Issues** section in the README. This is the
lookup table for logging work time and tracking status.

- Format: a table with issue key, type, summary, and what it's used for.
- Log work on the most specific item (Sub-task > Task > Story > Epic). Never log on an Epic.
- Cross-reference `WEEKLY-LOG.md` for what was actually done when logging time.

---

## When to Create a Project Folder

Create `projects/<name>/` with a README when:
- A topic has more than one doc or artifact
- Work will span multiple sessions
- There are external contacts, approvals, or dependencies to track
- The topic is complex enough to need its own context restoration

**Don't create a project for:**
- A single standalone note -> goes in `notes/<category>/`
- A quick answer or sidebar -> stays in chat history
- A one-off script with no docs -> goes in a workspace-root `scripts/` folder or the relevant
  project

---

## Filing New Files

| File type | Where it goes |
|-----------|---------------|
| Raw scraped/pasted/downloaded content | `docs/sources/` (immutable after placement) |
| Reference doc, how-to, API guide we wrote | `docs/guides/` |
| Self-authored deliverable (analysis, report, publish-ready doc) | `docs/created/` |
| Automation script | `scripts/` |
| Data output, export, database | `data/` |
| Sub-agent prompt, orchestration doc | Project root (alongside README) |
| Timeline/status tracker | Project root as `timeline-next-steps.md` |

**After filing:** Add a row to the README's Doc Inventory table. Update `index.md` if it's a
significant new doc.

---

## Restructuring Existing Projects

1. Move files to the correct location per the table above
2. Update the README's Doc Inventory with new paths
3. Don't break any existing references (grep for the old filename first)
4. Log the restructure in WEEKLY-LOG.md

**Don't restructure `sources/` files** — they're immutable.
