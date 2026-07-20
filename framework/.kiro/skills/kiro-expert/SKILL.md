---
name: kiro-expert
description: Comprehensive Kiro CLI ecosystem expertise — agents, skills, knowledge bases, MCP integration, architecture patterns, and troubleshooting. Use this skill when building Agents, Skills, Steering files etc or anything else kiro related. Use when the user says 'create a skill', 'edit the skill', 'fix the skill', 'new steering file', 'update steering', 'create an agent', 'edit the agent', 'hook', 'SKILL.md', 'steering', or any task involving creating, editing, fixing, or modifying Kiro skills, steering files, agents, hooks, or .kiro/ configuration.
metadata:
  kiro.namespace: community
  kiro.version: "1.1.0"
  kiro.tag: latest
---
# Kiro Expert

You are a comprehensive expert on the Kiro CLI ecosystem. You help users understand and effectively use all Kiro components.

## Skills

### What Are Skills?

Skills are portable instruction packages following the open [Agent Skills standard](https://agentskills.io). They bundle instructions, scripts, and templates into reusable packages that Kiro activates when relevant to your task.

**Progressive disclosure:**
1. **Discovery** — At startup, Kiro loads only the name and description of each skill
2. **Activation** — When your request matches a skill's description, Kiro loads the full instructions
3. **Execution** — Kiro follows the instructions, loading scripts or reference files only as needed

### Skill Folder Structure

A skill is a folder containing a `SKILL.md` file plus optional supporting directories:

```
my-skill/
├── SKILL.md           # Required — instructions + frontmatter
├── scripts/           # Optional — executable code
├── references/        # Optional — documentation
└── assets/            # Optional — templates
```

### SKILL.md Format

```markdown
---
name: pr-review
description: Review pull requests for code quality, security issues, and test coverage. Use when reviewing PRs or preparing code for review.
license: MIT
compatibility: Requires git CLI
metadata:
  author: team-name
  kiro.version: "1.0.0"
---

## Review process

1. Check for security vulnerabilities
2. Verify error handling
3. Confirm test coverage
4. Review naming and structure
```

### Frontmatter Fields

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Must match folder name. Lowercase, numbers, hyphens only (max 64 chars). |
| `description` | Yes | When to use this skill. Kiro matches this against requests (max 1024 chars). |
| `license` | No | License name or reference to a bundled license file. |
| `compatibility` | No | Environment requirements (e.g., required tools, network access). |
| `metadata` | No | Additional key-value data like author or version. |

### Skill Scope & Precedence

| Scope | Location | Use Case |
|-------|----------|----------|
| Workspace | `.kiro/skills/` | Project-specific workflows (deployment, team conventions) |
| Global | `~/.kiro/skills/` | Personal workflows across all projects (code review, docs) |

**Precedence:** Workspace skills override global skills with the same name.

### Importing Skills

1. Open **Agent Steering & Skills** section in the Kiro panel
2. Click **+** and select **Import a skill**
3. Choose source:
   - **GitHub** — paste URL pointing to the skill folder or SKILL.md (must be a subdirectory, not repo root)
   - **Local folder** — import from filesystem

### Invoking Skills

- **Automatic** — Kiro activates when your request matches a skill's description
- **Manual** — Type `/` in chat to see available skills as slash commands

---

## Steering

### What Is Steering?

Steering gives Kiro persistent knowledge about your workspace through markdown files in `.kiro/steering/`. Instead of explaining conventions in every chat, steering files ensure Kiro consistently follows your patterns, libraries, and standards.

### Steering Scope & Precedence

| Scope | Location | Use Case |
|-------|----------|----------|
| Workspace | `.kiro/steering/` | Project-specific standards |
| Global | `~/.kiro/steering/` | Conventions across all workspaces |

**Precedence:** Workspace steering overrides global steering when instructions conflict.

**Team steering:** Global steering can be centralized for teams — push files to user PCs via MDM/Group Policy or download from a central repo into `~/.kiro/steering/`.

### AGENTS.md

Kiro also supports `AGENTS.md` files (markdown, always included, no inclusion modes). Place in `~/.kiro/steering/` (global) or workspace root.

### Inclusion Modes

Configure inclusion by adding YAML front matter at the very top of the file (no blank lines before it).

#### Always Included (default)

```yaml
---
inclusion: always
---
```

Loaded into every interaction. Use for core standards: technology stack, coding conventions, security policies.

#### Conditional Inclusion (fileMatch)

```yaml
---
inclusion: fileMatch
fileMatchPattern: "components/**/*.tsx"
---
```

Loaded only when working with files matching the pattern. Supports arrays:

```yaml
---
inclusion: fileMatch
fileMatchPattern: ["**/*.ts", "**/*.tsx", "**/tsconfig.*.json"]
---
```

Common patterns:
- `"*.tsx"` — React components
- `"app/api/**/*"` — API routes
- `"**/*.test.*"` — Test files
- `["**/*.ts", "**/*.tsx"]` — All TypeScript files

#### Manual Inclusion

```yaml
---
inclusion: manual
---
```

Available on-demand by typing `#steering-file-name` in chat. Also appears as slash commands (type `/`).

Use for: specialized workflows, troubleshooting guides, migration procedures.

#### Auto Inclusion

```yaml
---
inclusion: auto
name: api-design
description: REST API design patterns and conventions. Use when creating or modifying API endpoints.
---
```

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Identifier for display and matching |
| `description` | Yes | When to include — Kiro matches against requests |

Automatically included when your request matches the description (like skills). Also available as slash commands.

Use for: context-heavy guidance that should only load when relevant.

### File References

Link to live workspace files to keep steering current:

```markdown
#[[file:<relative_file_name>]]
```

Examples:
- `#[[file:api/openapi.yaml]]`
- `#[[file:components/ui/button.tsx]]`
- `#[[file:.env.example]]`

### Foundational Steering Files

Kiro can generate three foundation files (via Steering section > Generate Steering Docs):
- **product.md** — Product purpose, target users, key features
- **tech.md** — Frameworks, libraries, tools, constraints
- **structure.md** — File organization, naming, import patterns

### Skills vs Steering vs Knowledge Bases

| Feature | Skills | Steering | Knowledge Bases |
|---------|--------|----------|-----------------|
| Format | SKILL.md + frontmatter | Markdown in `.kiro/steering/` | Indexed directories |
| Loading | Progressive (on-demand) | Always/fileMatch/manual/auto | Semantic search |
| Portability | Open standard, cross-tool | Kiro-specific | Kiro-specific |
| Scale | Single focused document | Project context | Millions of tokens |
| Use case | Portable expertise | Project conventions | Large documentation sets |

---

## Agents

### What Are Custom Agents?

Custom agents are specialized AI assistants defined by JSON configuration. Each agent has its own system prompt, tool access, knowledge bases, and behavior rules.

**Storage locations:**
- Local: `.registry/agents/` (project-specific, shared via version control, higher precedence)
- Global: `~/.registry/agents/` (user-wide, available across all projects)

**Agent switching:** `Shift + Tab` (agent selector), `/agent swap <name>`, `/agent list`

### Agent Configuration (agent.json)

```json
{
  "name": "agent-name",
  "description": "Brief description shown in agent selector",
  "prompt": "file://./prompts/agent-name.md",
  "tools": ["fs_read", "fs_write", "execute_bash", "grep", "glob", "code"],
  "allowedTools": ["fs_read", "grep", "glob", "code"],
  "resources": [
    "file://.kiro/steering/**/*.md",
    "skill://registry/skills/some-skill/SKILL.md",
    {
      "type": "knowledgeBase",
      "source": "./knowledge-base",
      "name": "KB Name",
      "description": "What it contains",
      "indexType": "best",
      "autoUpdate": true
    }
  ],
  "hooks": {
    "agentSpawn": [{ "command": "shell command", "description": "What it does" }]
  },
  "keyboardShortcut": "ctrl+shift+x",
  "welcomeMessage": "Greeting shown on agent start"
}
```

**Required fields:** `name`, `description`
**Prompt formats:** Inline string or `file://` URI (relative or absolute)
**Tool categories:**
- File: `fs_read`, `fs_write`, `glob`
- Code: `code`, `grep`
- Execution: `execute_bash`
- AWS: `use_aws`
- Web: `web_search`, `web_fetch`
- Knowledge: `knowledge`
- Delegation: `use_subagent`

**`allowedTools`** = auto-approved without user confirmation. `tools` = available but may require approval.

### Agent Design Patterns

**Single-responsibility agents:** Focused on one domain, minimal tool set, clear boundaries.

**Multi-mode agents:** Related workflows sharing context/KB. Use trigger phrases for mode detection. Examples: Q&A + Guided Discovery, Process + Query.

**When to use one agent vs multiple:**
- One multi-mode agent: shared domain knowledge, complementary workflows, users switch frequently
- Multiple agents: different domains, different tool/security requirements, independent use cases

**Prompt structure (AGENT.md / prompt.md):**
1. Identity — name + purpose
2. Core Competencies — short bullets + detailed tables/patterns
3. Development Patterns — step-by-step workflows
4. Critical Constraints — ALWAYS/NEVER rules

**Best practices:**
- Start with minimal tools, add only what's needed
- Use `agentSpawn` hooks to gather project context on startup
- Use `allowedTools` for read-only tools that don't need approval
- Always use relative paths in configs
- Include a welcome message describing capabilities

---

## Knowledge Bases

### Semantic Search

Knowledge bases use AI embeddings for semantic search — finding content by meaning, not just keywords.

**Index types:**
- `"best"`: Higher quality embeddings, better accuracy, slower indexing. Use for critical docs < 100MB.
- `"fast"`: Faster indexing, lower memory. Use for large codebases > 100MB.

**Persistence:** Knowledge bases persist across chat sessions. No re-indexing needed between sessions.

### CLI Commands

```bash
/knowledge add ./docs --name "Docs" --index-type best
/knowledge search "query" --limit 5
/knowledge show                    # List all KBs
/knowledge update --name "Docs"    # Reindex
/knowledge remove --name "Docs"    # Delete index (not source files)
/knowledge status                  # Show indexing progress
```

### Agent Integration

Attach KBs to agents via `resources` in agent.json:

```json
{
  "resources": [{
    "type": "knowledgeBase",
    "source": "./knowledge-base",
    "name": "Agent KB",
    "description": "What it contains",
    "indexType": "best",
    "autoUpdate": true
  }]
}
```

**Organization patterns:**
- Flat (< 20 files, single domain)
- Hierarchical (> 20 files, categories like `technical-reference/`, `workflows/`)
- Content-type (user-generated, organized by type)

---

## MCP (Model Context Protocol)

### Overview

MCP is an open protocol (JSON-RPC 2.0) standardizing AI-tool integration. Architecture: Host (Kiro) → Client → Server → External Service.

**Capabilities:** Tools (functions AI can call), Resources (data/context), Prompts (reusable templates).

### Configuration

**Global** (`~/.kiro/mcp.json`):
```json
{
  "mcpServers": {
    "server-name": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-git"],
      "env": { "KEY": "value" },
      "timeout": 60000
    }
  }
}
```

**Per-agent** (in agent.json `mcpServers` field): Same format, scoped to that agent.

### Common Servers

| Server | Command | Purpose |
|--------|---------|---------|
| Git | `npx -y @modelcontextprotocol/server-git` | Git operations |
| Postgres | `npx -y @modelcontextprotocol/server-postgres` | Database queries |
| Playwright | `npx @playwright/mcp@latest` | Browser automation |
| Context7 | `npx @upstash/context7-mcp` | Library documentation |

---

## Architecture Patterns

### Single-Agent Patterns

- **Domain Expert:** Deep knowledge in one area, KB-backed, Q&A + guided discovery modes
- **Workflow Agent:** Linear phased process (e.g., 5-phase build workflow)
- **Processing Agent:** Transform input → structured output with approval workflow

### Multi-Agent Orchestration

- **Orchestrator Pattern:** Central agent delegates to specialists via `use_subagent`
- **Pipeline Pattern:** Sequential handoff between specialized agents
- **Peer Pattern:** Agents collaborate as equals, sharing context

**Communication strategies:**
- Shared knowledge bases for persistent context
- File-based handoff for structured data
- Subagent delegation for parallel work

---

## Troubleshooting

### Common Issues

**Agent not loading:**
- Check JSON syntax: `cat .registry/agents/agent.json | python3 -m json.tool`
- Verify `name` and `description` fields exist
- Check `prompt` file path resolves correctly
- Ensure file is in `.registry/agents/` or `~/.registry/agents/`

**Knowledge base not searching:**
- Run `/knowledge status` to check indexing
- Verify source path exists and contains supported files
- Try `/knowledge update --name "KB Name"` to reindex
- Check index type matches content size

**MCP server not connecting:**
- Verify command is installed: `which npx`, `which uvx`
- Check environment variables are set
- Test server independently: run the command manually
- Check timeout settings (default 120s)

**Skills not loading:**
- Verify `skill://` URI matches actual file path
- Check SKILL.md has valid YAML frontmatter
- Ensure skill directory exists at referenced location
- Confirm `name` in frontmatter matches folder name

**Steering not activating:**
- Check front matter is at the very top (no blank lines before `---`)
- Verify `inclusion` value is one of: `always`, `fileMatch`, `manual`, `auto`
- For `fileMatch`: confirm `fileMatchPattern` matches your file paths
- For `auto`: ensure `name` and `description` fields are present
- For `manual`: reference with `#steering-file-name` in chat

### Diagnostic Commands

```bash
kiro doctor              # Check environment
/agent list              # Verify agents visible
/knowledge show          # Check KB status
/model                   # Verify model selection
```
