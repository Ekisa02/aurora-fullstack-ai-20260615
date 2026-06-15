from abc import ABC, abstractmethod
from typing import List, Dict

class LLMProvider(ABC):
    @abstractmethod
    def generate(self, messages: List[Dict[str, str]]) -> str:
        raise NotImplementedError

_REGISTRY: dict[str, type[LLMProvider]] = {}

def register_llm(name: str):
    def decorator(cls: type[LLMProvider]):
        _REGISTRY[name] = cls
        return cls
    return decorator

def get_llm_provider(name: str, **kwargs) -> LLMProvider:
    if name not in _REGISTRY:
        raise ValueError(f"Unknown LLM provider: {name}")
    return _REGISTRY[name](**kwargs)  # type: ignore
