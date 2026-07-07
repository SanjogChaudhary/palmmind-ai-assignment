from fastapi import APIRouter, UploadFile, File, Query, HTTPException
import shutil

from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import chunk_text, sentence_chunk
from app.services.embedding_service import generate_embeddings
from app.services.qdrant_service import create_collection, store_embeddings

from app.database.db import SessionLocal
from app.database.crud import create_document, create_chunks

router = APIRouter()


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    strategy: str = Query("fixed")
):
    file_path = f"uploads/{file.filename}"

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text based on file type
    if file.filename.lower().endswith(".pdf"):
        text = extract_text_from_pdf(file_path)

    elif file.filename.lower().endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    else:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported."
        )

    # Apply chunking strategy
    if strategy == "fixed":
        chunks = chunk_text(text)
    elif strategy == "sentence":
        chunks = sentence_chunk(text)
    else:
        raise HTTPException(
            status_code=400,
            detail="Strategy must be 'fixed' or 'sentence'."
        )

    # Save metadata to SQLite
    db = SessionLocal()

    document = create_document(
        db=db,
        filename=file.filename
    )

    create_chunks(
        db=db,
        document_id=document.id,
        chunks=chunks
    )

    db.close()

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Store embeddings in Qdrant
    create_collection()

    store_embeddings(
        embeddings=embeddings,
        chunks=chunks,
        filename=file.filename
    )

    return {
        "message": "File uploaded successfully!",
        "filename": file.filename,
        "characters_extracted": len(text),
        "chunks_created": len(chunks),
        "embeddings_created": len(embeddings)
    }