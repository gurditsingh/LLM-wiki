import json
from urllib.error import HTTPError, URLError

import pytest

from llm_wiki_embeddings.ollama_client import (
    OllamaEmbeddingClient,
    OllamaEmbeddingError,
)


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


def test_embed_text_posts_to_ollama_embeddings_api():
    calls = []

    def fake_urlopen(request, timeout):
        calls.append((request, timeout))
        return FakeResponse({"embedding": [0.1, 0.2, 0.3]})

    client = OllamaEmbeddingClient(
        model="nomic-embed-text:latest",
        base_url="http://localhost:11434",
        urlopen=fake_urlopen,
    )

    embedding = client.embed_text("What is semantic search?")

    assert embedding == [0.1, 0.2, 0.3]
    request, timeout = calls[0]
    assert request.full_url == "http://localhost:11434/api/embeddings"
    assert timeout == 30.0
    assert json.loads(request.data.decode("utf-8")) == {
        "model": "nomic-embed-text:latest",
        "prompt": "What is semantic search?",
    }


def test_embed_text_rejects_malformed_ollama_response():
    client = OllamaEmbeddingClient(urlopen=lambda request, timeout: FakeResponse({}))

    with pytest.raises(OllamaEmbeddingError, match="did not return an embedding"):
        client.embed_text("bad response")


def test_embed_text_explains_connection_failures():
    def fake_urlopen(request, timeout):
        raise URLError("connection refused")

    client = OllamaEmbeddingClient(urlopen=fake_urlopen)

    with pytest.raises(OllamaEmbeddingError, match="ollama serve"):
        client.embed_text("hello")


def test_embed_text_explains_missing_model_errors():
    def fake_urlopen(request, timeout):
        raise HTTPError(
            url=request.full_url,
            code=404,
            msg="not found",
            hdrs=None,
            fp=None,
        )

    client = OllamaEmbeddingClient(urlopen=fake_urlopen)

    with pytest.raises(OllamaEmbeddingError, match="ollama pull nomic-embed-text:latest"):
        client.embed_text("hello")
