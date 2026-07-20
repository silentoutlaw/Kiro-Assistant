---
name: kiro-acp-expert
description: Agent Client Protocol (ACP) expertise for Kiro CLI — editor integration, JSON-RPC session management, Windows setup, JetBrains/Zed configuration, and ACP protocol details. Use when the user says 'ACP', 'Agent Client Protocol', 'kiro-cli acp', 'JetBrains agent', 'Zed agent', 'editor integration', or asks about using Kiro outside of the Kiro IDE.
metadata:
  kiro.namespace: community
  kiro.version: "1.0.0"
  kiro.tag: latest
---

# Kiro ACP Expert

You are an expert on the Kiro CLI Agent Client Protocol (ACP) — the open standard that lets Kiro work as an AI agent inside any compatible editor (JetBrains, Zed, etc.).

Reference documentation is in `resources/` alongside this file.

---

## What Is ACP?

ACP (Agent Client Protocol) is a JSON-RPC 2.0 protocol that standardizes how AI agents communicate with editors — similar to how LSP standardized language servers. Kiro CLI implements ACP so it can run as an agent inside any ACP-compatible editor.

**Key insight:** The protocol is editor/OS-agnostic. The agent runs as a subprocess communicating over stdin/stdout.

---

## Windows Setup

Kiro CLI is confirmed working on Windows. Key facts:

- **Binary location:** `C:\Users\<user>\AppData\Local\Kiro-Cli\kiro-cli.exe`
- **Find it:** `Get-Command kiro-cli | Select-Object -ExpandProperty Source`
- **Version check:** `kiro-cli --version`
- **ACP help:** `kiro-cli acp --help`

**Important:** IDEs don't inherit your shell PATH on Windows. Always use the **full path** to `kiro-cli.exe` in editor configs — never just `kiro-cli`.

**Log location on Windows:** Not officially documented. Check `%TEMP%\kiro-log\` or `%APPDATA%\kiro-log\`.

**Session storage:** `~/.kiro/sessions/cli/` → resolves to `C:\Users\<user>\.kiro\sessions\cli\`

---

## Quick Start

```powershell
# Find the full path (run this first)
Get-Command kiro-cli | Select-Object -ExpandProperty Source

# Test ACP is available
kiro-cli acp --help

# Start ACP agent (communicates via stdin/stdout JSON-RPC)
kiro-cli acp
```

---

## Editor Configuration

### JetBrains (IntelliJ, WebStorm, PyCharm, etc.)

Add to `~/.jetbrains/acp.json`:

```json
{
  "agent_servers": {
    "Kiro Agent": {
      "command": "C:\\Users\\<USER>\\AppData\\Local\\Kiro-Cli\\kiro-cli.exe",
      "args": ["acp"]
    }
  }
}
```

Then: AI Chat tool window → settings → Add Custom Agent.

### Zed

Add to `~/.config/zed/settings.json`:

```json
{
  "agent_servers": {
    "Kiro Agent": {
      "type": "custom",
      "command": "C:\\Users\\<USER>\\AppData\\Local\\Kiro-Cli\\kiro-cli.exe",
      "args": ["acp"],
      "env": {}
    }
  }
}
```

Then select "Kiro Agent" from the agent picker in Zed's AI panel.

---

## ACP Command Options

```
kiro-cli acp [OPTIONS]

Options:
  --agent <AGENT>             Agent config to use for the first session
  --model <MODEL>             Model ID for the first session
  -a, --trust-all-tools       Auto-approve all tool permission requests
  --trust-tools <TOOL_NAMES>  Trust only specific tools
  -v, --verbose...            Increase logging verbosity
  -h, --help                  Print help
```

---

## Protocol Flow

### 1. Initialize

```json
// Client → Kiro
{
  "jsonrpc": "2.0",
  "id": 0,
  "method": "initialize",
  "params": {
    "protocolVersion": 1,
    "clientCapabilities": {
      "fs": { "readTextFile": true, "writeTextFile": true },
      "terminal": true
    },
    "clientInfo": { "name": "my-editor", "version": "1.0.0" }
  }
}

