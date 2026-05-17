# Query Workflow

## Summary

The query workflow uses the compiled wiki to answer questions, ideally citing relevant pages and sources.

## Explanation

After compilation, users can ask an LLM agent questions against the [[Wiki Layer]]. The agent should read the [[index]], choose relevant [[Entity Pages]], synthesize an answer, and cite wiki pages or underlying [[Raw Sources]].

The gist adds an important idea: valuable answers can become new wiki pages. This turns exploratory questions into more [[Compounding Knowledge]] instead of leaving useful synthesis in chat history.

## Related Links

- [[index]]
- [[Entity Pages]]
- [[Source Traceability]]
- [[Compounding Knowledge]]
- [[Semantic Search]]

## Contradictions and Tensions

The sources vary on whether query should happen through Claude Code, Claude.ai, a no-code agent such as [[MindStudio]], or a custom search layer. They agree that the answer should be grounded in local wiki material.

## Sources

- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [Personal Knowledge Base.md](../source/Personal%20Knowledge%20Base.md)
- [README.md](../README.md)

