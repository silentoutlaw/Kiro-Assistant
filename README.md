---
type: Readme
title: Workspace Framework Template
description: Generic, reusable scaffold for a personal companion + memory keeper Kiro workspace following OKF v0.1.
tags: [framework-template, workspace-scaffold, steering, memory-system, skills, bootstrap, okf]
timestamp: {{DATE}}T00:00:00Z
status: active
created: {{DATE}}
project: zeus-framework-template
---

# Workspace Framework Template

## Purpose

A generic, reusable scaffold for standing up a "personal companion + memory keeper" Kiro
workspace. It captures the *behavior and schema* of the
framework, not the content: the steering persona, the three-tier memory system, the
project-folder standard, OKF-conformant knowledge management, a curated set of skills, an
example agent, and a couple of hooks.

The knowledge base follows the [Open Knowledge Format (OKF) v0.1](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)
— a vendor-neutral, human- and agent-readable standard for representing knowledge as markdown
files with YAML frontmatter. Drop the scaffold into a fresh workspace, fill in the
placeholders, and you have a working OKF-conformant companion for a different person or team.

## What's Included

Everything lives under `framework/`, which is a **drop-in workspace skeleton**. Copy the
*contents* of `framework/` into the root of a new, empty workspace to bootstrap it.

```
framework/
├── README.md                 # Workspace README for the new workspace
├── index.md                  # Root OKF index — progressive-disclosure catalog
├── MEMORY.md                 # Empty long-term memory (template)
├── WEEKLY-LOG.md             # Empty session log (template)
├── TODO.md                   # Empty to-do list (template)
├── Completed-Todo.md         # Empty completed archive (template)
├── .env.example              # Placeholder secrets/config
├── notes/
│   ├── index.md              # Notes category listing (OKF)
│   ├── systems/index.md      # Per-category index
│   ├── tools/index.md
│   ├── research/index.md
│   └── general/index.md
├── Temp Ingest/              # Landing zone for scraped/copied content before filing
├── projects/
│   └── index.md              # Projects listing (OKF)
└── .kiro/
    ├── steering/
    │   ├── companion.md            # The persona + operating rules + OKF conventions
    │   ├── short-term-memory.md    # Hot-cache identity/preferences/priorities (placeholders)
    │   ├── memory.md               # Three-tier memory system rules (OKF-aware)
    │   ├── project-structure.md    # Project folder schema + README standard
    │   ├── tools.md                # Slim index of the included skills
    │   ├── git-best-practices.md   # Commit/branch/security conventions
    │   ├── workspace-shell.md      # OS/shell auto-detection + cross-platform path rules
    │   └── development-standards.md# Generic secure-coding + dependency rules (manual)
    ├── skills/
    │   ├── email-drafter/          # Outlook draft builder (Windows + Outlook)
    │   ├── pdf-reader/             # PDF -> Markdown via PyMuPDF
    │   ├── kiro-expert/            # Kiro CLI ecosystem expertise
    │   ├── kiro-acp-expert/        # Agent Client Protocol / editor integration
    │   ├── kiro-history/           # Extract/search local Kiro conversation history
    │   └── kiro-permissions/       # AD group membership checks (needs adaptation)
    ├── agents/
    │   └── example-domain-expert.md# Template sub-agent to copy and specialize
    └── hooks/
        ├── knowledge-base-lint.kiro.hook   # On-demand KB health + OKF conformance scan
        └── memory-check-reminder.kiro.hook # Post-turn "should I remember this?" nudge
```

## OKF Conformance

This workspace implements OKF v0.1. Key conventions:

| OKF Concept | Implementation |
|---|---|
| Required `type` frontmatter field | Every concept doc has `type:` in frontmatter |
| Recommended fields (`title`, `description`, `resource`, `tags`, `timestamp`) | All present in workspace docs |
| `index.md` (reserved, progressive disclosure) | Per-directory catalog — root, notes/, projects/, each category |
| `log.md` (reserved, change history) | Optional per-project (global session log stays in WEEKLY-LOG.md) |
| Cross-linking via markdown links | Bundle-relative paths: `[title](/path/to/concept.md)` |
| `# Citations` section | External sources listed at bottom of concept docs |
| No frontmatter on reserved files | `index.md` and `log.md` carry no YAML block |

## What's NOT Included (on purpose)

- Any real project folders, project content, or team knowledge
- Team/company-specific steering (Jira rules, org-specific dev policy, internal API refs)
- Real contacts, credentials, or `.env` values
- Skills tied to internal systems (ticketing exports, internal APIs, org-specific tools)

## How to Bootstrap a New Workspace

1. Create a new empty folder and open it as a Kiro workspace.
2. Copy the **contents** of `framework/` into the workspace root (so `.kiro/`, `index.md`,
   etc. sit at the top level).
3. Do a find-and-replace across the copied files for the placeholders:
   - `{{ASSISTANT_NAME}}` -> the companion's name (e.g. `Athena`, `Jarvis`, `Zeus`)
   - `{{USER_NAME}}` -> the person it serves
   - `{{USER_ROLE}}`, `{{USER_EMAIL}}`, `{{USER_TIMEZONE}}`, `{{ORG_NAME}}` -> as applicable
   - `{{WORKSPACE_ROOT}}` -> the absolute path to the new workspace (used by skill scripts)
4. Fill in `.kiro/steering/short-term-memory.md` with the person's identity, preferences,
   priorities, and key contacts.
5. Review each skill's `SKILL.md` for a `NOTE: adapt for your environment` block and adjust
   (signature name, AD group names, etc.).
6. Rename `.env.example` to `.env` and populate only what you actually use.
7. Optionally rename `companion.md` to the assistant's name and update the reference in
   `README.md` / `index.md`.
8. Start a session. The companion greets, loads short-term memory, and is ready.

## Design Notes

- **Three-tier memory:** `short-term-memory.md` (always-loaded hot cache) -> `index.md`
  (per-directory progressive disclosure, OKF) + `MEMORY.md` (decisions/relationships) ->
  project READMEs (full detail). Detail flows down; breadcrumbs flow up.
- **OKF-conformant knowledge base:** all concept docs carry frontmatter with `type:` required,
  per-directory `index.md` for navigation, bundle-relative cross-links, optional `log.md` for
  change history, `# Citations` for source attribution.
- **Steering persona (`companion.md`)** is the heart: identity, memory rules, session
  logging, source immutability, filing rules, OKF frontmatter, cross-linking, project-structure
  enforcement, to-do rules, and lint behavior.
- **Behavior style** is asked for on first use (friendly, direct, formal, etc.) and locked in
  once the user confirms it — see `companion.md` "Behavior Style Preference".
- **OS/shell is auto-detected** on first session rather than assumed — see
  `workspace-shell.md`.
- **Skills are progressive-disclosure.** Only name + description load at startup; full
  instructions load when a request matches. See `kiro-expert` for the full authoring guide.
- **Hooks** are optional automation. `memory-check-reminder` fires after each turn;
  `knowledge-base-lint` (including OKF conformance) is user-triggered. Both are safe defaults.

## Next Actions

1. When cloning for a new team, follow the bootstrap steps above.
2. Keep this template in sync if the core steering/memory system evolves in the live workspace.

# Citations

[1] [Open Knowledge Format v0.1 Specification](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)
[2] [How the Open Knowledge Format can improve data sharing — Google Cloud Blog](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing)
