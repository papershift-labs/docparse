"""PDF text and table extraction."""
import pdfplumber


class PDFExtractor:
    def __init__(self, path: str):
        self.path = path
        self._pdf = None

    def _open(self):
        if self._pdf is None:
            self._pdf = pdfplumber.open(self.path)
        return self._pdf

    def extract_text(self) -> list[str]:
        pdf = self._open()
        return [page.extract_text() or "" for page in pdf.pages]

    def extract_tables(self) -> list[list[list[str]]]:
        pdf = self._open()
        tables = []
        for page in pdf.pages:
            tables.extend(page.extract_tables())
        return tables

    def metadata(self) -> dict:
        pdf = self._open()
        return {"pages": len(pdf.pages), **(pdf.metadata or {})}

    def close(self):
        if self._pdf:
            self._pdf.close()
            self._pdf = None

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()
