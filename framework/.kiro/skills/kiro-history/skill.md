---
name: kiro-history
description: Extract and search Kiro conversation history from local storage — converts raw JSON execution records into clean, readable markdown transcripts. Use when the user says 'conversation history', 'chat history', 'past conversations', 'export history', 'what did we talk about', 'find that conversation', or 'search history for'.
metadata:
  kiro.version: "1.0.0"
---

# Kiro History Extractor

Extract and search Kiro conversation history from local storage. Converts raw JSON execution records into clean, readable markdown transcripts.

## Trigger Phrases
- "conversation history", "chat history", "export history"
- "past conversations", "old conversations"
- "what did we talk about", "find that conversation"
- "search history for", "extract conversations"

## How It Works

Kiro stores all conversation history locally, at an OS-specific path:

| OS | Path |
|----|------|
| Windows | `%APPDATA%\Kiro\User\globalStorage\kiro.kiroagent\` |
| macOS | `~/Library/Application Support/Kiro/User/globalStorage/kiro.kiroagent/` |
| Linux | `~/.config/Kiro/User/globalStorage/kiro.kiroagent/` |

The script auto-detects the OS and resolves the right path — no manual configuration needed.

Each workspace has execution records grouped by `chatSessionId`. This skill:
1. Loads all execution records for the current workspace
2. Groups them into conversations by session ID
3. Extracts user messages and assistant responses (stripping tool calls and system prompts)
4. Outputs clean markdown transcripts, with timestamps in the user's local timezone

## Script

**Location:** `.kiro/skills/kiro-history/scripts/extract_conversations.py`

**Invocation (macOS/Linux):**
```bash
root="{{WORKSPACE_ROOT}}"
python "$root/.kiro/skills/kiro-history/scripts/extract_conversations.py" [options]
```

**Invocation (Windows):**
```powershell
$root = "{{WORKSPACE_ROOT}}"
python "$root\.kiro\skills\kiro-history\scripts\extract_conversations.py" [options]
```

## Options

| Flag | Description | Example |
|------|-------------|---------|
| `--list` | List conversations with dates and previews (no export) | `--list` |
| `--latest N` | Only process N most recent conversations | `--latest 10` |
| `--since DATE` | Only conversations since YYYY-MM-DD | `--since 2026-05-01` |
| `--until DATE` | Only conversations until YYYY-MM-DD | `--until 2026-05-07` |
| `--search TEXT` | Only conversations containing this text | `--search "crosswalk"` |
| `--session ID` | Extract a specific session by chatSessionId | `--session abc123...` |
| `--output DIR` | Output directory (default: `./kiro-history-export/`) | `--output ./exports` |
| `--include-tools` | Include tool/command call details in output | |
| `--include-writes` | Include file write operations in output | |

## Common Usage Patterns

> Examples use the `python "$root/..."` (macOS/Linux) form. On Windows, use `$root = "..."`
> and backslashes — see Invocation above.

### List recent conversations
```bash
python "$root/.kiro/skills/kiro-history/scripts/extract_conversations.py" --list --latest 20
```

### Export today's conversations
```bash
python "$root/.kiro/skills/kiro-history/scripts/extract_conversations.py" --since 2026-05-08 --output "./exports/today"
```

### Search for a topic across all history
```bash
python "$root/.kiro/skills/kiro-history/scripts/extract_conversations.py" --search "crosswalk" --list
```

### Export a specific conversation with full detail
```bash
python "$root/.kiro/skills/kiro-history/scripts/extract_conversations.py" --session "abc-123-..." --include-tools --include-writes
```

## Output Format

Each conversation exports as a markdown file named `{date}_{preview}.md`:

```markdown
# Conversation — 2026-05-08 16:22:32 ET

**Session ID:** `d3d69d0a-...`
**Turns:** 6
**Date:** 2026-05-08

---

## User (2026-05-08 16:22:32 ET)

what did i work on today?

## Assistant

Here's what you worked on today...
```

## Notes

- The script auto-detects the OS (Windows/macOS/Linux) to find Kiro's storage path
- The script auto-detects the workspace with the most history (usually this one)
- Conversations are identified by `chatSessionId` — multiple turns in one chat session = one conversation
- Assistant responses come from `actions[].output.message` where `actionType == "say"`
- Tool calls and file writes are omitted by default for readability
- All timestamps are converted to the local system timezone (or `--timezone` if specified)
