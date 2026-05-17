# Raw Sources

## Summary

Raw sources are the immutable original documents that the LLM reads but should not modify during compilation.

## Explanation

Raw sources can include papers, articles, Markdown clips, text exports, PDFs, images, or other documents. In this repository, they live under `source/`. The sources describe them as the evidence layer for the wiki.

The LLM uses raw sources to create and update [[Entity Pages]], but the compiled wiki is separate from the source collection. This separation preserves the original evidence while allowing the [[Wiki Layer]] to change as synthesis improves.

## Related Links

- [[Wiki Layer]]
- [[Source Traceability]]
- [[Compilation Step]]
- [[Entity Pages]]

## Contradictions and Tensions

The README refers to `raw/`, while this repository uses `source/`. The concept is the same, but the concrete folder name differs.

## Sources

- [README.md](../README.md)
- [llm-wiki-gist.md](../source/llm-wiki-gist.md)
- [LLM Wiki Pattern.md](../source/LLM%20Wiki%20Pattern.md)

