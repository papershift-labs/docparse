"""DOCX section and metadata extraction."""
from docx import Document


class DocxExtractor:
    def __init__(self, path: str):
        self.path = path
        self._doc = Document(path)

    def extract_sections(self) -> list[dict]:
        sections = []
        for para in self._doc.paragraphs:
            sections.append({
                "text": para.text,
                "style": para.style.name if para.style else None,
            })
        return sections

    def metadata(self) -> dict:
        props = self._doc.core_properties
        return {
            "author": props.author,
            "title": props.title,
            "created": str(props.created) if props.created else None,
            "modified": str(props.modified) if props.modified else None,
        }
