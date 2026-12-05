# extract.py - turns a PDF or DOCX file into plain text.
from pypdf import PdfReader
from docx import Document

def extract_text(path, ext):
    if ext == "pdf":
        reader = PdfReader(path)
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    doc = Document(path)
    lines = [p.text for p in doc.paragraphs]
    for table in doc.tables:                      # skills are often inside tables
        for row in table.rows:
            lines.append(" ".join(cell.text for cell in row.cells))
    return "\n".join(lines)
