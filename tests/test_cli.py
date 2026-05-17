from llm_wiki_embeddings import cli


class FakeResult:
    def __init__(self, rank, score, path, title, preview):
        self.rank = rank
        self.score = score
        self.path = path
        self.title = title
        self.preview = preview


def test_cli_prints_ranked_results(capsys):
    def fake_search_wiki(query, repo_root, limit):
        assert query == "What is semantic search?"
        assert limit == 2
        return [
            FakeResult(
                rank=1,
                score=0.95,
                path="wiki/Semantic Search.md",
                title="Semantic Search",
                preview="Finds results by meaning.",
            )
        ]

    exit_code = cli.main(
        ["What is semantic search?", "--limit", "2"],
        search_wiki_func=fake_search_wiki,
    )

    output = capsys.readouterr().out
    assert exit_code == 0
    assert "1. Semantic Search" in output
    assert "score: 0.9500" in output
    assert "wiki/Semantic Search.md" in output
