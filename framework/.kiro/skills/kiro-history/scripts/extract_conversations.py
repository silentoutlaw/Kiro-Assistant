"""
Kiro Conversation History Extractor
====================================
Extracts conversations from Kiro's local storage and outputs clean markdown transcripts.

Usage:
    python extract_conversations.py [options]

Options:
    --workspace PATH    Workspace path to extract (default: current workspace)
    --output DIR        Output directory (default: ./kiro-history-export/)
    --since DATE        Only extract conversations since this date (YYYY-MM-DD)
    --until DATE        Only extract conversations until this date (YYYY-MM-DD)
    --search TEXT       Only extract conversations containing this text
    --list              List all conversations with dates and previews (no export)
    --session ID        Extract a specific session by chatSessionId
    --latest N          Extract only the N most recent conversations (default: all)
    --include-tools     Include tool call details in output (default: omit)
    --include-writes    Include file write content in output (default: omit)
"""

import json
import os
import sys
import platform
import argparse
from pathlib import Path
from datetime import datetime, timezone, timedelta
from collections import defaultdict
import base64
import re

# Local system timezone (auto-detected). Used for all displayed timestamps unless
# --timezone overrides it.
LOCAL_TZ = datetime.now(timezone.utc).astimezone().tzinfo


def get_kiro_base():
    """Get the Kiro globalStorage base path, auto-detected per OS."""
    system = platform.system()

    if system == "Windows":
        appdata = os.environ.get("APPDATA")
        if not appdata:
            print("ERROR: APPDATA environment variable not set.")
            sys.exit(1)
        return Path(appdata) / "Kiro" / "User" / "globalStorage" / "kiro.kiroagent"

    if system == "Darwin":  # macOS
        return (Path.home() / "Library" / "Application Support" / "Kiro"
                / "User" / "globalStorage" / "kiro.kiroagent")

    # Linux and other Unix-likes
    xdg_config = os.environ.get("XDG_CONFIG_HOME")
    base = Path(xdg_config) if xdg_config else Path.home() / ".config"
    return base / "Kiro" / "User" / "globalStorage" / "kiro.kiroagent"


def find_workspace_hash(kiro_base, workspace_path=None):
    """Find the workspace hash folder. If no workspace specified, try to detect."""
    if workspace_path:
        # The hash folders don't use base64 encoding — they're content hashes
        # We need to check workspace-sessions to find the mapping
        ws_sessions = kiro_base / "workspace-sessions"
        if ws_sessions.exists():
            encoded = base64.b64encode(workspace_path.encode()).decode().replace('=', '_').replace('+', '-')
            session_folder = ws_sessions / encoded
            if session_folder.exists():
                # Read sessions.json to find the workspace hash
                sessions_file = session_folder / "sessions.json"
                if sessions_file.exists():
                    with open(sessions_file, 'r', encoding='utf-8') as f:
                        sessions_data = json.load(f)
                    # sessions.json might have workspace hash info
                    pass
    
    # Fallback: list all hash folders and let user pick, or use the one with most files
    hash_folders = []
    for item in kiro_base.iterdir():
        if item.is_dir() and item.name != "workspace-sessions" and len(item.name) == 32:
            # Count execution files
            exec_subfolders = [f for f in item.iterdir() if f.is_dir()]
            total_files = sum(len(list(sf.iterdir())) for sf in exec_subfolders)
            hash_folders.append((item.name, total_files, item))
    
    if not hash_folders:
        print("ERROR: No workspace history found.")
        sys.exit(1)
    
    # Sort by file count descending
    hash_folders.sort(key=lambda x: x[1], reverse=True)
    return hash_folders


