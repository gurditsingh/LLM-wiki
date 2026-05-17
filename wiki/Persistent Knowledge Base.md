# Persistent Knowledge Base

## Summary

A persistent knowledge base preserves and updates synthesized knowledge across sessions instead of rebuilding it from raw documents each time.

## Explanation

In the LLM wiki pattern, persistence means that the useful synthesis survives after an interaction ends. The LLM writes knowledge into Markdown pages, so later queries can start from the compiled wiki rather than from raw source fragments.

This is the core distinction from [[RAG]] as described in the sources. RAG retrieves chunks at query time; a persistent wiki precompiles summaries, relationships, caveats, and contradictions. The wiki therefore becomes a [[Compounding Knowledge]] system: every ingest can enrich existing pages and improve future answers.

Persistence also makes maintenance visible. The [[log]] records when compilation happened, and the [[index]] gives the agent a map of available pages.

## Related Links

- [[LLM Wiki]]
- [[Compounding Knowledge]]
- [[Compilation Step]]
- [[index]]
- [[log]]
- [[Source Traceability]]

## Contradictions and Tensions

The sources agree that persistence is valuable, but they vary on how much structure is required. The gist and Data Science Dojo source emphasize formal entity pages and maintenance; the MindStudio source says a folder of consistently structured Markdown notes can already act as a useful knowledge base.

## Sources

- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [LLM Wiki Pattern.md](../source/LLM%20Wiki%20Pattern.md)
- [Personal Knowledge Base.md](../source/Personal%20Knowledge%20Base.md)

