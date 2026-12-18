#!/usr/bin/env python3
"""docconvert: local file-format conversion + PDF text extraction.

Wraps tools already on the machine (LibreOffice headless, pdftotext) so an
AI assistant converts documents locally instead of reading them into context
or uploading them anywhere. docx/xlsx/pptx <-> pdf/html/txt via LibreOffice;
PDF -> text with layout preserved via pdftotext.
"""
import subprocess, sys
from pathlib import Path

def pdf_to_text(path):
    out = subprocess.run(["pdftotext", "-layout", str(path), "-"],
                         capture_output=True, text=True, timeout=120)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip() or "pdftotext failed")
    return out.stdout

def convert(path, to_format, out_dir="."):
    """Convert via LibreOffice headless. Returns output path."""
    path = Path(path)
    subprocess.run(["libreoffice", "--headless", "--convert-to", to_format,
                    "--outdir", str(out_dir), str(path)],
                   capture_output=True, text=True, timeout=300, check=True)
    result = Path(out_dir) / (path.stem + "." + to_format.split(":")[0])
    if not result.exists():
        raise RuntimeError(f"conversion produced no {result}")
    return str(result)

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pdf-text":
        print(pdf_to_text(sys.argv[2]))
    elif cmd == "convert":
        print(convert(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "."))
    else:
        sys.exit("usage: docconvert.py pdf-text <file.pdf> | convert <file> <format> [outdir]")
