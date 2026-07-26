---
inclusion: always
---

# Tools Reference

> Slim index of workspace tools. Full instructions live in each skill (`.kiro/skills/`) — Kiro
> activates them automatically when a request matches the skill's description.

## CRITICAL: Script Execution Path Rule

**NEVER use relative paths when invoking skill scripts.** Always anchor to the workspace root
variable first. See `workspace-shell.md` for OS-specific syntax (auto-detected on first
boot). Relative paths WILL FAIL on long or space-containing workspace paths.

---

## Skills (Activated On-Demand)

| Skill | Trigger Phrases | Scripts / Resources |
|-------|-----------------|---------------------|
| `email-drafter` | "draft an email", "write an email", "compose a message" | `.kiro/skills/email-drafter/scripts/` |
| `pdf-reader` | any `.pdf` file path, "read this PDF", "summarize this PDF" | `.kiro/skills/pdf-reader/scripts/` |
| `kiro-expert` | "create a skill", "edit steering", "create an agent", "hook", "SKILL.md" | (docs only) |
| `kiro-acp-expert` | "ACP", "Agent Client Protocol", "JetBrains agent", "Zed agent", "editor integration" | `.kiro/skills/kiro-acp-expert/resources/` |
| `kiro-history` | "conversation history", "chat history", "past conversations", "find that conversation" | `.kiro/skills/kiro-history/scripts/` |
| `kiro-permissions` | "AD access", "who has access", "group membership" (adapt to your AD first) | `.kiro/skills/kiro-permissions/scripts/` |

---

## Always-Available Tools (No Skill Activation Needed)

### Web Tools
- **Web Search** — search the internet for current versions, docs, current info. Prefer
  official docs over blogs. Always cite sources.
- **Web Fetch** — fetch/extract content from a specific URL.

---

## Notes

- Skills marked "adapt to your environment" (e.g. `kiro-permissions`, `email-drafter`) contain
  a `NOTE` block in their `SKILL.md` — adjust org/AD/signature specifics before relying on them.
- Add new skills under `.kiro/skills/<name>/SKILL.md` and list them here. See `kiro-expert`
  for the authoring guide.

---

*Last updated: {{DATE}}*