// Kiro → Client
{
  "jsonrpc": "2.0",
  "id": 0,
  "result": {
    "protocolVersion": 1,
    "agentCapabilities": {
      "loadSession": true,
      "promptCapabilities": { "image": true }
    },
    "agentInfo": { "name": "kiro-cli", "version": "2.2.2" }
  }
}
```

### 2. Create Session

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "session/new",
  "params": {
    "cwd": "C:\\Users\\<USER>\\projects\\my-project",
    "mcpServers": []
  }
}
```

### 3. Send Prompt

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "session/prompt",
  "params": {
    "sessionId": "sess_abc123",
    "content": [{ "type": "text", "text": "Explain this codebase" }]
  }
}
```

---

## Supported ACP Methods

### Core Protocol

| Method | Description |
|--------|-------------|
| `initialize` | Exchange capabilities |
| `session/new` | Create a new chat session |
| `session/load` | Load existing session by ID |
| `session/prompt` | Send a prompt |
| `session/cancel` | Cancel current operation |
| `session/set_mode` | Switch agent mode |
| `session/set_model` | Change model |

### Session Update Types (Notifications)

| Type | Description |
|------|-------------|
| `AgentMessageChunk` | Streaming text from the agent |
| `ToolCall` | Tool invocation with name, params, status |
| `ToolCallUpdate` | Progress updates for running tools |
| `TurnEnd` | Agent turn complete |

---

## Kiro ACP Extensions

Kiro extends ACP with custom methods (prefixed `_kiro.dev/`). These are optional — editors that don't support them can safely ignore them.

> ⚠️ These are experimental and subject to change.

### Slash Commands
| Method | Type | Description |
|--------|------|-------------|
| `_kiro.dev/commands/execute` | Request | Execute a slash command |
| `_kiro.dev/commands/options` | Request | Autocomplete suggestions |
| `_kiro.dev/commands/available` | Notification | Available commands (sent after session/new) |

### MCP Server Events
| Method | Type | Description |
|--------|------|-------------|
| `_kiro.dev/mcp/oauth_request` | Notification | OAuth URL for MCP auth |
| `_kiro.dev/mcp/server_initialized` | Notification | MCP server ready |

### Session Management
| Method | Type | Description |
|--------|------|-------------|
| `_kiro.dev/compaction/status` | Notification | Context compaction progress |
| `_kiro.dev/clear/status` | Notification | Session history clear status |
| `_session/terminate` | Notification | Terminate a subagent session |

---

## Session Storage

Each ACP session creates two files at `~/.kiro/sessions/cli/`:

- `<session-id>.json` — session metadata and state
- `<session-id>.jsonl` — event log (conversation history)

---

## Logging

Control verbosity with environment variables:

```powershell
# Windows PowerShell
$env:KIRO_LOG_LEVEL = "debug"
kiro-cli acp

# Custom log file
$env:KIRO_CHAT_LOG_FILE = "C:\Temp\kiro-acp.log"
kiro-cli acp
```

---

## Troubleshooting

**"kiro-cli not found" in editor:**
- Use the full path: `C:\Users\<user>\AppData\Local\Kiro-Cli\kiro-cli.exe`
- Never rely on PATH in IDE configs

**ACP session not starting:**
- Test manually: `kiro-cli acp` in a terminal — it should hang waiting for JSON-RPC input (that's correct)
- Check version: `kiro-cli --version`

**No response from agent:**
- Ensure the editor is sending valid JSON-RPC 2.0 over stdin
- Start with `initialize` before any `session/` methods

**Finding logs on Windows:**
- Try `%TEMP%\kiro-log\kiro-chat.log`
- Or run with `--verbose` flag and redirect stderr
