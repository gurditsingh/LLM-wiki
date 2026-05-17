# Ollama Embeddings Phase 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a small package-style Python project that embeds three wiki markdown files with local Ollama, stores them in local in-memory Qdrant, and performs semantic search with cosine similarity.

**Architecture:** The package lives under `src/llm_wiki_embeddings/` and separates file loading, Ollama HTTP calls, cosine similarity, Qdrant vector storage, search orchestration, and CLI output. Automated tests use fake embedding and Qdrant clients so they do not require Ollama or a Qdrant server. Live Ollama verification is a documented manual step.

**Tech Stack:** Python 3.11+, standard library HTTP via `urllib.request`, `qdrant-client` in local in-memory mode, `pytest`, package metadata in `pyproject.toml`, console script entry point `llm-wiki-search`.

---

## File Structure

- Create `pyproject.toml`: package metadata, pytest configuration, console script, editable install support.
- Create `src/llm_wiki_embeddings/__init__.py`: package exports and version.
- Create `src/llm_wiki_embeddings/wiki_loader.py`: default wiki file list, `WikiDocument` dataclass, title extraction, preview extraction, document loading.
- Create `src/llm_wiki_embeddings/similarity.py`: cosine similarity and vector validation.
- Create `src/llm_wiki_embeddings/ollama_client.py`: local Ollama embedding client and setup-friendly exceptions.
- Create `src/llm_wiki_embeddings/vector_store.py`: local in-memory Qdrant indexing and search wrapper.
- Create `src/llm_wiki_embeddings/search.py`: `SearchResult` dataclass and search orchestration.
- Create `src/llm_wiki_embeddings/cli.py`: `argparse` CLI and user-friendly output/errors.
- Create `tests/test_wiki_loader.py`: document loading tests.
- Create `tests/test_similarity.py`: cosine similarity tests.
- Create `tests/test_search.py`: ranking tests using fake embeddings.
- Create `tests/test_ollama_client.py`: Ollama response parsing and friendly error tests without live Ollama.
- Create `tests/test_vector_store.py`: Qdrant wrapper tests using a fake client.
- Create `tests/test_cli.py`: CLI output and error behavior tests.
- Modify `README.md`: add Phase 1 setup, test, and manual Ollama verification commands.

---

### Task 1: Package Scaffold

**Files:**
- Create: `pyproject.toml`
- Create: `src/llm_wiki_embeddings/__init__.py`

- [ ] **Step 1: Create package metadata**

Write `pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "llm-wiki-embeddings"
version = "0.1.0"
description = "Phase 1 learning lab for local Ollama embeddings over selected wiki pages."
readme = "README.md"
requires-python = ">=3.11"
dependencies = []

[project.optional-dependencies]
dev = ["pytest>=8"]

[project.scripts]
llm-wiki-search = "llm_wiki_embeddings.cli:main"

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
```

- [ ] **Step 2: Create package initializer**

Write `src/llm_wiki_embeddings/__init__.py`:

```python
"""Local Ollama embedding utilities for the LLM wiki learning lab."""

__version__ = "0.1.0"
```

- [ ] **Step 3: Verify package metadata parses**

Run:

```bash
python3 -m pip install -e ".[dev]"
```

Expected: install succeeds and reports `llm-wiki-embeddings` and `pytest`.

- [ ] **Step 4: Commit scaffold**

```bash
git add pyproject.toml src/llm_wiki_embeddings/__init__.py
git commit -m "chore: scaffold embeddings package"
```

---

### Task 2: Wiki Loader

**Files:**
- Create: `src/llm_wiki_embeddings/wiki_loader.py`
- Test: `tests/test_wiki_loader.py`

- [ ] **Step 1: Write failing wiki loader tests**

Write `tests/test_wiki_loader.py`:

