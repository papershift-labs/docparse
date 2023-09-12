import pytest
from docparse.pdf import PDFExtractor


def test_extractor_init():
    ext = PDFExtractor("nonexistent.pdf")
    assert ext.path == "nonexistent.pdf"
