"""
PDF to Markdown converter using PyMuPDF (pymupdf).
Extracts text from all pages and writes a clean markdown file.

Usage:
    python pdf_to_md.py <input.pdf> [output.md]

If output path is omitted, writes to <input_name>.md in the same directory.
"""

import sys
import os

try:
    import pymupdf
except ImportError:
    print("ERROR: pymupdf is not installed. Run: pip install pymupdf", file=sys.stderr)
    sys.exit(1)


def pdf_to_markdown(pdf_path: str, output_path: str = None) -> str:
    """Convert a PDF file to markdown text."""
    if not os.path.exists(pdf_path):
        print(f"ERROR: File not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    if not pdf_path.lower().endswith(".pdf"):
        print(f"ERROR: Not a PDF file: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    # Default output path: same dir, same name, .md extension
    if output_path is None:
        output_path = os.path.splitext(pdf_path)[0] + ".md"

    doc = pymupdf.open(pdf_path)
    pages = []

    for i, page in enumerate(doc):
        text = page.get_text()
        if text.strip():
            pages.append(f"<!-- Page {i + 1} -->\n\n{text.strip()}")

    doc.close()

    content = "\n\n---\n\n".join(pages)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Created: {output_path}")
    print(f"Pages: {len(pages)}")
    return output_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_md.py <input.pdf> [output.md]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    pdf_to_markdown(input_file, output_file)