```python
from pathlib import Path

import pytest

from llm_wiki_embeddings.wiki_loader import (
    DEFAULT_WIKI_FILES,
    WikiDocument,
    load_default_documents,
    load_wiki_document,
)


def test_default_wiki_files_include_llm_wiki_page():
    assert DEFAULT_WIKI_FILES == (
        Path("wiki/LLM Wiki.md"),
        Path("wiki/Vector Embeddings.md"),
        Path("wiki/Semantic Search.md"),
    )


def test_load_wiki_document_extracts_title_and_preview(tmp_path):
    page = tmp_path / "Example.md"
    page.write_text(
        "# Example Title\n\n"
        "## Summary\n\n"
        "This is the first useful sentence.\n\n"
        "More detail follows.",
        encoding="utf-8",
    )

    document = load_wiki_document(page)

    assert document == WikiDocument(
        path=page,
        title="Example Title",
        text=page.read_text(encoding="utf-8"),
        preview="This is the first useful sentence.",
    )


def test_load_wiki_document_uses_filename_when_heading_missing(tmp_path):
    page = tmp_path / "No Heading.md"
    page.write_text("Plain text only.", encoding="utf-8")

    document = load_wiki_document(page)

    assert document.title == "No Heading"
    assert document.preview == "Plain text only."


def test_load_wiki_document_raises_clear_error_for_missing_file(tmp_path):
    missing = tmp_path / "Missing.md"

    with pytest.raises(FileNotFoundError, match="Missing wiki file"):
        load_wiki_document(missing)


def test_load_default_documents_loads_expected_files_from_repo_root(tmp_path):
    wiki_dir = tmp_path / "wiki"
    wiki_dir.mkdir()
    for relative_path in DEFAULT_WIKI_FILES:
        page = tmp_path / relative_path
        page.write_text(f"# {relative_path.stem}\n\nContent for {relative_path.stem}.", encoding="utf-8")

    documents = load_default_documents(tmp_path)

    assert [document.path.relative_to(tmp_path) for document in documents] == list(DEFAULT_WIKI_FILES)
    assert [document.title for document in documents] == [
        "LLM Wiki",
        "Vector Embeddings",
        "Semantic Search",
    ]
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```bash
pytest tests/test_wiki_loader.py -v
```

Expected: FAIL with import error for `llm_wiki_embeddings.wiki_loader`.

- [ ] **Step 3: Implement wiki loader**

Write `src/llm_wiki_embeddings/wiki_loader.py`:

```python
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


DEFAULT_WIKI_FILES = (
    Path("wiki/LLM Wiki.md"),
    Path("wiki/Vector Embeddings.md"),
    Path("wiki/Semantic Search.md"),
)


@dataclass(frozen=True)
class WikiDocument:
    path: Path
    title: str
    text: str
    preview: str


def load_default_documents(repo_root: Path | str = Path(".")) -> list[WikiDocument]:
    root = Path(repo_root)
    return [load_wiki_document(root / relative_path) for relative_path in DEFAULT_WIKI_FILES]


def load_wiki_document(path: Path | str) -> WikiDocument:
    document_path = Path(path)
    if not document_path.exists():
        raise FileNotFoundError(f"Missing wiki file: {document_path}")

    text = document_path.read_text(encoding="utf-8")
    return WikiDocument(
        path=document_path,
        title=_extract_title(text, document_path),
        text=text,
        preview=_extract_preview(text),
    )


def _extract_title(text: str, path: Path) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped.removeprefix("# ").strip()
    return path.stem


def _extract_preview(text: str, max_length: int = 180) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if len(stripped) <= max_length:
            return stripped
        return stripped[: max_length - 3].rstrip() + "..."
    return ""
```

- [ ] **Step 4: Run tests to verify pass**

Run:

```bash
pytest tests/test_wiki_loader.py -v
```

Expected: PASS.

- [ ] **Step 5: Commit wiki loader**

```bash
git add src/llm_wiki_embeddings/wiki_loader.py tests/test_wiki_loader.py
git commit -m "feat: load selected wiki documents"
```

---

### Task 3: Cosine Similarity

**Files:**
- Create: `src/llm_wiki_embeddings/similarity.py`
- Test: `tests/test_similarity.py`

- [ ] **Step 1: Write failing similarity tests**

Write `tests/test_similarity.py`:

```python
import math

