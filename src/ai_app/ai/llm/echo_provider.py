from typing import List, Dict
from .base import LLMProvider, register_llm

@register_llm("echo")
class EchoLLM(LLMProvider):
    def __init__(self, **kwargs):
        pass

    def generate(self, messages: List[Dict[str, str]]) -> str:
        user_msgs = [m["content"] for m in messages if m.get("role") == "user"]
        joined = " | ".join(user_msgs) if user_msgs else "(no user message)"
        return f"[echo] {joined}"
