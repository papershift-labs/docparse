# docparse

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Extract structured text, tables, and metadata from PDF and DOCX files.

## Installation

```
pip install .
```

## Usage

```python
from docparse import PDFExtractor, DocxExtractor

pdf = PDFExtractor("invoice.pdf")
pages = pdf.extract_text()
tables = pdf.extract_tables()
meta = pdf.metadata()

docx = DocxExtractor("report.docx")
sections = docx.extract_sections()
```

## Features

* **PDF text extraction** with layout preservation
* **Table detection** and structured output
* **DOCX parsing** with heading hierarchy and style metadata
* **Metadata extraction** (author, dates, page count)

## Testing

```
pytest tests/
```

Developed by [Papershift Labs](https://papershiftlabs.com)
