from fastapi import APIRouter
from pydantic import BaseModel

from app.services.embedding_service import generate_embeddings
from app.services.qdrant_service import search_embeddings
from app.services.llm_service import generate_answer
from app.services.redis_service import get_history, save_message

router = APIRouter()


class SearchRequest(BaseModel):
    session_id: str
    question: str


@router.post("/search")
async def search(request: SearchRequest):
    # Get previous conversation
    history = get_history(request.session_id)
    history_text = "\n".join(history)

    # Save current user message
    save_message(
        request.session_id,
        "User",
        request.question
    )

    # Generate embedding
    embedding = generate_embeddings([request.question])[0]

    # Search Qdrant
    results = search_embeddings(embedding)

    # Build context from retrieved chunks
    context = "\n\n".join(
        point.payload["chunk"]
        for point in results.points
    )

    # Generate answer
    answer = generate_answer(
        question=request.question,
        context=f"""
Previous Conversation:
{history_text}

Relevant Context:
{context}
"""
    )

    # Save assistant response
    save_message(
        request.session_id,
        "Assistant",
        answer
    )

    return {
        "answer": answer
    }