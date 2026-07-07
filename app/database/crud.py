from sqlalchemy.orm import Session

from app.database.models import Document, Chunk


def create_document(db: Session, filename: str):
    document = Document(filename=filename)
    db.add(document)
    db.commit()
    db.refresh(document)
    return document


def create_chunks(db: Session, document_id: int, chunks: list[str]):
    for index, chunk in enumerate(chunks):
        db.add(
            Chunk(
                document_id=document_id,
                chunk_index=index,
                chunk_text=chunk
            )
        )

    db.commit()