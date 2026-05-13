import fitz
from pptx import Presentation
from rag.vector_store import save_chunks
from langchain.text_splitter import RecursiveCharacterTextSplitter

def parse_pdf(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def parse_ppt(file_path):
    prs = Presentation(file_path)
    text = ""

    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"

    return text

def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    return splitter.split_text(text)

def process_document(filename, content):
    with open(filename, "wb") as f:
        f.write(content)

    if filename.endswith(".pdf"):
        text = parse_pdf(filename)
    elif filename.endswith(".pptx"):
        text = parse_ppt(filename)
    else:
        text = "Unsupported file"

    chunks = chunk_text(text)
    save_chunks(chunks)

    return {
        "status": "success",
        "chunks": len(chunks),
        "preview": text[:1000]
    }