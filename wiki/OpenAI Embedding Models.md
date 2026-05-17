# OpenAI Embedding Models

## Summary

OpenAI embedding models turn input text into vectors for search, clustering, recommendations, classification, and related tasks.

## Explanation

The OpenAI embeddings source names `text-embedding-3-small` and `text-embedding-3-large` as third-generation embedding models. It lists default vector lengths of 1536 for `text-embedding-3-small` and 3072 for `text-embedding-3-large`, with support for reducing output size through the `dimensions` parameter.

These models are relevant to an [[LLM Wiki]] when adding [[Semantic Search]] or a [[RAG]] layer. They are not required to create Markdown [[Entity Pages]].

## Related Links

- [[Vector Embeddings]]
- [[Embedding Dimensions]]
- [[Semantic Search]]
- [[RAG]]
- [[Cosine Similarity]]

## Contradictions and Tensions

The OpenAI source is time-sensitive product documentation, while the other sources discuss a workflow pattern. The model names and dimensions should be treated as source-specific details that may change in newer documentation.

## Sources

- [Vector embeddings  OpenAI API.md](../source/Vector%20embeddings%20%20OpenAI%20API.md)

