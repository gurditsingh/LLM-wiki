# RAG

## Summary

RAG, or retrieval augmented generation, retrieves relevant source chunks at query time and uses them to generate an answer.

## Explanation

The sources use RAG as the contrast case for the [[LLM Wiki]]. In RAG, documents are usually indexed and retrieved when a user asks a question. This is useful for fast question answering, exact source retrieval, frequently changing corpora, and systems that need a search layer.

The wiki pattern shifts some work earlier. The [[Compilation Step]] extracts, links, and updates knowledge before a future query is asked. This gives the wiki stronger persistence and prebuilt synthesis, while RAG retains advantages for freshness, precise chunk-level traceability, and large-scale search.

## Related Links

- [[LLM Wiki]]
- [[Vector Embeddings]]
- [[Semantic Search]]
- [[Persistent Knowledge Base]]
- [[Source Traceability]]

## Contradictions and Tensions

The gist and Data Science Dojo source position RAG as less suitable for compounding synthesis. The MindStudio source treats RAG or semantic search as an advanced add-on for larger wikis. The OpenAI embeddings source presents embeddings-based retrieval as a practical way to search external knowledge, without comparing it to the wiki pattern.

## Sources

- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [LLM Wiki Pattern.md](../source/LLM%20Wiki%20Pattern.md)
- [Personal Knowledge Base.md](../source/Personal%20Knowledge%20Base.md)
- [Vector embeddings  OpenAI API.md](../source/Vector%20embeddings%20%20OpenAI%20API.md)

