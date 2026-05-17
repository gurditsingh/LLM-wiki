from __future__ import annotations

import json
from collections.abc import Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen as default_urlopen


DEFAULT_MODEL = "nomic-embed-text:latest"
DEFAULT_BASE_URL = "http://localhost:11434"


class OllamaEmbeddingError(RuntimeError):
    """Raised when Ollama cannot produce a usable embedding."""


class OllamaEmbeddingClient:
    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 30.0,
        urlopen: Callable | None = None,
    ) -> None:
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._urlopen = urlopen or default_urlopen

    def embed_text(self, text: str) -> list[float]:
        payload = json.dumps({"model": self.model, "prompt": text}).encode("utf-8")
        request = Request(
            f"{self.base_url}/api/embeddings",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with self._urlopen(request, timeout=self.timeout) as response:
                response_payload = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            if exc.code == 404:
                raise OllamaEmbeddingError(
                    f"Ollama could not find model {self.model}. "
                    f"Run: ollama pull {self.model}"
                ) from exc
            raise OllamaEmbeddingError(f"Ollama request failed with HTTP {exc.code}") from exc
        except URLError as exc:
            raise OllamaEmbeddingError(
                "Could not connect to Ollama. Make sure it is running with: ollama serve"
            ) from exc
        except json.JSONDecodeError as exc:
            raise OllamaEmbeddingError("Ollama returned invalid JSON") from exc

        embedding = response_payload.get("embedding")
        if not isinstance(embedding, list) or not embedding:
            raise OllamaEmbeddingError("Ollama did not return an embedding vector")

        try:
            return [float(value) for value in embedding]
        except (TypeError, ValueError) as exc:
            raise OllamaEmbeddingError("Ollama returned a non-numeric embedding") from exc
