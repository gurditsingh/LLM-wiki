from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from uuid import NAMESPACE_URL, uuid5

from llm_wiki_embeddings.wiki_loader import WikiDocument


@dataclass(frozen=True)
class _FallbackDistance:
    value: str = "Cosine"


class _FallbackDistanceEnum:
    COSINE = _FallbackDistance()


@dataclass(frozen=True)
class _FallbackVectorParams:
    size: int
    distance: _FallbackDistance


@dataclass(frozen=True)
class _FallbackPointStruct:
    id: str
    vector: list[float]
    payload: dict[str, str]


def _qdrant_models():
    try:
        from qdrant_client.models import Distance, PointStruct, VectorParams

        return Distance, PointStruct, VectorParams
    except ModuleNotFoundError:
        return _FallbackDistanceEnum, _FallbackPointStruct, _FallbackVectorParams


class QdrantVectorStore:
    def __init__(
        self,
        client: Any | None = None,
        collection_name: str = "llm_wiki_phase1",
    ) -> None:
        self.client = client or self._create_local_client()
        self.collection_name = collection_name

    def index_documents(
        self,
        documents: list[WikiDocument],
        embeddings: list[list[float]],
    ) -> None:
        if len(documents) != len(embeddings):
            raise ValueError("Documents and embeddings must have the same length")
        if not embeddings:
            raise ValueError("At least one embedding is required")

        Distance, PointStruct, VectorParams = _qdrant_models()
        vector_size = len(embeddings[0])
        self.client.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
        )

        points = [
            PointStruct(
                id=str(uuid5(NAMESPACE_URL, str(document.path))),
                vector=embedding,
                payload={
                    "path": str(document.path),
                    "title": document.title,
                    "preview": document.preview,
                },
            )
            for document, embedding in zip(documents, embeddings)
        ]
        self.client.upsert(collection_name=self.collection_name, points=points)

    def search(self, query_embedding: list[float], limit: int = 3) -> list[dict[str, Any]]:
        if hasattr(self.client, "query_points"):
            response = self.client.query_points(
                collection_name=self.collection_name,
                query=query_embedding,
                limit=limit,
            )
            points = response.points
        else:
            points = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=limit,
            )

        return [
            {
                "score": float(point.score),
                "path": point.payload["path"],
                "title": point.payload["title"],
                "preview": point.payload["preview"],
            }
            for point in points
        ]

    def _create_local_client(self):
        try:
            from qdrant_client import QdrantClient
        except ModuleNotFoundError as exc:
            raise RuntimeError(
                "qdrant-client is not installed. Run: python3 -m pip install -e '.[dev]'"
            ) from exc

        return QdrantClient(":memory:")
