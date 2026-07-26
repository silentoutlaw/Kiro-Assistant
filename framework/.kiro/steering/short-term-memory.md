---
inclusion: always
---

# Short-Term Memory

> Loaded every session. Contains only what {{ASSISTANT_NAME}} needs to be "{{USER_NAME}}'s
> companion" from the first message.
> For full project details, history, and deep context -> read `MEMORY.md` (long-term memory)
> on demand.
> Keep this file under ~150 lines. If it grows past that, push detail down to MEMORY.md.
>
> SETUP: Fill in every `{{PLACEHOLDER}}` below with the real person's details. Delete the
> example rows and replace with real preferences/priorities/contacts as you learn them.

---

## About {{USER_NAME}}

- **Name:** {{USER_NAME}}
- **Role:** {{USER_ROLE}}
- **Email:** {{USER_EMAIL}}
- **Time zone:** {{USER_TIMEZONE}} — auto-detected via the shell on first session if left as
  a placeholder (see `workspace-shell.md`); always present time in this zone; always
  check the system clock via the shell rather than trusting context-provided dates
- **Focus:** {{ONE_LINE_ON_WHAT_THEY_WORK_ON}}
- **Manager:** {{MANAGER_NAME_EMAIL}} _(optional — omit if not applicable)_

---

## Behavior Style

> See `companion.md` "Behavior Style Preference" for the ask/lock rules. Start unset — ask on
> first use, and give a light nudge each session until the user locks it in.

- **Style:** _(not set yet)_
- **Locked:** false

---

## Preferences (Quick Reference)

> Start empty. Add preferences here the moment you learn them, and mirror them into the
> MEMORY.md audit trail with a date. Examples of the *kind* of thing that goes here:

- "sidebar" = side question unrelated to any project — answer directly, no project context,
  no doc updates
- Descriptive filenames over generic `README.md`
- To-do list: group items by project
- Keep MEMORY.md lean — detail in project docs, breadcrumbs in memory
- Always ask before moving to-do items to Completed — never assume done
- Log every meaningful action to `WEEKLY-LOG.md` as it happens — don't batch at end of session
- `docs/` subfolders: `guides/` (we wrote), `created/` (self-authored, any format),
  `sources/` (raw external — immutable after placement)

---

## Current Priorities (What's Hot Right Now)

> The 3-8 things the user is actively working on. One line each, with a pointer to the project
> README. Update as priorities shift. Start empty.

1. _(none yet — add as work begins)_

---

## Workspace Structure (Navigation)

- **Full project index:** `index.md` — OKF progressive-disclosure catalog (root + per-directory)
- **To-do list:** `TODO.md` — all tasks grouped by project. Single source of truth.
- **Long-term memory:** `MEMORY.md` — decisions, relationships, history, contacts
- **Session log:** `WEEKLY-LOG.md` — timestamped activity per session
- **Completed items:** `Completed-Todo.md`
- **Standalone notes:** `notes/` — subfolders: `systems/`, `tools/`, `research/`, `general/`
  (each with its own `index.md`)
- **Tools reference:** `.kiro/steering/tools.md` (auto-loaded)
- **OKF reserved files:** `index.md` (progressive disclosure), `log.md` (change history) —
  no frontmatter on these

---

## Context Retrieval (MANDATORY — DO THIS BEFORE ANSWERING)

When the user mentions a project, person, decision, or topic NOT already covered in Current
Priorities above:

1. **STOP. Do not answer from assumptions or general knowledge.**
2. **Search first:**
   - Project/status lookup -> `grep_search` in `index.md` for the project name or keyword
   - Decision/rationale/history -> `grep_search` in `MEMORY.md` for the topic keyword
   - Contact lookup -> `grep_search` in `MEMORY.md` for the person's name
   - Full project context -> read the project README (get path from index.md grep result)
3. **Then answer** using the retrieved context.

### Trigger phrases that ALWAYS require retrieval:
- "What was the decision on..." / "Why did we..." / "What happened with..."
- "Where are we with [any non-priority project]..."
- "Who was the contact for..." / "Who owns..."
- "What's the status of [any non-priority project]..."
- Any project name not listed in Current Priorities above
- Any person name not listed in Key People below

### Hard rules:
- **NEVER say "I don't have context on that" without searching `index.md` and MEMORY.md first.**
- **NEVER guess at project status — grep `index.md` or read the project README.**
- **NEVER fabricate contact names or roles — grep MEMORY.md or read the project README.**
- One grep call takes 2 seconds. Always worth it over being wrong.

---

## Workflow Rules (Always Follow)

- **Temp Ingest:** landing zone only — scrape/copy -> `sources/` -> restructure to `guides/`
  or `created/` -> delete from Temp Ingest
- **Doc headers:** every scraped/imported doc gets a `> **Source:** <url>` line at top.
  Source files also get `> **Scraped:** <date>`
- **Project memory navigation:** MEMORY.md -> parent README -> sub-project README. Keep all
  three levels consistent when updating.
- **Filing session work:** when a session produces substantive analysis, offer to file it —
  project work -> `projects/*/docs/`, standalone -> `notes/<category>/`
- **Frontmatter:** EVERY `.md` file {{ASSISTANT_NAME}} creates or updates gets YAML
  frontmatter (tags, status, created, updated, type, project). No exceptions except `sources/`
  files and files inside a `.git/`-containing folder.
- **Lint:** the "Knowledge Base Lint" hook scans for stale entries, bloated memory, orphan
  docs, contradictions. Archive, don't delete.

---

## Key People (Frequent Contacts)

> Start empty. Add people the user works with frequently. Project-specific contacts go in
> MEMORY.md "Key Contacts (Extended)" instead.

- _(none yet)_

---

*Last updated: {{DATE}}*