import pytest

from llm_wiki_embeddings.similarity import cosine_similarity


def test_cosine_similarity_returns_one_for_same_direction():
    assert cosine_similarity([1.0, 2.0, 3.0], [1.0, 2.0, 3.0]) == pytest.approx(1.0)


def test_cosine_similarity_returns_zero_for_orthogonal_vectors():
    assert cosine_similarity([1.0, 0.0], [0.0, 1.0]) == pytest.approx(0.0)


def test_cosine_similarity_returns_negative_for_opposite_vectors():
    assert cosine_similarity([1.0, 0.0], [-1.0, 0.0]) == pytest.approx(-1.0)


def test_cosine_similarity_rejects_empty_vectors():
    with pytest.raises(ValueError, match="Vectors must not be empty"):
        cosine_similarity([], [])


def test_cosine_similarity_rejects_mismatched_dimensions():
    with pytest.raises(ValueError, match="same dimensions"):
        cosine_similarity([1.0, 2.0], [1.0])


def test_cosine_similarity_rejects_zero_magnitude_vectors():
    with pytest.raises(ValueError, match="zero magnitude"):
        cosine_similarity([0.0, 0.0], [1.0, 2.0])


def test_cosine_similarity_rejects_non_finite_values():
    with pytest.raises(ValueError, match="finite numbers"):
        cosine_similarity([1.0, math.nan], [1.0, 2.0])
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```bash
pytest tests/test_similarity.py -v
```

Expected: FAIL with import error for `llm_wiki_embeddings.similarity`.

- [ ] **Step 3: Implement similarity**

Write `src/llm_wiki_embeddings/similarity.py`:

```python
from __future__ import annotations

import math
from collections.abc import Sequence


def cosine_similarity(left: Sequence[float], right: Sequence[float]) -> float:
    _validate_vectors(left, right)

    dot_product = sum(a * b for a, b in zip(left, right, strict=True))
    left_magnitude = math.sqrt(sum(value * value for value in left))
    right_magnitude = math.sqrt(sum(value * value for value in right))

    if left_magnitude == 0 or right_magnitude == 0:
        raise ValueError("Vectors must not have zero magnitude")

    return dot_product / (left_magnitude * right_magnitude)


def _validate_vectors(left: Sequence[float], right: Sequence[float]) -> None:
    if not left or not right:
        raise ValueError("Vectors must not be empty")
    if len(left) != len(right):
        raise ValueError("Vectors must have the same dimensions")
    if not all(math.isfinite(value) for value in (*left, *right)):
        raise ValueError("Vectors must contain only finite numbers")
```

- [ ] **Step 4: Run tests to verify pass**

Run:

```bash
pytest tests/test_similarity.py -v
```

Expected: PASS.

- [ ] **Step 5: Commit similarity**

```bash
git add src/llm_wiki_embeddings/similarity.py tests/test_similarity.py
git commit -m "feat: add cosine similarity"
```

---

### Task 4: Search Orchestration

**Files:**
- Create: `src/llm_wiki_embeddings/search.py`
- Test: `tests/test_search.py`

- [ ] **Step 1: Write failing search tests**

Write `tests/test_search.py`:

