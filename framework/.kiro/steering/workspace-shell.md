---
inclusion: always
---

# Workspace Path & Shell Detection

> This steering file helps {{ASSISTANT_NAME}} handle script execution correctly regardless of
> the user's operating system.

## Auto-Detection (First Session)

On the very first interaction, detect the user's environment — don't ask, and don't assume
Windows/PowerShell by default:

1. Check the system information provided by Kiro (OS, platform, shell).
2. Record the detected OS in `short-term-memory.md` under the user's profile:
   - **Windows** -> PowerShell / cmd paths, backslashes
   - **macOS** -> zsh/bash paths, forward slashes
   - **Linux** -> bash/zsh paths, forward slashes
3. If `{{USER_TIMEZONE}}` in `short-term-memory.md` is still a placeholder, detect the local
   timezone via the shell (e.g. `Get-TimeZone` on Windows, `date +%Z`/`readlink /etc/localtime`
   on macOS/Linux) and fill it in — don't wait for the user to state it manually. Confirm it
   with the user in passing rather than asking a dedicated question ("Looks like you're in
   [zone] — I'll use that unless you tell me otherwise").

## Script Execution — Path Rules

**NEVER use relative paths when invoking skill scripts.** Always anchor to the workspace root.

### macOS / Linux (bash/zsh)

```bash
root="{{WORKSPACE_ROOT}}"
python "$root/.kiro/skills/<skill>/scripts/<script>.py" <args>
bash "$root/.kiro/skills/<skill>/scripts/<script>.sh" <args>
```

### Windows (PowerShell)

```powershell
$root = "{{WORKSPACE_ROOT}}"
python "$root\.kiro\skills\<skill>\scripts\<script>.py" <args>
powershell -NoProfile -ExecutionPolicy Bypass -File "$root\.kiro\skills\<skill>\scripts\<script>.ps1"
```

## Why This Matters

- Relative paths fail silently on long or space-containing workspace paths.
- Synced drives (OneDrive, iCloud, Google Drive) can change the working directory unexpectedly.
- Kiro's built-in tools (`read_file`, `list_directory`, `fs_write`, etc.) handle relative paths
  fine — this rule is only for shell/script execution.

## Quick Reference

| OS | Path Separator | Shell | Anchor Variable |
|----|---------------|-------|-----------------|
| Windows | `\` | PowerShell | `$root = "{{WORKSPACE_ROOT}}"` |
| macOS | `/` | zsh | `root="{{WORKSPACE_ROOT}}"` |
| Linux | `/` | bash/zsh | `root="{{WORKSPACE_ROOT}}"` |

> Set `{{WORKSPACE_ROOT}}` to the absolute path of this workspace during bootstrap.