def load_executions(workspace_folder):
    """Load all execution files from a workspace folder."""
    executions = []
    for subfolder in workspace_folder.iterdir():
        if subfolder.is_dir():
            for exec_file in subfolder.iterdir():
                if exec_file.is_file():
                    try:
                        with open(exec_file, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                        if 'chatSessionId' in data and 'startTime' in data:
                            executions.append(data)
                    except (json.JSONDecodeError, UnicodeDecodeError):
                        continue
    return executions


def group_by_session(executions):
    """Group executions by chatSessionId and sort by time."""
    sessions = defaultdict(list)
    for ex in executions:
        session_id = ex.get('chatSessionId', 'unknown')
        sessions[session_id].append(ex)
    
    # Sort each session's executions by startTime
    for session_id in sessions:
        sessions[session_id].sort(key=lambda x: x.get('startTime', 0))
    
    return sessions


def epoch_to_local(epoch_ms):
    """Convert epoch milliseconds to a local-timezone datetime string."""
    dt = datetime.fromtimestamp(epoch_ms / 1000, tz=timezone.utc).astimezone(LOCAL_TZ)
    tz_label = dt.strftime("%Z") or "local"
    return dt.strftime(f"%Y-%m-%d %H:%M:%S {tz_label}")


def epoch_to_date(epoch_ms):
    """Convert epoch milliseconds to date string (local timezone)."""
    dt = datetime.fromtimestamp(epoch_ms / 1000, tz=timezone.utc).astimezone(LOCAL_TZ)
    return dt.strftime("%Y-%m-%d")


def extract_user_message(execution):
    """Extract the user's message from an execution."""
    messages = execution.get('input', {}).get('data', {}).get('messages', [])
    # The last user message is the new input for this execution
    # Previous messages are context (conversation history)
    # We want only the NEW user message (last user entry not followed by assistant)
    user_texts = []
    for msg in messages:
        if msg.get('role') == 'user':
            content = msg.get('content', [])
            if isinstance(content, list):
                texts = [c.get('text', '') for c in content if isinstance(c, dict) and c.get('type') == 'text']
                user_texts = texts  # Keep overwriting — last user message is the new one
            elif isinstance(content, str):
                user_texts = [content]
    
    return '\n'.join(user_texts).strip() if user_texts else None


def extract_assistant_response(execution, include_tools=False, include_writes=False):
    """Extract the assistant's response from actions."""
    parts = []
    actions = execution.get('actions', [])
    
    for action in actions:
        action_type = action.get('actionType', '')
        output = action.get('output', {})
        
        if action_type == 'say' and isinstance(output, dict):
            message = output.get('message', '')
            if message:
                parts.append(message.strip())
        
        elif action_type in ('write', 'create') and include_writes:
            inp = action.get('input', {})
            file_path = inp.get('file', 'unknown file')
            parts.append(f"\n> 📝 *{action_type.title()}: `{file_path}`*\n")
        
        elif action_type == 'runCommand' and include_tools:
            inp = action.get('input', {})
            command = inp.get('command', '')
            if command:
                parts.append(f"\n> 🔧 *Ran: `{command[:80]}`*\n")
    
    return '\n\n'.join(parts).strip() if parts else None


def format_conversation(session_id, executions, include_tools=False, include_writes=False):
    """Format a full conversation session as markdown."""
    if not executions:
        return None
    
    start_time = executions[0].get('startTime', 0)
    lines = []
    lines.append(f"# Conversation — {epoch_to_local(start_time)}")
    lines.append(f"\n**Session ID:** `{session_id}`")
    lines.append(f"**Turns:** {len(executions)}")
    lines.append(f"**Date:** {epoch_to_date(start_time)}")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    for i, execution in enumerate(executions):
        timestamp = epoch_to_local(execution.get('startTime', 0))
        
        # Extract user message
        user_msg = extract_user_message(execution)
        if user_msg:
            lines.append(f"## User ({timestamp})")
            lines.append("")
            lines.append(user_msg)
            lines.append("")
        
        # Extract assistant response
        assistant_msg = extract_assistant_response(execution, include_tools, include_writes)
        if assistant_msg:
            lines.append(f"## Assistant")
            lines.append("")
            lines.append(assistant_msg)
            lines.append("")
        
        if i < len(executions) - 1:
            lines.append("---")
            lines.append("")
    
    return '\n'.join(lines)


def get_conversation_preview(executions):
    """Get a short preview of a conversation for listing."""
    if not executions:
        return "Empty"
    first_msg = extract_user_message(executions[0])
    if first_msg:
        return first_msg[:100].replace('\n', ' ')
    return "No user message"


def main():
    parser = argparse.ArgumentParser(description="Extract Kiro conversation history to markdown")
    parser.add_argument('--workspace', type=str, help="Workspace path (default: auto-detect)")
    parser.add_argument('--output', type=str, default='./kiro-history-export', help="Output directory")
    parser.add_argument('--since', type=str, help="Only conversations since YYYY-MM-DD")
    parser.add_argument('--until', type=str, help="Only conversations until YYYY-MM-DD")
    parser.add_argument('--search', type=str, help="Only conversations containing this text")
    parser.add_argument('--list', action='store_true', help="List conversations without exporting")
    parser.add_argument('--session', type=str, help="Extract specific session by ID")
    parser.add_argument('--latest', type=int, help="Extract only N most recent conversations")
    parser.add_argument('--include-tools', action='store_true', help="Include tool call details")
    parser.add_argument('--include-writes', action='store_true', help="Include file write details")
    args = parser.parse_args()

    kiro_base = get_kiro_base()
    print(f"Kiro storage: {kiro_base}")
    
    # Find workspace folders
    workspace_options = find_workspace_hash(kiro_base, args.workspace)
    
    if not workspace_options:
        print("No conversation history found.")
        sys.exit(1)
    
    # Use the largest workspace (most conversations)
    ws_hash, file_count, ws_folder = workspace_options[0]
    print(f"Using workspace: {ws_hash} ({file_count} execution records)")
    
    if len(workspace_options) > 1:
        print(f"  (Found {len(workspace_options)} workspaces — using largest. Use --workspace to specify.)")
    
    # Load all executions
    print("Loading execution records...")
    executions = load_executions(ws_folder)
    print(f"Loaded {len(executions)} execution records")
    
    # Group by session
    sessions = group_by_session(executions)
    print(f"Found {len(sessions)} conversations")
    
    # Sort sessions by earliest startTime
    sorted_sessions = sorted(
        sessions.items(),
        key=lambda x: x[1][0].get('startTime', 0) if x[1] else 0,
        reverse=True
    )
    
    # Apply filters
    if args.since:
        since_dt = datetime.strptime(args.since, "%Y-%m-%d").replace(tzinfo=LOCAL_TZ)
        since_epoch = int(since_dt.timestamp() * 1000)
        sorted_sessions = [(sid, execs) for sid, execs in sorted_sessions 
                          if execs and execs[0].get('startTime', 0) >= since_epoch]
        print(f"After --since filter: {len(sorted_sessions)} conversations")
    
    if args.until:
        until_dt = datetime.strptime(args.until, "%Y-%m-%d").replace(tzinfo=LOCAL_TZ) + timedelta(days=1)
        until_epoch = int(until_dt.timestamp() * 1000)
        sorted_sessions = [(sid, execs) for sid, execs in sorted_sessions 
                          if execs and execs[0].get('startTime', 0) < until_epoch]
        print(f"After --until filter: {len(sorted_sessions)} conversations")
    
    if args.session:
        sorted_sessions = [(sid, execs) for sid, execs in sorted_sessions if sid == args.session]
        if not sorted_sessions:
            print(f"Session {args.session} not found.")
            sys.exit(1)
    
    if args.search:
        search_lower = args.search.lower()
        filtered = []
        for sid, execs in sorted_sessions:
            # Search in user messages and assistant responses
            found = False
            for ex in execs:
                user_msg = extract_user_message(ex) or ''
                assistant_msg = extract_assistant_response(ex) or ''
                if search_lower in user_msg.lower() or search_lower in assistant_msg.lower():
                    found = True
                    break
            if found:
                filtered.append((sid, execs))
        sorted_sessions = filtered
        print(f"After --search filter: {len(sorted_sessions)} conversations")
    
    if args.latest:
        sorted_sessions = sorted_sessions[:args.latest]
    
    # List mode
    if args.list:
        print(f"\n{'='*70}")
        print(f"{'#':<4} {'Date':<12} {'Turns':<6} {'Preview'}")
        print(f"{'='*70}")
        for i, (sid, execs) in enumerate(sorted_sessions, 1):
            date = epoch_to_date(execs[0].get('startTime', 0)) if execs else 'unknown'
            turns = len(execs)
            preview = get_conversation_preview(execs)
            print(f"{i:<4} {date:<12} {turns:<6} {preview}")
            if i >= 50:
                print(f"  ... and {len(sorted_sessions) - 50} more")
                break
        return
    
    # Export mode
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    exported = 0
    for sid, execs in sorted_sessions:
        if not execs:
            continue
        
        content = format_conversation(sid, execs, args.include_tools, args.include_writes)
        if not content:
            continue
        
        # Filename: date + first few words of first message
        date_str = epoch_to_date(execs[0].get('startTime', 0))
        preview = get_conversation_preview(execs)
        # Clean preview for filename
        safe_preview = re.sub(r'[^\w\s-]', '', preview)[:40].strip().replace(' ', '-').lower()
        filename = f"{date_str}_{safe_preview}.md"
        
        output_file = output_dir / filename
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        exported += 1
    
    print(f"\nExported {exported} conversations to: {output_dir}")


if __name__ == '__main__':
    main()