```python
from pathlib import Path

from llm_wiki_embeddings.search import EmbeddingClient, SearchResult, search_documents
from llm_wiki_embeddings.wiki_loader import WikiDocument


class FakeEmbeddingClient:
    def __init__(self, vectors: dict[str, list[float]]):
        self.vectors = vectors
        self.inputs: list[str] = []

    def embed(self, text: str) -> list[float]:
        self.inputs.append(text)
        return self.vectors[text]


def test_search_documents_ranks_results_by_similarity():
    documents = [
        WikiDocument(Path("wiki/LLM Wiki.md"), "LLM Wiki", "wiki content", "wiki preview"),
        WikiDocument(Path("wiki/Vector Embeddings.md"), "Vector Embeddings", "embedding content", "embedding preview"),
        WikiDocument(Path("wiki/Semantic Search.md"), "Semantic Search", "search content", "search preview"),
    ]
    client = FakeEmbeddingClient(
        {
            "meaning query": [1.0, 0.0],
            "wiki content": [0.0, 1.0],
            "embedding content": [0.8, 0.2],
            "search content": [1.0, 0.0],
        }
    )

    results = search_documents("meaning query", documents, client)

    assert results == [
        SearchResult(document=documents[2], score=1.0),
        SearchResult(document=documents[1], score=0.9701425001453318),
        SearchResult(document=documents[0], score=0.0),
    ]
    assert client.inputs == [
        "meaning query",
        "wiki content",
        "embedding content",
        "search content",
    ]


def test_search_documents_honors_limit():
    documents = [
        WikiDocument(Path("a.md"), "A", "a", "a"),
        WikiDocument(Path("b.md"), "B", "b", "b"),
    ]
    client = FakeEmbeddingClient(
        {
            "query": [1.0, 0.0],
            "a": [1.0, 0.0],
            "b": [0.0, 1.0],
        }
    )

    results = search_documents("query", documents, client, limit=1)

    assert results == [SearchResult(document=documents[0], score=1.0)]
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```bash
pytest tests/test_search.py -v
```

Expected: FAIL with import error for `llm_wiki_embeddings.search`.

- [ ] **Step 3: Implement search orchestration**

Write `src/llm_wiki_embeddings/search.py`:

```python
from __future__ import annotations

from collections.abc import Protocol, Sequence
from dataclasses import dataclass

from llm_wiki_embeddings.similarity import cosine_similarity
from llm_wiki_embeddings.wiki_loader import WikiDocument


class EmbeddingClient(Protocol):
    def embed(self, text: str) -> list[float]:
        """Return an embedding vector for text."""


@dataclass(frozen=True)
class SearchResult:
    document: WikiDocument
    score: float


def search_documents(
    query: str,
    documents: Sequence[WikiDocument],
    embedding_client: EmbeddingClient,
    limit: int = 3,
) -> list[SearchResult]:
    query_embedding = embedding_client.embed(query)
    results = [
        SearchResult(
            document=document,
            score=cosine_similarity(query_embedding, embedding_client.embed(document.text)),
        )
        for document in documents
    ]

    return sorted(results, key=lambda result: result.score, reverse=True)[:limit]
```

- [ ] **Step 4: Run tests to verify pass**

Run:

```bash
pytest tests/test_search.py -v
```

Expected: PASS.

- [ ] **Step 5: Commit search orchestration**

```bash
git add src/llm_wiki_embeddings/search.py tests/test_search.py
git commit -m "feat: rank documents by embedding similarity"
```

---

### Task 5: Ollama Client

**Files:**
- Create: `src/llm_wiki_embeddings/ollama_client.py`
- Test: `tests/test_ollama_client.py`

- [ ] **Step 1: Write failing Ollama client tests**

Write `tests/test_ollama_client.py`:

```python
import json
from urllib.error import HTTPError, URLError

import pytest

from llm_wiki_embeddings.ollama_client import (
    OllamaEmbeddingClient,
    OllamaEmbeddingError,
    _parse_embedding_response,
)


class FakeResponse:
    def __init__(self, body: str):
        self.body = body.encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        return False

    def read(self):
        return self.body


def test_parse_embedding_response_returns_float_vector():
    raw_body = json.dumps({"embedding": [1, 2.5, -3]})

    assert _parse_embedding_response(raw_body) == [1.0, 2.5, -3.0]


