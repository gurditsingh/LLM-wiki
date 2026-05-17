# LLM Wiki

## Summary

An LLM wiki is an AI-maintained, interlinked Markdown knowledge base that compiles source material into persistent concept pages.

## Explanation

The central pattern is to place raw source documents in a source directory and ask an LLM agent to turn them into a structured wiki. Unlike one-off chat with uploaded files, the result is a durable artifact: pages can be revised, linked, indexed, linted, and queried later.

The sources describe the LLM wiki as a middle layer between immutable [[Raw Sources]] and user questions. The LLM reads sources, creates or updates [[Entity Pages]], connects them with [[Bracket Links]], flags disagreements through [[Contradiction Tracking]], and records work in [[index]] and [[log]] files.

The pattern is especially useful for research, personal knowledge management, and team knowledge systems where knowledge should compound over time instead of being rediscovered on every query.

## Related Links

- [[Persistent Knowledge Base]]
- [[Compilation Step]]
- [[Markdown]]
- [[Obsidian]]
- [[Claude Code]]
- [[RAG]]

## Contradictions and Tensions

The gist emphasizes the wiki as a persistent, compounding artifact that is compiled and maintained by the LLM. The MindStudio article describes a lighter version where Claude primarily queries structured Markdown notes, while the Data Science Dojo tutorial focuses on compilation into entity pages. These are compatible, but they imply different maturity levels: queryable notes versus an actively maintained wiki.

## Sources

- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [LLM Wiki Pattern.md](../source/LLM%20Wiki%20Pattern.md)
- [Personal Knowledge Base.md](../source/Personal%20Knowledge%20Base.md)

