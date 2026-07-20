---
inclusion: manual
---

# Development Standards

> Generic, org-agnostic rules for generating code, choosing libraries, and building tools.
> Adapt to your organization's actual policy. Load manually with `#development-standards`.

---

## Library / Dependency Rules

- **Check the license before suggesting or installing any package.** Prefer permissive,
  well-known licenses (MIT, BSD, Apache 2.0, ISC). If your org restricts certain licenses
  (GPL/AGPL copyleft, etc.), list them here and honor that list.
- **Prefer the standard library first.** Before suggesting a pip/npm install, check whether
  the language's built-ins can do the job.
- **Keep dependencies minimal** — fewer libraries = less maintenance and security surface.
- **Pin exact versions** in `requirements.txt` / `package.json`.
- **Watch for typosquatting** — if a package name looks unusual or is a near-miss of a popular
  package, flag it before installing.
- **Flag AI/ML, cloud, and standalone-executable dependencies** if your org requires review
  for those — many do.

---

## Code Practices

- Never hardcode credentials — use environment variables or `.env` files (gitignored)
- Never commit secrets, API keys, or passwords to git
- Use parameterized queries for any database access
- Validate and sanitize all external input
- Use HTTPS for all external connections
- Log errors but never log sensitive data (passwords, tokens, PII)
- Handle errors explicitly; don't swallow exceptions silently
- Write tests for new features and bug fixes

---

## When Building Tools

- If a tool needs a production service account or credential, follow your org's provisioning
  process before wiring it up
- Document which libraries are used and their licenses in the project README
- Network-exposed endpoints/servers must have authentication — flag it if auth is absent
- Prefer non-destructive, reversible operations; confirm before anything hard to undo

---

## When in Doubt

- License unclear or restricted? Find an alternative with a clear, permissive license.
- Touching auth, infra, data handling, or production? State what was verified and get
  confirmation before acting.
- Replace the org-specific escalation contacts here with your real ones.
