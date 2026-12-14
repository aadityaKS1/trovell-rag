from __future__ import annotations

from pathlib import Path

_DOCKERFILE = Path(__file__).resolve().parents[1] / "Dockerfile"


def test_dockerfile_uses_embed_base_url_and_omits_default_qdrant_host():
    content = _DOCKERFILE.read_text(encoding="utf-8")

    assert "EMBED_BASE_URL=http://host.docker.internal:11434" in content
    assert "OLLAMA_BASE_URL" not in content
    assert "QDRANT_HOST" not in content
