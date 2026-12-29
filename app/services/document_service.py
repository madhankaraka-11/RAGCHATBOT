
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
def extract_pdf_text(file_path:str):
    reader=PdfReader(file_path)
    extaract_text=""
    for page in reader.pages:
        text=page.extract_text()
        if text:
            extaract_text+=text+"\n"
    return extaract_text

def split_text(text:str):
    splitters=RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n","\n"," "]
    )
    chunks=splitters.split_text(text)
    return chunks
    