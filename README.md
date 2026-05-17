# AI Wiki Workflow

This project is an LLM-maintained wiki. Source files live in `raw/`; compiled concept pages live in `wiki/`.

The goal is to turn papers, articles, notes, and other source material into focused markdown entity pages that link to each other with `[[bracket links]]`.

## Folder Structure

```text
.
├── raw/   # Source files: PDFs, markdown articles, notes, text exports
└── wiki/  # Compiled entity pages, index, and compilation log
```

Do not edit files in `raw/` as part of compilation. Treat them as source evidence.

The `wiki/` folder contains:

- One markdown file per key concept.
- `index.md` listing all entity pages with one-line descriptions.
- `log.md` recording what was compiled, when, and from which sources.

## Generate the Initial Wiki

1. Put your starting source files into `raw/`.
2. Ask the LLM or coding agent to read the sources and create the wiki pages.

Use this prompt:

```text
Read the papers under raw/ and create entity pages in wiki/. For each key concept:
- create a markdown file with a summary, explanation, related links using [[brackets]], and note any contradictions between sources.
- create an index.md listing every entity page with a one-line description.
- create a log.md tracking what was compiled and when.
```

Each entity page should use this structure:

```markdown
# Concept Name

## Summary

One short description of the concept.

## Explanation

Clear explanation synthesized from the source files.

## Related Links

- [[Related Concept]]

## Contradictions and Tensions

Any conflict, caveat, or source disagreement.

## Sources

- [source-file.pdf](../raw/source-file.pdf)
```

## Add More Source Files

1. Drop the new file into `raw/`.
2. Run an incremental compilation prompt.
3. Update existing pages if the new source changes or extends them.
4. Create new pages only for genuinely new concepts.
5. Update `index.md` and `log.md`.

Use this prompt:

```text
A new source has been added in raw/. Read it alongside the existing wiki/ pages.
Update any existing entity pages affected by this new source.
Create new entity pages for any new concepts introduced.
Flag any contradictions with previously compiled knowledge.
Update index.md and log.md.
```

## Lint the Wiki

Run linting after roughly every 20 new pages, or whenever a new source substantially changes existing topics.

Use this prompt:

```text
Audit the entire wiki/ folder. Identify:
1. Orphan pages — pages that no other page links to
2. Missing pages — concepts referenced with [[brackets]] that do not have their own page yet
3. Contradictions — claims that conflict across pages
4. Stale claims — things that may have been superseded by a more recent source in raw/
Suggest fixes and, where confident, apply them directly.
```

Recommended checks:

- Every entity page has `Summary`, `Explanation`, `Related Links`, `Contradictions and Tensions`, and `Sources`.
- Every `[[bracket link]]` resolves to a page.
- No entity page is orphaned, excluding `index.md` and `log.md`.
- `index.md` lists every entity page.
- `log.md` records every compilation or audit pass.

## Query the Wiki

For local use, ask an LLM agent to answer from `wiki/` first. If the answer is not present, ask before using outside knowledge or internet search.

Example:

```text
Use wiki/ to answer this question. If you cannot find the answer in the wiki, ask me before using your own knowledge or searching the internet.

Question: ...
```

For end-user query systems, use `wiki/` as the compiled knowledge layer and add a query layer:

```text
wiki/*.md -> semantic search or RAG -> chat UI -> answer with citations
```

Keep source traceability by citing relevant wiki pages and, where possible, the raw files listed in each page's `Sources` section.

## Phase 1: Ollama Embeddings POC

This repo also includes a small Python learning lab that embeds three wiki pages with local Ollama, stores them in an in-memory Qdrant collection, and runs semantic search with cosine similarity.

Default embedded pages:

- `wiki/LLM Wiki.md`
- `wiki/Vector Embeddings.md`
- `wiki/Semantic Search.md`

Install the project:

```bash
python3 -m pip install -e ".[dev]"
```

Make sure the Ollama embedding model is available:

```bash
ollama pull nomic-embed-text:latest
```

Run a semantic search:

```bash
llm-wiki-search "What is semantic search?"
```

You can also run the CLI as a module:

```bash
python3 -m llm_wiki_embeddings.cli "How do vector embeddings help search?"
```

Run automated tests:

```bash
python3 -m pytest
```

Notes:

- Ollama must be running locally at `http://localhost:11434`.
- The project uses Ollama's `/api/embeddings` endpoint with `nomic-embed-text:latest`.
- Qdrant runs in local in-memory mode for Phase 1, so no Qdrant server or Docker container is required.
- Embeddings are regenerated each time you run the command. There is no disk cache yet.

## Maintenance Rules

- Keep pages focused on one concept.
- Split pages that start covering multiple ideas.
- Prefer updating existing pages over duplicating concepts.
- Record contradictions instead of silently resolving them.
- Preserve source links in each page.
- Keep `index.md` and `log.md` current.
