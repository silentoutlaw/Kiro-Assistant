# {{USER_NAME}}'s Workspace

This is a personal companion + knowledge-base workspace powered by Kiro and the companion
persona **{{ASSISTANT_NAME}}**. The knowledge base follows the
[Open Knowledge Format (OKF) v0.1](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)
— a vendor-neutral, human- and agent-readable standard for representing knowledge as markdown
files with YAML frontmatter.

## How It Works

- **{{ASSISTANT_NAME}}** (`.kiro/steering/companion.md`) is the always-on persona and rulebook:
  memory management, session logging, filing, frontmatter, project structure, to-dos, and lint.
- **Memory is three-tier:**
  1. `.kiro/steering/short-term-memory.md` — always-loaded hot cache (identity, preferences,
     current priorities, key people)
  2. `index.md` + `MEMORY.md` — searchable indexes (project catalog + decisions/relationships)
  3. Project READMEs — full detail
- **OKF conformance:** every concept doc carries YAML frontmatter with a required `type` field
  plus recommended `title`, `description`, `resource`, `tags`, `timestamp`. Cross-links use
  bundle-relative markdown links. Per-directory `index.md` files enable progressive disclosure.
  Optional `log.md` files capture per-directory change history.
- **Skills** (`.kiro/skills/`) add capabilities on demand (email drafts, PDF -> Markdown,
  Kiro expertise, ACP, history extraction, AD checks).
- **Hooks** (`.kiro/hooks/`) automate memory checks and knowledge-base lint (including OKF
  conformance checks).

## Key Files

| File | Purpose |
|------|---------|
| `index.md` | Root progressive-disclosure catalog (OKF reserved filename) |
| `MEMORY.md` | Long-term memory — decisions, relationships, preference audit trail |
| `TODO.md` | To-do list, grouped by project (single source of truth) |
| `WEEKLY-LOG.md` | Timestamped session activity |
| `Completed-Todo.md` | Archive of completed to-do items |
| `.kiro/steering/` | Persona + memory system + project structure + tools index |
| `.kiro/skills/` | On-demand capabilities |

## Structure

```
index.md      # root OKF index — workspace catalog
projects/     # one folder per project (each with index.md)
notes/        # standalone knowledge, by category (each with index.md)
Temp Ingest/  # landing zone for scraped/copied content before filing
.kiro/        # steering, skills, agents, hooks
```

## OKF Conventions (Quick Reference)

- **Every concept doc** gets frontmatter with at minimum `type:` (required by OKF)
- **`index.md`** = reserved filename for directory listings (no frontmatter)
- **`log.md`** = reserved filename for change history (no frontmatter)
- **Cross-links** use bundle-relative paths: `[title](/path/to/concept.md)`
- **`# Citations`** section at bottom of a doc lists external sources

## First-Run Checklist

1. Replace all `{{PLACEHOLDER}}` tokens across `.kiro/steering/` and root files.
2. Fill in `short-term-memory.md` with real identity, preferences, and priorities.
3. Set `{{WORKSPACE_ROOT}}` in the steering/tools files to this workspace's absolute path.
4. Adapt the `email-drafter` and `kiro-permissions` skills to your environment.
5. Rename `.env.example` to `.env` and populate what you use.
6. Start a session — {{ASSISTANT_NAME}} greets, auto-detects your OS/shell (see
   `workspace-shell.md`), loads memory automatically, and asks how you want it to talk to
   you (friendly, direct, formal, etc.). That style keeps getting asked about lightly each
   session until you tell it to lock it in.
