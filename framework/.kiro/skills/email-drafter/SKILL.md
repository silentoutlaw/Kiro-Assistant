---
name: email-drafter
description: Draft and open pre-populated Outlook emails from HTML content. Use when the user says 'draft an email', 'write an email', 'compose a message', 'send an email to', or asks to prepare correspondence.
---
# Email Drafter

Creates Outlook draft(s) with the user's signature embedded, saved to the Drafts folder for
review. Never sends — the user reviews and clicks Send.

> NOTE: adapt for your environment. This skill assumes Windows + desktop Outlook and reads a
> saved Outlook signature by name. Set the `SIG_NAME` constant in the script to the user's
> actual signature (see Dependencies).

## Scripts
| Script | Purpose |
|--------|---------|
| `.kiro/skills/email-drafter/scripts/draft_outlook_email.py` | Create Outlook draft(s) with embedded signature and "Thank you" closing |

## How to Use It
```powershell
$root = "{{WORKSPACE_ROOT}}"

# Single draft to one or more people on one thread
python "$root\.kiro\skills\email-drafter\scripts\draft_outlook_email.py" "$root\Temp Ingest\email-draft.html" --to "recipient@example.com" --subject "Subject Line"

# Group email with a shared greeting line
python "$root\.kiro\skills\email-drafter\scripts\draft_outlook_email.py" "$root\Temp Ingest\email-draft.html" --to "p1; p2" --cc "p3" --greeting "Good day team," --subject "Subject"

# Individual drafts - one separate draft per recipient, each personalized "Hi <First>,"
python "$root\.kiro\skills\email-drafter\scripts\draft_outlook_email.py" "$root\Temp Ingest\email-draft.html" --to "p1; p2; p3" --individual --subject "Subject"
```

## What the script does
- Reads the message body HTML from the file you pass in (body paragraphs ONLY — no greeting,
  no closing, no signature).
- Adds the greeting (per mode), the body, then a "Thank you," line, then the user signature.
- Embeds the real Outlook signature (logo + name + address) by reading the saved signature file
  and attaching its images inline.
- Saves the draft to the Drafts folder. It does NOT open or send.

## CRITICAL Implementation Lessons (do not regress)
- **NEVER call `mail.GetInspector`.** It leaves the saved draft half-initialized and breaks the
  Send / To / Cc buttons when the draft is opened.
- **Build the signature manually.** Read the signature `.htm` from `%APPDATA%\Microsoft\Signatures`,
  KEEP its full `<head>` CSS, replace the logo file path(s) with `cid:` references, and attach
  each image as a hidden inline attachment with a Content-ID (MAPI prop `0x3712001F` =
  filename, `0x7FFE000B` = hidden True).
- **Keep the whole signature document.** Extracting only the `<body>` inner HTML loses the
  `MsoNormal { margin:0 }` CSS, which makes the signature lines render with extra whitespace.
  Inject the message content right after the `<body>` tag instead.
- **Do not copy signature HTML between mail items.** That breaks the embedded image.
- **Save, do not Display.** With a manually embedded signature, calling `Display()` can make
  Outlook append a SECOND signature. Save to Drafts and let the user open it there.

## Instructions
- Write the message body (paragraphs only) to a scratch HTML file (e.g. `Temp Ingest/email-draft.html`),
  then run the script. Do NOT put a greeting, "Thank you," or signature in the body file — the
  script adds those.
- This skill cannot send emails. The script only saves drafts for the user to review and send.
- Use proper HTML formatting — paragraphs, bold, lists. Professional but not stiff.
- **NEVER use em dashes, en dashes, or any non-ASCII characters in the email body or subject.**
  Use plain hyphens (-) or rewrite the sentence. Basic ASCII only.
- **Closing:** The script always adds "Thank you," on its own line above the signature. Do not
  add another closing in the body.
- **Greeting / mode guidance:**
  - One-to-one or a small group sharing the thread: single draft, optionally
    `--greeting "Hi Name,"` or `--greeting "Good day team,"`.
  - Outreach to many people who should each get a personal one-to-one email (no big visible To:
    list): use `--individual`. Each recipient gets their own draft addressed only to them,
    opening with "Hi <First>,".
- **PowerShell note:** when generating these scripts, runs of 2+ spaces in the command text get
  collapsed. Build Python indentation with space-char variables and write the file with
  `[System.IO.File]::WriteAllText`, joining an array of lines with `[char]10`.

## Dependencies
- `pywin32` (`pip install pywin32`)
- Outlook running on the local machine
- A signature named in the script's `SIG_NAME` constant. **Set this to the user's actual saved
  signature name** (as it appears in `%APPDATA%\Microsoft\Signatures`, without the `.htm`).