def test_parse_embedding_response_rejects_invalid_json():
    with pytest.raises(OllamaEmbeddingError, match="invalid JSON"):
        _parse_embedding_response("{")


def test_parse_embedding_response_rejects_empty_embedding():
    with pytest.raises(OllamaEmbeddingError, match="empty or malformed embedding"):
        _parse_embedding_response(json.dumps({"embedding": []}))


def test_parse_embedding_response_rejects_non_numeric_values():
    with pytest.raises(OllamaEmbeddingError, match="non-numeric"):
        _parse_embedding_response(json.dumps({"embedding": [1.0, "bad"]}))


def test_embed_posts_to_ollama_and_parses_response(monkeypatch):
    captured = {}

    def fake_urlopen(request, timeout):
        captured["url"] = request.full_url
        captured["timeout"] = timeout
        captured["body"] = json.loads(request.data.decode("utf-8"))
        return FakeResponse(json.dumps({"embedding": [0.1, 0.2]}))

    monkeypatch.setattr("llm_wiki_embeddings.ollama_client.urlopen", fake_urlopen)

    client = OllamaEmbeddingClient(model="demo-model", timeout_seconds=2.0)

    assert client.embed("hello") == [0.1, 0.2]
    assert captured == {
        "url": "http://localhost:11434/api/embeddings",
        "timeout": 2.0,
        "body": {"model": "demo-model", "prompt": "hello"},
    }


def test_embed_wraps_connection_error(monkeypatch):
    def fake_urlopen(request, timeout):
        raise URLError("connection refused")

    monkeypatch.setattr("llm_wiki_embeddings.ollama_client.urlopen", fake_urlopen)

    with pytest.raises(OllamaEmbeddingError, match="ollama serve"):
        OllamaEmbeddingClient().embed("hello")


def test_embed_wraps_missing_model_error(monkeypatch):
    def fake_urlopen(request, timeout):
        raise HTTPError(
            url=request.full_url,
            code=404,
            msg="Not Found",
            hdrs=None,
            fp=FakeResponse('{"error":"model not found"}'),
        )

    monkeypatch.setattr("llm_wiki_embeddings.ollama_client.urlopen", fake_urlopen)

    with pytest.raises(OllamaEmbeddingError, match="ollama pull nomic-embed-text:latest"):
        OllamaEmbeddingClient().embed("hello")
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```bash
pytest tests/test_ollama_client.py -v
```

Expected: FAIL with import error for `llm_wiki_embeddings.ollama_client`.

- [ ] **Step 3: Implement Ollama client**

Write `src/llm_wiki_embeddings/ollama_client.py`:

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


DEFAULT_MODEL = "nomic-embed-text:latest"
DEFAULT_OLLAMA_URL = "http://localhost:11434/api/embeddings"


class OllamaEmbeddingError(RuntimeError):
    """Raised when local Ollama cannot return a usable embedding."""


@dataclass(frozen=True)
class OllamaEmbeddingClient:
    model: str = DEFAULT_MODEL
    url: str = DEFAULT_OLLAMA_URL
    timeout_seconds: float = 30.0

    def embed(self, text: str) -> list[float]:
        payload = json.dumps({"model": self.model, "prompt": text}).encode("utf-8")
        request = Request(
            self.url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout_seconds) as response:
                raw_body = response.read().decode("utf-8")
        except HTTPError as exc:
            raise OllamaEmbeddingError(_http_error_message(exc)) from exc
        except URLError as exc:
            raise OllamaEmbeddingError(
                "Could not connect to Ollama. Start it with `ollama serve` and try again."
            ) from exc

        return _parse_embedding_response(raw_body)


def _http_error_message(error: HTTPError) -> str:
    body = error.read().decode("utf-8", errors="replace")
    if "model" in body.lower() and "not found" in body.lower():
        return "Ollama model is unavailable. Run `ollama pull nomic-embed-text:latest` and try again."
    return f"Ollama returned HTTP {error.code}: {body}"


