from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from llm_wiki_embeddings.ollama_client import OllamaEmbeddingClient
from llm_wiki_embeddings.vector_store import QdrantVectorStore
from llm_wiki_embeddings.wiki_loader import WikiDocument, load_default_documents


@dataclass(frozen=True)
class SearchResult:
    rank: int
    score: float
    path: str
    title: str
    preview: str


class SemanticSearchEngine:
    def __init__(
        self,
        documents: list[WikiDocument],
        embedding_client,
        vector_store,
    ) -> None:
        self.documents = documents
        self.embedding_client = embedding_client
        self.vector_store = vector_store

    def search(self, query: str, limit: int = 3) -> list[SearchResult]:
        document_embeddings = [
            self.embedding_client.embed_text(document.text) for document in self.documents
        ]
        self.vector_store.index_documents(self.documents, document_embeddings)
        query_embedding = self.embedding_client.embed_text(query)
        matches = self.vector_store.search(query_embedding, limit=limit)

        return [
            SearchResult(
                rank=index,
                score=match["score"],
                path=match["path"],
                title=match["title"],
                preview=match["preview"],
            )
            for index, match in enumerate(matches, start=1)
        ]


def search_wiki(
    query: str,
    repo_root: Path | str = Path("."),
    limit: int = 3,
) -> list[SearchResult]:
    documents = load_default_documents(repo_root)
    engine = SemanticSearchEngine(
        documents=documents,
        embedding_client=OllamaEmbeddingClient(),
        vector_store=QdrantVectorStore(),
    )
    return engine.search(query, limit=limit)
