from pathlib import Path

from llm_wiki_embeddings.vector_store import QdrantVectorStore
from llm_wiki_embeddings.wiki_loader import WikiDocument


class FakePoint:
    def __init__(self, score, payload):
        self.score = score
        self.payload = payload


class FakeQueryResponse:
    def __init__(self, points):
        self.points = points


class FakeQdrantClient:
    def __init__(self):
        self.recreated = None
        self.points = None

    def recreate_collection(self, collection_name, vectors_config):
        self.recreated = (collection_name, vectors_config)

    def upsert(self, collection_name, points):
        self.points = (collection_name, points)

    def query_points(self, collection_name, query, limit):
        return FakeQueryResponse(
            [
                FakePoint(
                    0.91,
                    {
                        "path": "wiki/LLM Wiki.md",
                        "title": "LLM Wiki",
                        "preview": "A compiled knowledge layer.",
                    },
                )
            ]
        )


def test_qdrant_vector_store_indexes_documents_with_payloads():
    client = FakeQdrantClient()
    store = QdrantVectorStore(client=client, collection_name="test_wiki")
    document = WikiDocument(
        path=Path("wiki/LLM Wiki.md"),
        title="LLM Wiki",
        text="A wiki page.",
        preview="A compiled knowledge layer.",
    )

    store.index_documents([document], [[0.1, 0.2, 0.3]])

    collection_name, vector_config = client.recreated
    assert collection_name == "test_wiki"
    assert vector_config.size == 3
    assert vector_config.distance.value == "Cosine"
    _, points = client.points
    assert points[0].vector == [0.1, 0.2, 0.3]
    assert points[0].payload == {
        "path": "wiki/LLM Wiki.md",
        "title": "LLM Wiki",
        "preview": "A compiled knowledge layer.",
    }


def test_qdrant_vector_store_search_returns_payload_scores():
    store = QdrantVectorStore(client=FakeQdrantClient(), collection_name="test_wiki")

    results = store.search([0.1, 0.2, 0.3], limit=1)

    assert results == [
        {
            "score": 0.91,
            "path": "wiki/LLM Wiki.md",
            "title": "LLM Wiki",
            "preview": "A compiled knowledge layer.",
        }
    ]