def _parse_embedding_response(raw_body: str) -> list[float]:
    try:
        data: dict[str, Any] = json.loads(raw_body)
    except json.JSONDecodeError as exc:
        raise OllamaEmbeddingError("Ollama returned invalid JSON.") from exc

    embedding = data.get("embedding")
    if not isinstance(embedding, list) or not embedding:
        raise OllamaEmbeddingError("Ollama returned an empty or malformed embedding.")
    if not all(isinstance(value, int | float) for value in embedding):
        raise OllamaEmbeddingError("Ollama returned an embedding with non-numeric values.")

    return [float(value) for value in embedding]
```

- [ ] **Step 4: Run Ollama client tests**

Run:

```bash
pytest tests/test_ollama_client.py -v
```

Expected: PASS.

- [ ] **Step 5: Run existing tests**

Run:

```bash
pytest -v
```

Expected: PASS. No test should contact Ollama.

- [ ] **Step 6: Commit Ollama client**

```bash
git add src/llm_wiki_embeddings/ollama_client.py tests/test_ollama_client.py
git commit -m "feat: add local ollama embedding client"
```

---

### Task 6: CLI

**Files:**
- Create: `src/llm_wiki_embeddings/cli.py`
- Test: `tests/test_cli.py`

- [ ] **Step 1: Write failing CLI tests**

Write `tests/test_cli.py`:

```python
from pathlib import Path

from llm_wiki_embeddings import cli
from llm_wiki_embeddings.search import SearchResult
from llm_wiki_embeddings.wiki_loader import WikiDocument


def test_main_prints_ranked_results(monkeypatch, capsys):
    document = WikiDocument(
        path=Path("wiki/Semantic Search.md"),
        title="Semantic Search",
        text="Full text",
        preview="Meaning-based retrieval.",
    )

    def fake_load_default_documents(repo_root):
        assert repo_root == Path(".")
        return [document]

    def fake_search_documents(query, documents, embedding_client, limit):
        assert query == "What is semantic search?"
        assert documents == [document]
        assert limit == 3
        return [SearchResult(document=document, score=0.98765)]

    monkeypatch.setattr(cli, "load_default_documents", fake_load_default_documents)
    monkeypatch.setattr(cli, "search_documents", fake_search_documents)

    exit_code = cli.main(["What is semantic search?"])

    output = capsys.readouterr().out
    assert exit_code == 0
    assert "1. Semantic Search" in output
    assert "score: 0.9877" in output
    assert "wiki/Semantic Search.md" in output
    assert "Meaning-based retrieval." in output


def test_main_returns_setup_error_without_traceback(monkeypatch, capsys):
    def fake_load_default_documents(repo_root):
        raise FileNotFoundError("Missing wiki file: wiki/LLM Wiki.md")

    monkeypatch.setattr(cli, "load_default_documents", fake_load_default_documents)

    exit_code = cli.main(["query"])

    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Missing wiki file: wiki/LLM Wiki.md" in captured.err
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```bash
pytest tests/test_cli.py -v
```

Expected: FAIL with import error for `llm_wiki_embeddings.cli`.

- [ ] **Step 3: Implement CLI**

Write `src/llm_wiki_embeddings/cli.py`:

