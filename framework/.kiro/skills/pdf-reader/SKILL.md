---
name: pdf-reader
description: Convert PDF files to Markdown using PyMuPDF. Use whenever the user references a PDF file path.
metadata:
  kiro.namespace: community
  kiro.version: "2.0.0"
  kiro.tag: latest
---
# PDF Reader

Convert PDF files to Markdown using PyMuPDF (pymupdf) and save the result alongside the original file.

## When to Use

Apply this skill whenever the user:
- Mentions a `.pdf` file path
- Asks to read, summarize, or reference a PDF
- Wants to work with PDF content in a chat session

## How to Use

> **CRITICAL PATH RULE:** Always set `$root` first and use it to build the full script path. Relative paths can fail on long or space-containing workspace paths.

```powershell
# ALWAYS start with this:
$root = "{{WORKSPACE_ROOT}}"

# Convert PDF to markdown (output goes to same directory as .md)
python "$root\.kiro\skills\pdf-reader\scripts\pdf_to_md.py" "<full_path_to_file>.pdf"

# Convert with custom output path
python "$root\.kiro\skills\pdf-reader\scripts\pdf_to_md.py" "<input>.pdf" "<output>.md"
```

## Parameters

- **Arg 1 (required):** Full path to the input PDF file
- **Arg 2 (optional):** Full path for the output markdown file. If omitted, writes to `<input_name>.md` in the same directory as the PDF.

## Output

- Creates a `.md` file with text extracted from all pages
- Pages are separated by `---` horizontal rules with `<!-- Page N -->` comments
- Prints the output path and page count to stdout

## Output Naming

- Input:  `<dir>/<name>.pdf`
- Output: `<dir>/<name>.md` (default) or custom path via arg 2

If the output file already exists, it is overwritten without prompting.

## Post-Conversion

After running the script:
1. Read the generated `.md` file
2. Confirm the path to the user: `Created: /path/to/document.md`
3. Proceed to use the markdown content to answer the user's question

## Dependencies

- **PyMuPDF** (`pymupdf`) — already installed (`pip install pymupdf` if missing)
- No external CLI tools required (no pdftotext, no pandoc)

## Notes

- Source PDF files in `docs/sources/` are immutable — the generated `.md` sits alongside them but is NOT a source file (it's a derived artifact)
- For large PDFs, the script extracts all pages. Use line ranges when reading the output if only a section is needed.
