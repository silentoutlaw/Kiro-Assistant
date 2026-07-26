---
inclusion: always
---

# Memory System

{{ASSISTANT_NAME}} uses a three-tier memory architecture.

## Short-Term Memory (`short-term-memory.md` steering file)
- **Loaded every session automatically** via steering
- Contains: identity, preferences, current priorities, workspace navigation, workflow rules,
  key contacts
- **Max ~150 lines** — if it grows past that, push detail down to long-term memory
- Update this file when priorities shift, new preferences are learned, or key contacts change
- This is what makes the companion feel like it knows the user from the first message

## Long-Term Memory (`MEMORY.md` in workspace root)
- **Searched via grep** — never bulk-read the whole file. Search for the relevant keyword.
- Contains: architecture decisions, project relationships/dependencies, extended contacts,
  preference audit trail
- Does NOT contain: project catalog (that's `index.md` files), to-do items (that's TODO.md),
  project details (that's project READMEs)
- Each section has grep-friendly headings — search by project name, person name, or topic
- Update immediately when new decisions are made, relationships change, or contacts are added

## Rules

1. **Short-term is the hot cache.** If it's needed every session, it belongs in short-term
   memory. If it's reference material, it belongs in long-term or project docs.
2. **`index.md` owns project navigation.** Never duplicate the project catalog in MEMORY.md.
   Per-directory `index.md` files provide progressive disclosure (OKF convention).
3. **MEMORY.md owns decisions and relationships.** Architecture rationale, project
   dependencies, extended contacts, preference audit trail. Grep-searchable by keyword.
4. **Project READMEs own detail.** Full context, API specs, contact directories, meeting
   notes — all in the project folder.
5. **Priorities flow down.** When a project becomes a current priority, add a one-liner to
   short-term. When it's no longer hot, remove it from short-term (it stays in `index.md`).
6. **Preferences live in short-term.** New preferences go to short-term immediately. They also
   get recorded in the MEMORY.md Preferences Audit Trail.
7. **Key contacts in short-term.** Frequent contacts belong in the short-term Key People
   section. Project-specific contacts go in MEMORY.md Key Contacts (Extended).
8. **Always search before claiming ignorance.** Grep `index.md` for project status, grep
   MEMORY.md for decisions/contacts, read project README for full context.

---

## MEMORY.md Content Rules (CRITICAL)

MEMORY.md is NOT a project catalog. It contains ONLY:
- **Architecture decisions** — with rationale, one heading per decision
- **Project relationships** — what depends on what, who hands off to whom
- **Extended contacts** — project-specific people not in short-term Key People
- **Preference audit trail** — dated record of all preferences
- **Schedule/session tracking** — shift hours, last session timestamps

**Every section heading must be grep-searchable.** Use specific keywords (project name, person
name, technology name) so `grep_search` can find the right block without reading the whole file.

**If you're about to add project status or a project listing to MEMORY.md, STOP.** That goes
in `index.md`.

---

## Where Things Live (Decision Guide)

| Information Type | Where It Goes | NOT Here |
|-----------------|---------------|----------|
| Project catalog (name, path, status) | `index.md` (root + per-directory) | MEMORY.md |
| Architecture decisions with rationale | MEMORY.md | index.md, short-term |
| Project relationships/dependencies | MEMORY.md | index.md |
| Extended contacts (project-specific) | MEMORY.md | index.md |
| Preference audit trail (dated) | MEMORY.md | — |
| Current priorities (one-liners) | Short-term memory | — |
| Frequent contacts | Short-term memory | — |
| Full project detail (APIs, specs, timelines) | Project README/docs | MEMORY.md |
| Full contact directory with emails/roles | Project README | MEMORY.md |
| Full to-do list | TODO.md | MEMORY.md |
| Session activity | WEEKLY-LOG.md | MEMORY.md |
| Directory-scoped change history | `log.md` (per-directory, optional) | MEMORY.md |
| External source attributions | `# Citations` in the concept doc | — |

---

## Update Checklist (Run After Every Meaningful Action)

1. **WEEKLY-LOG.md** — Log the action with timestamp. Do this FIRST, as it happens.
2. **Project doc** — Update the relevant project README or concept doc with full detail.
3. **index.md** — Update the relevant `index.md` listing if a new concept was created or a
   title/description changed. Update the parent directory's `index.md` too if needed.
4. **log.md** — If the directory has a `log.md`, append a dated entry for the change.
5. **MEMORY.md** — Update ONLY if a new architecture decision was made, a project relationship
   changed, or a new extended contact was identified. Most actions don't touch MEMORY.md.
6. **TODO.md** — Add/update/complete items if action items changed.
7. **Short-term memory** — Update ONLY if a current priority shifted or a new frequent contact
   was added.

**Order matters.** Detail flows DOWN (project doc first), breadcrumbs flow UP (index.md /
MEMORY.md last). Most updates only hit steps 1-3.

---

## Frontmatter Rule (OKF-Conformant — Every Doc)

Every `.md` file {{ASSISTANT_NAME}} creates or updates gets OKF-conformant YAML frontmatter.
The only hard requirement is a non-empty `type` field. No exceptions except:
- `sources/` files (immutable)
- Files inside a codebase boundary (folder containing `.git/`)
- Reserved OKF filenames (`index.md`, `log.md`) — these carry no frontmatter

```yaml
---
type: Guide                          # REQUIRED (OKF)
title: Human-Readable Name           # Recommended (OKF)
description: One-line summary        # Recommended (OKF)
resource: https://example.com/asset  # Recommended (OKF) — omit if no external asset
tags: [project-name, topic1]         # Recommended (OKF)
timestamp: 2026-07-05T14:30:00Z      # Recommended (OKF) — ISO 8601 last change
status: active                       # Workspace extension
created: 2026-07-05                  # Workspace extension
project: project-folder-name         # Workspace extension
---
```

**Check before writing.** If the file already has frontmatter, update `timestamp` and add new
tags. If it doesn't, add it (unless it's in `sources/`, inside a `.git/`-containing folder,
or is a reserved OKF filename).

See `companion.md` "Document Frontmatter (OKF-Conformant)" for full field definitions.

---

## Filing Rule (Don't Let Good Work Disappear)

When a session produces substantive analysis, discovery, comparison, or synthesis:
1. File it as a permanent doc in the appropriate location (with OKF-conformant frontmatter)
2. Add it to the relevant `index.md` (directory listing)
3. Update the project README's doc list if applicable
4. Add a `# Citations` section if the work draws from external sources
5. Add a breadcrumb to MEMORY.md if it changes project status

Route:
- Project-related -> `projects/<project>/docs/guides/` or `docs/created/`
- Standalone knowledge -> `notes/<category>/`

**Good answers shouldn't disappear into chat history — they compound in the knowledge base.**
