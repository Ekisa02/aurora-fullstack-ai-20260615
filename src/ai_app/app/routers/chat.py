from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from ai_app.services.chat_service import ChatService

class ChatRequest(BaseModel):
    message: str
    use_context: bool = True
    top_k: int = 3

router = APIRouter(prefix="/api", tags=["chat"])

# ChatService will be injected from app state

def get_chat_service() -> ChatService:
    from ai_app.app.main import chat_service
    if chat_service is None:
        raise HTTPException(500, "Chat service not initialized")
    return chat_service

@router.post("/chat")
def chat(req: ChatRequest, svc: ChatService = Depends(get_chat_service)):
    resp = svc.chat(message=req.message, use_context=req.use_context, top_k=req.top_k)
    return resp
