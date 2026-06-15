from typing import List
import numpy as np
from .base import EmbeddingsProvider, register_embeddings
from ai_app.core.config import settings

@register_embeddings("openai")
class OpenAIEmbeddings(EmbeddingsProvider):
    def __init__(self, **kwargs):
        try:
            from openai import OpenAI  # type: ignore
        except Exception as e:
            raise RuntimeError("openai package is required for OpenAI embeddings") from e
        if not settings.OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY is not set")
        self._client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self._model = settings.OPENAI_EMBEDDING_MODEL
        # Call once to infer dimension; keep a default fallback
        self.dim = 1536

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        resp = self._client.embeddings.create(model=self._model, input=texts)
        vecs = [item.embedding for item in resp.data]
        return np.array(vecs, dtype=np.float32)
