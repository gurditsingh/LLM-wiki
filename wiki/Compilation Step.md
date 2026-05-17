# Compilation Step

## Summary

The compilation step is the LLM workflow that turns raw documents into updated wiki pages.

## Explanation

During compilation, the agent reads new [[Raw Sources]] and the existing [[Wiki Layer]], then updates or creates [[Entity Pages]]. It also adds [[Bracket Links]], records [[Contradiction Tracking]], updates the [[index]], and appends to the [[log]].

This is what separates an [[LLM Wiki]] from simple document upload. The work happens once and is preserved for later use. Future queries can draw on the compiled pages instead of reassembling source fragments from scratch.

## Related Links

- [[LLM Wiki]]
- [[RAG]]
- [[Entity Pages]]
- [[Contradiction Tracking]]
- [[index]]
- [[log]]

## Contradictions and Tensions

The gist says the user may prefer ingesting one source at a time with review, while the Data Science Dojo tutorial demonstrates batch compilation from several papers. Both workflows are valid, but batch compilation has greater risk of missed nuance.

## Sources

- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [LLM Wiki Pattern.md](../source/LLM%20Wiki%20Pattern.md)
- [README.md](../README.md)

