# Embedding Dimensions

## Summary

Embedding dimensions are the number of numeric values in an embedding vector.

## Explanation

The OpenAI embeddings source says larger embeddings generally cost more compute, memory, and storage when used in vector stores. It describes a `dimensions` parameter that can shorten supported embedding outputs while preserving much of their concept-representing behavior.

For an [[LLM Wiki]], dimension choice matters only if the wiki adds [[Semantic Search]] or [[RAG]]. Smaller dimensions can reduce storage and retrieval costs; larger dimensions may improve benchmark performance.

## Related Links

- [[Vector Embeddings]]
- [[OpenAI Embedding Models]]
- [[Semantic Search]]
- [[Cosine Similarity]]

## Contradictions and Tensions

The OpenAI source recommends using the API `dimensions` parameter where possible and gives manual truncation plus normalization as a fallback. The LLM wiki sources do not discuss dimensions directly.

## Sources

- [Vector embeddings  OpenAI API.md](../source/Vector%20embeddings%20%20OpenAI%20API.md)

