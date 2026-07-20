# ACP on Windows — Setup Notes

> **Source:** Live testing notes
> **Tested:** 2026-05-14
> **Environment:** Windows 11, cmd shell, kiro-cli 2.2.2

---

## Confirmed Working

ACP is fully functional on Windows. The binary, subcommand, and all options are present.

---

## Installation Details

| Item | Value |
|------|-------|
| Binary | `C:\Users\<USER>\AppData\Local\Kiro-Cli\kiro-cli.exe` |
| Version | `kiro-cli-chat 2.2.2` |
| ACP subcommand | Present and functional |

---

## Finding Your kiro-cli Path

```powershell
Get-Command kiro-cli | Select-Object -ExpandProperty Source
```

Typical result: `C:\Users\<YourPID>\AppData\Local\Kiro-Cli\kiro-cli.exe`

---

## ACP Command Help Output

```
Start Agent Client Protocol (ACP) agent

Usage: kiro-cli.exe acp [OPTIONS]

Options:
      --agent <AGENT>             Name of the agent to use when starting the first session
      --model <MODEL>             Model ID to use when starting the first session
  -a, --trust-all-tools           Auto-approve all tool permission requests
      --trust-tools <TOOL_NAMES>  Trust only this set of tools
  -v, --verbose...                Increase logging verbosity
  -h, --help                      Print help
```

---

## Editor Config for Windows

The official docs show Unix paths. On Windows, substitute the full Windows path.

### JetBrains (`~/.jetbrains/acp.json`)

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

### Zed (`~/.config/zed/settings.json`)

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

---

## Windows-Specific Gotchas

- **Always use the full path** — IDEs don't inherit shell PATH on Windows
- **Backslashes in JSON** — escape them as `\\` in JSON config files
- **Log location** — not documented for Windows; try `%TEMP%\kiro-log\kiro-chat.log`
- **Session storage** — `~/.kiro/sessions/cli/` resolves to `C:\Users\<user>\.kiro\sessions\cli\`
- **`which` command** — doesn't exist on Windows; use `Get-Command kiro-cli` in PowerShell instead

---

## Setting Log Level on Windows

```powershell
# PowerShell
$env:KIRO_LOG_LEVEL = "debug"
& "C:\Users\<USER>\AppData\Local\Kiro-Cli\kiro-cli.exe" acp

# Custom log file
$env:KIRO_CHAT_LOG_FILE = "C:\Temp\kiro-acp.log"
& "C:\Users\<USER>\AppData\Local\Kiro-Cli\kiro-cli.exe" acp
```
