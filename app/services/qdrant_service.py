from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from qdrant_client.models import PointStruct
from uuid import uuid4


client = QdrantClient(host="localhost", port=6333)

def create_collection():
    client.recreate_collection(
        collection_name="cv_documents",
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )

def store_embeddings(
    embeddings: list[list[float]],
    chunks: list[str],
    filename: str
):
    points = []

    for index, (embedding, chunk) in enumerate(zip(embeddings, chunks)):
        points.append(
            PointStruct(
                id=str(uuid4()),
                vector=embedding,
                payload={
                    "filename": filename,
                    "chunk_index": index,
                    "chunk": chunk
                }
            )
        )

    client.upsert(
        collection_name="cv_documents",
        points=points
    )

def search_embeddings(
    query_embedding: list[float],
    limit: int = 3
):
    results = client.query_points(
        collection_name="cv_documents",
        query=query_embedding,
        limit=limit
    )

    return results