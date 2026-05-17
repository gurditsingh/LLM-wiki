from pathlib import Path

import pytest

from llm_wiki_embeddings.wiki_loader import (
    DEFAULT_WIKI_FILES,
    WikiDocument,
    load_default_documents,
    load_wiki_document,
)


def test_default_wiki_files_include_llm_wiki_page():
    assert DEFAULT_WIKI_FILES == (
        Path("wiki/LLM Wiki.md"),
        Path("wiki/Vector Embeddings.md"),
        Path("wiki/Semantic Search.md"),
    )


def test_load_wiki_document_extracts_title_and_preview(tmp_path):
    page = tmp_path / "Example.md"
    page.write_text(
        "# Example Title\n\n"
        "## Summary\n\n"
        "This is the first useful sentence.\n\n"
        "More detail follows.",
        encoding="utf-8",
    )

    document = load_wiki_document(page)

    assert document == WikiDocument(
        path=page,
        title="Example Title",
        text=page.read_text(encoding="utf-8"),
        preview="This is the first useful sentence.",
    )


def test_load_wiki_document_uses_filename_when_heading_missing(tmp_path):
    page = tmp_path / "No Heading.md"
    page.write_text("Plain text only.", encoding="utf-8")

    document = load_wiki_document(page)

    assert document.title == "No Heading"
    assert document.preview == "Plain text only."


def test_load_wiki_document_raises_clear_error_for_missing_file(tmp_path):
    missing = tmp_path / "Missing.md"

    with pytest.raises(FileNotFoundError, match="Missing wiki file"):
        load_wiki_document(missing)


def test_load_default_documents_loads_expected_files_from_repo_root(tmp_path):
    wiki_dir = tmp_path / "wiki"
    wiki_dir.mkdir()
    for relative_path in DEFAULT_WIKI_FILES:
        page = tmp_path / relative_path
        page.write_text(
            f"# {relative_path.stem}\n\nContent for {relative_path.stem}.",
            encoding="utf-8",
        )

    documents = load_default_documents(tmp_path)

    assert [document.path.relative_to(tmp_path) for document in documents] == list(
        DEFAULT_WIKI_FILES
    )
    assert [document.title for document in documents] == [
        "LLM Wiki",
        "Vector Embeddings",
        "Semantic Search",
    ]
