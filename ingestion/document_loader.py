
from pathlib import Path

import pymupdf
from docx import Document


def load_pdf(file_path):

    file_path = Path(file_path)
    documents = []

    with pymupdf.open(file_path) as pdf:

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text", sort=True)

            if not text.strip():
                continue

            documents.append({
                "text": text,
                "metadata": {
                    "source": file_path.name,
                    "file_type": "pdf",
                    "page": page_number
                }
            })

    return documents


def load_docx(file_path):

    file_path = Path(file_path)

    document = Document(file_path)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    # Extract table content
    for table in document.tables:

        for row in table.rows:

            cells = [
                cell.text.strip()
                for cell in row.cells
            ]

            paragraphs.append(" | ".join(cells))

    text = "\n\n".join(paragraphs)

    if not text.strip():
        return []

    return [{
        "text": text,
        "metadata": {
            "source": file_path.name,
            "file_type": "docx",
            "page": None
        }
    }]


def load_txt(file_path):

    file_path = Path(file_path)

    text = file_path.read_text(
        encoding="utf-8-sig"
    )

    if not text.strip():
        return []

    return [{
        "text": text,
        "metadata": {
            "source": file_path.name,
            "file_type": "txt",
            "page": None
        }
    }]


def load_document(file_path):

    file_path = Path(file_path)

    extension = file_path.suffix.lower()

    if extension == ".pdf":

        return load_pdf(file_path)

    elif extension == ".docx":

        return load_docx(file_path)

    elif extension == ".txt":

        return load_txt(file_path)

    else:

        raise ValueError(
            f"Unsupported file type: {extension}"
        )