```python
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

from llm_wiki_embeddings.ollama_client import OllamaEmbeddingClient, OllamaEmbeddingError
from llm_wiki_embeddings.search import search_documents
from llm_wiki_embeddings.wiki_loader import load_default_documents


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search selected LLM wiki pages with local Ollama embeddings.")
    parser.add_argument("query", help="Question or phrase to search for.")
    parser.add_argument("--limit", type=int, default=3, help="Maximum number of results to show.")
    args = parser.parse_args(argv)

    try:
        documents = load_default_documents(Path("."))
        results = search_documents(
            query=args.query,
            documents=documents,
            embedding_client=OllamaEmbeddingClient(),
            limit=args.limit,
        )
    except (FileNotFoundError, ValueError, OllamaEmbeddingError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    for index, result in enumerate(results, start=1):
        print(f"{index}. {result.document.title} (score: {result.score:.4f})")
        print(f"   path: {result.document.path}")
        if result.document.preview:
            print(f"   preview: {result.document.preview}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

- [ ] **Step 4: Run CLI tests**

Run:

```bash
pytest tests/test_cli.py -v
```

Expected: PASS.

- [ ] **Step 5: Run all tests**

Run:

```bash
pytest -v
```

Expected: PASS.

- [ ] **Step 6: Commit CLI**

```bash
git add src/llm_wiki_embeddings/cli.py tests/test_cli.py
git commit -m "feat: add wiki semantic search cli"
```

---

### Task 7: README And Manual Verification

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Update README**

Append this section to `README.md`:

```markdown

## Phase 1: Local Ollama Embeddings Lab

This phase proves that the wiki can be searched semantically with local embeddings from Ollama. It embeds three selected pages:

- `wiki/LLM Wiki.md`
- `wiki/Vector Embeddings.md`
- `wiki/Semantic Search.md`

No vector database, LangChain, LlamaIndex, or embedding cache is used in this phase.

### Setup

Install the package in editable mode:

```bash
python3 -m pip install -e ".[dev]"
```

Make sure Ollama has the embedding model:

```bash
ollama pull nomic-embed-text:latest
```

### Run Semantic Search

```bash
llm-wiki-search "What is semantic search?"
```

The command embeds the query and the three selected wiki files, compares them with cosine similarity, and prints ranked results.

### Run Tests

```bash
pytest -v
```

The automated tests use fake embeddings and do not require Ollama to be running.
```

- [ ] **Step 2: Run tests**

Run:

```bash
pytest -v
```

Expected: PASS.

- [ ] **Step 3: Manual Ollama verification**

Run:

```bash
llm-wiki-search "How does an LLM wiki use semantic search?"
```

Expected: command prints three ranked results from:

```text
wiki/LLM Wiki.md
wiki/Vector Embeddings.md
wiki/Semantic Search.md
```

If Ollama is not running, expected stderr contains:

```text
Could not connect to Ollama. Start it with `ollama serve` and try again.
```

If the model is missing, expected stderr contains:

```text
Ollama model is unavailable. Run `ollama pull nomic-embed-text:latest` and try again.
```

- [ ] **Step 4: Commit README**

```bash
git add README.md
git commit -m "docs: document ollama embeddings lab"
```

---

### Task 8: Final Verification

**Files:**
- Verify all created and modified files.

- [ ] **Step 1: Check repository status**

Run:

```bash
git status --short
```

Expected: no uncommitted project implementation files. The pre-existing untracked `wiki/` directory may still appear if it remains untracked from before this implementation.

- [ ] **Step 2: Run full automated test suite**

Run:

```bash
pytest -v
```

Expected: all tests pass without requiring Ollama.

- [ ] **Step 3: Confirm CLI entry point exists**

Run:

```bash
python3 -c "import shutil; print(shutil.which('llm-wiki-search'))"
```

Expected: prints a non-empty path to the installed console script.

- [ ] **Step 4: Confirm default wiki files are present**

Run:

```bash
python3 -c "from pathlib import Path; paths = [Path('wiki/LLM Wiki.md'), Path('wiki/Vector Embeddings.md'), Path('wiki/Semantic Search.md')]; print('\\n'.join(str(path) for path in paths if path.exists()))"
```

Expected:

```text
wiki/LLM Wiki.md
wiki/Vector Embeddings.md
wiki/Semantic Search.md
```

- [ ] **Step 5: Commit any final cleanup**

If final verification required small fixes, commit them:

```bash
git add pyproject.toml README.md src tests
git commit -m "fix: finalize ollama embeddings phase 1"
```

If there were no final fixes, do not create an empty commit.
