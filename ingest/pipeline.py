
import pymupdf
from pathlib import Path


def parse_pdf(pdf_path):
    """Extract text and tables from a PDF."""
    doc = pymupdf.open(pdf_path)
    pages = []

    for page_number, page in enumerate(doc, start=1):
        text = page.get_text("text")

        # Extract tables
        tables = page.find_tables()
        table_text = ""

        for table in tables.tables:
            table_text += "\n" + str(table.extract())

        content = text + "\n" + table_text

        if content.strip():
            pages.append({
                "text": content,
                "metadata": {
                    "source": Path(pdf_path).name,
                    "page": page_number
                }
            })

    doc.close()
    return pages


def load_pdfs(folder="manuals"):
    documents = []

    for pdf_path in Path(folder).glob("*.pdf"):
        documents.extend(parse_pdf(pdf_path))

    return documents


def fixed_size_chunking(documents, chunk_size=1000, overlap=200):
    chunks = []

    for document in documents:
        text = document["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size

            chunks.append({
                "text": text[start:end],
                "metadata": {
                    **document["metadata"],
                    "strategy": "fixed_size"
                }
            })

            start += chunk_size - overlap

    return chunks


def heading_based_chunking(documents):
    chunks = []

    for document in documents:
        sections = document["text"].split("\n\n")

        for section in sections:
            section = section.strip()

            if len(section) > 50:
                chunks.append({
                    "text": section,
                    "metadata": {
                        **document["metadata"],
                        "strategy": "heading_based"
                    }
                })

    return chunks
