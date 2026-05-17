# Source Traceability

## Summary

Source traceability is the ability to connect wiki claims back to the source documents they came from.

## Explanation

The sources acknowledge a tradeoff: an [[LLM Wiki]] improves persistent synthesis, but [[RAG]] can offer stronger exact chunk-level traceability. To reduce this weakness, each [[Entity Pages]] file should list source files and the [[Query Workflow]] should cite relevant pages and sources where possible.

Traceability also supports [[Contradiction Tracking]] because users can inspect which sources support conflicting claims.

## Related Links

- [[Raw Sources]]
- [[Entity Pages]]
- [[RAG]]
- [[Contradiction Tracking]]
- [[Query Workflow]]

## Contradictions and Tensions

The Data Science Dojo source explicitly says source traceability is high in RAG but moderate in an LLM wiki. The gist focuses on the benefits of persistent synthesis and does not dwell on this limitation. This wiki treats source lists as required metadata to preserve verifiability.

## Sources

- [LLM Wiki Pattern.md](../source/LLM%20Wiki%20Pattern.md)
- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [README.md](../README.md)

