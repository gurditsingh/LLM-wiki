# Ollama Embeddings Phase 1 Design

## Goal

Create a small, beginner-friendly Python package that proves the project can call local Ollama, generate text embeddings with `nomic-embed-text:latest`, store them in local in-memory Qdrant, and run a simple semantic search using cosine similarity.

This phase intentionally excludes Chroma, pgvector, LangChain, LlamaIndex, and any production vector database deployment. Qdrant is used only in local in-memory mode so the lab demonstrates a real vector-store API without requiring Docker or a server.

## Scope

The project will use a package-style layout under `src/`:

```text
src/
└── llm_wiki_embeddings/
    ├── __init__.py
    ├── cli.py
    ├── ollama_client.py
    ├── search.py
    ├── similarity.py
    ├── vector_store.py
    └── wiki_loader.py
```

The package will be configured by `pyproject.toml` and expose a console command for semantic search.

## Default Wiki Files

Phase 1 will embed exactly three wiki pages by default:

- `wiki/LLM Wiki.md`
- `wiki/Vector Embeddings.md`
- `wiki/Semantic Search.md`

Including `LLM Wiki.md` keeps the demo grounded in this repository's core concept. The embedding and search pages make the semantic-search behavior easy to understand.

## Architecture

`wiki_loader.py` will load the default markdown files from the repository's `wiki/` directory. It will return a small `WikiDocument` dataclass containing the file path, title, text content, and preview text.

`ollama_client.py` will call the local Ollama embeddings API using the model `nomic-embed-text:latest`. It will isolate HTTP details from the rest of the package so search logic does not depend on request formatting.

`similarity.py` will implement cosine similarity with plain Python for learning and unit-test coverage. It will validate vectors before comparing them so empty or malformed vectors fail clearly.

`vector_store.py` will create an in-memory Qdrant collection configured with cosine distance, upsert wiki document vectors, and return scored matches with document metadata.

`search.py` will coordinate loading documents, embedding documents and the query, indexing into Qdrant, searching Qdrant, and returning ranked results.

`cli.py` will provide a beginner-friendly command such as:

```bash
llm-wiki-search "What is semantic search?"
```

The command will print ranked results with score, file path, title, and a short preview.

## Data Flow

1. The user runs the search command with a query string.
2. `wiki_loader.py` loads the three default wiki pages.
3. `ollama_client.py` sends each page and the query to local Ollama.
4. Ollama returns one embedding vector per input.
5. Qdrant computes cosine similarity between the query vector and indexed document vectors.
6. `search.py` sorts results from highest score to lowest score.
7. `cli.py` prints the ranked result list.

Embeddings will be generated on demand each time the command runs. Phase 1 will not persist embeddings to disk.

## Error Handling

Errors should explain the likely fix in plain language:

- If Ollama is not running, suggest starting it with `ollama serve`.
- If the model is unavailable, suggest `ollama pull nomic-embed-text:latest`.
- If a default wiki file is missing, show the missing path.
- If Ollama returns an empty or malformed embedding, fail with a clear validation error.
- If `qdrant-client` is missing, suggest installing the project with `python3 -m pip install -e '.[dev]'`.

The CLI should avoid large tracebacks for expected setup issues.

## Testing

Tests should not require live Ollama. Unit tests will use fake embedding clients and small fixture text.

Test coverage will include:

- Loading the default wiki document paths.
- Extracting markdown titles and preview text.
- Computing cosine similarity correctly.
- Rejecting empty or mismatched vectors.
- Ranking search results by descending similarity score.
- Indexing document payloads into the Qdrant vector store wrapper.
- CLI output and exit behavior using mocked search results.

Live Ollama usage can be documented as a manual verification step rather than a required automated test.

## Non-Goals

- No persistent vector database.
- No LangChain or LlamaIndex.
- No embedding cache.
- No chunking strategy beyond one embedding per selected markdown file.
- No web UI or notebook.
- No attempt to embed the entire wiki folder in Phase 1.

## Success Criteria

The phase is complete when a beginner can:

1. Install the package in editable mode.
2. Confirm the expected Ollama model is available.
3. Run a single search command against the selected wiki pages.
4. See ranked semantic-search results produced with cosine similarity.
5. Run automated tests that pass without requiring Ollama.
