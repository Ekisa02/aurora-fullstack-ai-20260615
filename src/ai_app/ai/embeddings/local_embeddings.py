from typing import List
import numpy as np
import hashlib
from .base import EmbeddingsProvider, register_embeddings

@register_embeddings("local")
class LocalHashEmbeddings(EmbeddingsProvider):
    def __init__(self, dim: int = 256, **kwargs):
        self.dim = dim

    def _hash_token(self, token: str) -> int:
        h = hashlib.sha256(token.encode("utf-8")).digest()
        return int.from_bytes(h[:4], "little")

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        mat = np.zeros((len(texts), self.dim), dtype=np.float32)
        for i, t in enumerate(texts):
            tokens = [tok for tok in t.lower().split() if tok]
            for tok in tokens:
                idx = self._hash_token(tok) % self.dim
                mat[i, idx] += 1.0
            if np.linalg.norm(mat[i]) > 0:
                mat[i] /= np.linalg.norm(mat[i])
        return mat
