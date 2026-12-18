# docconvert

Local file-format conversion and PDF text extraction for AI assistants.

Wraps tools already on the machine — LibreOffice headless and pdftotext — so
documents convert locally instead of being read into an LLM context or
uploaded to a converter website. docx/xlsx/pptx/odt/txt <-> pdf/html/txt;
PDF -> text with layout preserved.

```bash
python3 docconvert.py convert report.docx pdf
python3 docconvert.py pdf-text report.pdf
python3 tests/test_docconvert.py
```

Requires `libreoffice` and `pdftotext` (poppler) on PATH. MIT licensed.

Keywords: document conversion, docx to pdf, pdf to text, libreoffice
headless, AI agent tools, LLM token saving, offline converter.
