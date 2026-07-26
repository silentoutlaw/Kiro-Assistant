---
inclusion: auto
name: git-best-practices
description: Git conventions for this workspace — conventional commit format, dated feature-branch naming (YYYYMMDD-Name), PR workflow, .gitignore rules, and commit/push safety. Use when committing, branching, pushing, opening pull requests, writing commit messages, or performing any git operation.
---

# Git Best Practices

## Commit Messages
- Use conventional commit format: `type(scope): description`
- Types: feat, fix, docs, style, refactor, test, chore
- Keep first line under 50 characters
- Use imperative mood ("Add feature" not "Added feature")
- Include body for all changes to define what is changing

## Branching
- Use feature branches for new development
- Use descriptive branch names: `feature/user-auth`, `fix/login-bug`, `docs/memory-update`
- Keep main/master branch stable and deployable
- Delete merged branches to keep repository clean

## Workflow
- Pull latest changes before starting work
- Commit frequently with logical chunks
- Use interactive rebase to clean up history before merging
- Review code before merging (pull requests)

## Repository Management
- Use .gitignore to exclude build artifacts, secrets, and any user-specific folders
- Keep repository size manageable (use Git LFS for large files)
- Tag releases with semantic versioning
- Document branching strategy in README

## Security
- Never commit secrets, API keys, or passwords
- Use environment variables for configuration
- Review commits for sensitive information
- Use signed commits when possible
