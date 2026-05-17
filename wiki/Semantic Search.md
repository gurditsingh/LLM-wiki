# Semantic Search

## Summary

Semantic search retrieves relevant content by meaning rather than exact keyword overlap.

## Explanation

Semantic search is often implemented with [[Vector Embeddings]]. A query and candidate documents are embedded into vectors, then ranked by a similarity measure such as [[Cosine Similarity]].

In the LLM wiki pattern, semantic search is optional. The gist suggests that an [[index]] can be enough at moderate scale, while the MindStudio source says tools such as LlamaIndex or vector indexes can help once the wiki becomes too large for direct file reading. The OpenAI embeddings source gives concrete examples of text search, code search, recommendations, and question answering using embeddings.

## Related Links

- [[Vector Embeddings]]
- [[RAG]]
- [[index]]
- [[OpenAI Embedding Models]]
- [[Cosine Similarity]]

## Contradictions and Tensions

The gist de-emphasizes search infrastructure for smaller wikis, while the embeddings source shows semantic search as a primary use case for embeddings. These positions are not contradictory if semantic search is treated as a scale-dependent add-on.

## Sources

- [Vector embeddings  OpenAI API.md](../source/Vector%20embeddings%20%20OpenAI%20API.md)
- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [Personal Knowledge Base.md](../source/Personal%20Knowledge%20Base.md)

