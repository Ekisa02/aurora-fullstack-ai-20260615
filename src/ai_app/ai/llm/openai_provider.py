from typing import List, Dict
from .base import LLMProvider, register_llm
from ai_app.core.config import settings

@register_llm("openai")
class OpenAILLM(LLMProvider):
    def __init__(self, **kwargs):
        try:
            from openai import OpenAI  # type: ignore
        except Exception as e:
            raise RuntimeError("openai package is required for OpenAI provider") from e
        if not settings.OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY is not set")
        self._client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self._model = settings.OPENAI_CHAT_MODEL

    def generate(self, messages: List[Dict[str, str]]) -> str:
        resp = self._client.chat.completions.create(
            model=self._model,
            messages=messages,
            temperature=0.2,
        )
        return resp.choices[0].message.content or ""
