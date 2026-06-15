from typing import List, Dict
from ai_app.ai.llm.base import LLMProvider
from ai_app.services.rag_service import RAGService

class ChatService:
    def __init__(self, llm: LLMProvider, rag: RAGService):
        self.llm = llm
        self.rag = rag

    def chat(self, message: str, use_context: bool = True, top_k: int = 3) -> Dict:
        contexts: List[Dict] = []
        if use_context:
            contexts = self.rag.search(message, k=top_k)
        system_prompt = "You are a helpful AI assistant. Use the provided context snippets when relevant. If context is insufficient, say so."
        ctx_text = "\n\n".join([f"[Doc {c['doc_id']}] {c['content']}" for c in contexts])
        if ctx_text:
            system_prompt += f"\n\nContext:\n{ctx_text}"
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": message},
        ]
        reply = self.llm.generate(messages)
        return {"reply": reply, "contexts": contexts}
