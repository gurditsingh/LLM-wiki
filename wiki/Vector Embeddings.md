# Vector Embeddings

## Summary

Vector embeddings represent text as numeric vectors so related strings can be compared by distance or similarity.

## Explanation

The OpenAI source describes embeddings as lists of floating point numbers that measure relatedness between text strings. Common uses include search, clustering, recommendations, classification, anomaly detection, and diversity measurement.

For an [[LLM Wiki]], embeddings are not required for the basic workflow, but they can support [[Semantic Search]] as the wiki grows. Embedding models such as `text-embedding-3-small` and `text-embedding-3-large` can encode notes or chunks, and queries can be matched against them with [[Cosine Similarity]].

## Related Links

- [[Semantic Search]]
- [[RAG]]
- [[Cosine Similarity]]
- [[Embedding Dimensions]]
- [[OpenAI Embedding Models]]

## Contradictions and Tensions

The LLM wiki sources mostly treat embeddings as optional infrastructure. The OpenAI embeddings source focuses on embeddings as a general-purpose search and ML feature technology. There is no direct conflict, but the sources differ on whether embeddings are central to the workflow.

## Sources

- [Vector embeddings  OpenAI API.md](../source/Vector%20embeddings%20%20OpenAI%20API.md)
- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [Personal Knowledge Base.md](../source/Personal%20Knowledge%20Base.md)

