from typing import Any, Dict, List, Tuple
import numpy as np

class MemoryVectorStore:
    def __init__(self, dim: int):
        self.dim = dim
        self._vectors: list[np.ndarray] = []
        self._meta: list[Dict[str, Any]] = []

    def add_many(self, vectors: np.ndarray, metadata: List[Dict[str, Any]]):
        assert vectors.shape[1] == self.dim, "vector dim mismatch"
        for i in range(vectors.shape[0]):
            self._vectors.append(vectors[i])
            self._meta.append(metadata[i])

    def search(self, query_vec: np.ndarray, k: int = 3) -> List[Tuple[float, Dict[str, Any]]]:
        if query_vec.ndim == 1:
            q = query_vec
        else:
            q = query_vec[0]
        if np.linalg.norm(q) > 0:
            q = q / np.linalg.norm(q)
        scores: list[Tuple[float, Dict[str, Any]]] = []
        for v, m in zip(self._vectors, self._meta):
            denom = (np.linalg.norm(q) * np.linalg.norm(v)) or 1.0
            score = float(np.dot(q, v) / denom)
            scores.append((score, m))
        scores.sort(key=lambda x: x[0], reverse=True)
        return scores[:k]

    def clear(self):
        self._vectors.clear()
        self._meta.clear()
