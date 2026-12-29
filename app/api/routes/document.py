
from fastapi import APIRouter, HTTPException, Depends, UploadFile, File
from sqlalchemy.orm import Session
from pathlib import Path
import uuid

from app.core.database import get_db
from app.models.document import Document
from app.schemas.documents import Documentcreate, DocumentResponse

from app.services.document_service import extract_pdf_text, split_text
from app.services.embedding_service import create_embeddings
from app.services.vector_service import store_embeddings


router = APIRouter(
    prefix="/documents",
    tags=["Document"]
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


# CREATE DOCUMENT
@router.post("/", response_model=DocumentResponse)
def create_document(
    data: Documentcreate,
    db: Session = Depends(get_db)
):
    new_document = Document(
        name=data.name,
        description=data.description
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return new_document


# GET ALL DOCUMENTS
@router.get("/", response_model=list[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    return db.query(Document).all()


# GET DOCUMENT BY ID
@router.get("/{document_id}", response_model=DocumentResponse)
def get_document_by_id(
    document_id: int,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document ID not found!"
        )

    return document


# UPDATE DOCUMENT
@router.put("/{document_id}", response_model=DocumentResponse)
def update_document(
    document_id: int,
    data: Documentcreate,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Cannot update document!"
        )

    document.name = data.name
    document.description = data.description

    db.commit()
    db.refresh(document)

    return document


# DELETE DOCUMENT
@router.delete("/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found!"
        )

    db.delete(document)
    db.commit()

    return {
        "message": "Document deleted successfully!"
    }


# UPLOAD AND PROCESS DOCUMENT
@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    allowed_extensions = {".pdf", ".txt"}

    file_extension = Path(file.filename).suffix.lower()

    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are allowed!"
        )

    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = UPLOAD_DIR / unique_filename

    try:

        # 1. Read uploaded file
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty!"
            )

        # 2. Save file
        with open(file_path, "wb") as f:
            f.write(content)

        # 3. Extract text
        if file_extension == ".pdf":
            extracted_text = extract_pdf_text(str(file_path))
        else:
            extracted_text = content.decode("utf-8")

        if not extracted_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in document!"
            )

        # 4. Split text into chunks
        chunks = split_text(extracted_text)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No text chunks generated!"
            )

        # 5. Generate embeddings
        embeddings = create_embeddings(chunks)

        # 6. Store embeddings in ChromaDB
        store_embeddings(
            chunks,
            embeddings,
            document_id=unique_filename
        )

        return {
            "message": "Document uploaded and processed successfully!",
            "filename": unique_filename,
            "file_type": file_extension,
            "total_chunks": len(chunks)
        }

    except HTTPException:
        raise

    except Exception as e:
        # Remove partially processed file on failure
        if file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        await file.close()
