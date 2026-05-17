from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


DEFAULT_WIKI_FILES = (
    Path("wiki/LLM Wiki.md"),
    Path("wiki/Vector Embeddings.md"),
    Path("wiki/Semantic Search.md"),
)


@dataclass(frozen=True)
class WikiDocument:
    path: Path
    title: str
    text: str
    preview: str


def load_default_documents(repo_root: Path | str = Path(".")) -> list[WikiDocument]:
    root = Path(repo_root)
    return [load_wiki_document(root / relative_path) for relative_path in DEFAULT_WIKI_FILES]


def load_wiki_document(path: Path | str) -> WikiDocument:
    document_path = Path(path)
    if not document_path.exists():
        raise FileNotFoundError(f"Missing wiki file: {document_path}")

    text = document_path.read_text(encoding="utf-8")
    return WikiDocument(
        path=document_path,
        title=_extract_title(text, document_path),
        text=text,
        preview=_extract_preview(text),
    )


def _extract_title(text: str, path: Path) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped.removeprefix("# ").strip()
    return path.stem


def _extract_preview(text: str, max_length: int = 180) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if len(stripped) <= max_length:
            return stripped
        return stripped[: max_length - 3].rstrip() + "..."
    return ""
