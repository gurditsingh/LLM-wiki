from __future__ import annotations

import argparse
from pathlib import Path

from llm_wiki_embeddings.ollama_client import OllamaEmbeddingError
from llm_wiki_embeddings.search import search_wiki


def main(argv: list[str] | None = None, search_wiki_func=search_wiki) -> int:
    parser = argparse.ArgumentParser(
        description="Search selected wiki pages using Ollama embeddings and Qdrant."
    )
    parser.add_argument("query", help="Question or search phrase")
    parser.add_argument("--limit", type=int, default=3, help="Number of results to show")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path("."),
        help="Repository root containing the wiki folder",
    )
    args = parser.parse_args(argv)

    try:
        results = search_wiki_func(args.query, repo_root=args.repo_root, limit=args.limit)
    except (FileNotFoundError, OllamaEmbeddingError, RuntimeError, ValueError) as exc:
        print(f"Error: {exc}")
        return 1

    for result in results:
        print(f"{result.rank}. {result.title}  (score: {result.score:.4f})")
        print(f"   {result.path}")
        if result.preview:
            print(f"   {result.preview}")
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
