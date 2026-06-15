from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import List
from ai_app.services.rag_service import RAGService

class IngestRequest(BaseModel):
    texts: List[str] = Field(default_factory=list)

router = APIRouter(prefix="/api", tags=["rag"])

# RAGService will be injected from app state

def get_rag_service() -> RAGService:
    from ai_app.app.main import rag_service
    if rag_service is None:
        raise HTTPException(500, "RAG service not initialized")
    return rag_service

@router.post("/ingest")
def ingest(req: IngestRequest, rag: RAGService = Depends(get_rag_service)):
    ids = rag.ingest(req.texts)
    return {"ingested_ids": ids}

@router.get("/search")
def search(query: str, k: int = 3, rag: RAGService = Depends(get_rag_service)):
    results = rag.search(query, k=k)
    return {"results": results}
