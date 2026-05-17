# Cosine Similarity

## Summary

Cosine similarity compares embedding vectors and is commonly used to rank semantic search results.

## Explanation

The OpenAI embeddings source recommends cosine similarity for comparing embeddings. It also notes that OpenAI embeddings are normalized to length 1, so cosine similarity can be computed efficiently with a dot product and gives the same ranking as Euclidean distance for those normalized vectors.

In an [[LLM Wiki]], cosine similarity would be part of a [[Semantic Search]] or [[RAG]] layer, not part of the core Markdown compilation workflow.

## Related Links

- [[Vector Embeddings]]
- [[Semantic Search]]
- [[RAG]]
- [[OpenAI Embedding Models]]

## Contradictions and Tensions

No direct contradiction appears. The only scope tension is that cosine similarity is important for embedding retrieval but irrelevant to a small wiki that relies on direct file search and the [[index]].

## Sources

- [Vector embeddings  OpenAI API.md](../source/Vector%20embeddings%20%20OpenAI%20API.md)

