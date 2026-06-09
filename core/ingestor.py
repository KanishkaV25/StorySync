from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
import PyPDF2
import docx

# =========================
# CONFIG
# =========================

CHUNK_SIZE = 3000
CHUNK_OVERLAP = 300

# =========================
# FILE READERS
# =========================

def read_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def read_pdf(path: str) -> str:
    text = ""

    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def read_docx(path: str) -> str:
    document = docx.Document(path)

    text = "\n".join(
        paragraph.text
        for paragraph in document.paragraphs
    )

    return text


# =========================
# MAIN LOADER
# =========================

def load_document(path: str) -> str:
    """
    Reads TXT, PDF or DOCX.
    Returns raw text.
    """

    extension = Path(path).suffix.lower()

    if extension == ".txt":
        return read_txt(path)

    elif extension == ".pdf":
        return read_pdf(path)

    elif extension == ".docx":
        return read_docx(path)

    else:
        raise ValueError(
            f"Unsupported file type: {extension}"
        )


# =========================
# CHUNKER
# =========================

def chunk_document(text: str):
    """
    Splits text into chunks.
    Returns:
    [
        {
            "chunk_id": 0,
            "text": "...",
            "char_count": 1450
        }
    ]
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    raw_chunks = splitter.split_text(text)

    chunks = []

    for i, chunk in enumerate(raw_chunks):
        chunks.append(
            {
                "chunk_id": i,
                "text": chunk,
                "char_count": len(chunk)
            }
        )

    return chunks