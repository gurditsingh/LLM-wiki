from pathlib import Path

from llm_wiki_embeddings.search import SemanticSearchEngine
from llm_wiki_embeddings.wiki_loader import WikiDocument


class FakeEmbeddingClient:
    def __init__(self, embeddings):
        self.embeddings = embeddings

    def embed_text(self, text):
        return self.embeddings[text]


class FakeVectorStore:
    def __init__(self):
        self.indexed = []
        self.query_embedding = None

    def index_documents(self, documents, embeddings):
        self.indexed = list(zip(documents, embeddings))

    def search(self, query_embedding, limit):
        self.query_embedding = query_embedding
        return [
            {
                "score": 0.98,
                "path": "wiki/Semantic Search.md",
                "title": "Semantic Search",
                "preview": "Finds results by meaning.",
            },
            {
                "score": 0.74,
                "path": "wiki/Vector Embeddings.md",
                "title": "Vector Embeddings",
                "preview": "Represents text as vectors.",
            },
        ][:limit]


def test_semantic_search_indexes_documents_and_returns_ranked_results():
    documents = [
        WikiDocument(
            path=Path("wiki/Semantic Search.md"),
            title="Semantic Search",
            text="semantic search text",
            preview="Finds results by meaning.",
        ),
        WikiDocument(
            path=Path("wiki/Vector Embeddings.md"),
            title="Vector Embeddings",
            text="vector embedding text",
            preview="Represents text as vectors.",
        ),
    ]
    embedding_client = FakeEmbeddingClient(
        {
            "semantic search text": [1.0, 0.0],
            "vector embedding text": [0.0, 1.0],
            "meaning based search": [1.0, 0.0],
        }
    )
    vector_store = FakeVectorStore()
    engine = SemanticSearchEngine(
        documents=documents,
        embedding_client=embedding_client,
        vector_store=vector_store,
    )

    results = engine.search("meaning based search", limit=2)

    assert [embedding for _, embedding in vector_store.indexed] == [
        [1.0, 0.0],
        [0.0, 1.0],
    ]
    assert vector_store.query_embedding == [1.0, 0.0]
    assert [result.title for result in results] == [
        "Semantic Search",
        "Vector Embeddings",
    ]
    assert results[0].score == 0.98
