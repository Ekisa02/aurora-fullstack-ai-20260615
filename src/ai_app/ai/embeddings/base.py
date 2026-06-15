from abc import ABC, abstractmethod
from typing import List
import numpy as np

class EmbeddingsProvider(ABC):
    dim: int

    @abstractmethod
    def embed_texts(self, texts: List[str]) -> np.ndarray:
        raise NotImplementedError

_REGISTRY: dict[str, type[EmbeddingsProvider]] = {}

def register_embeddings(name: str):
    def decorator(cls: type[EmbeddingsProvider]):
        _REGISTRY[name] = cls
        return cls
    return decorator

def get_embeddings_provider(name: str, **kwargs) -> EmbeddingsProvider:
    if name not in _REGISTRY:
        raise ValueError(f"Unknown embeddings provider: {name}")
    return _REGISTRY[name](**kwargs)  # type: ignore
