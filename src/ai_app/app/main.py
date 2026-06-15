from fastapi import FastAPI
from ai_app.core.logging import setup_logging
from ai_app.core.config import settings
from ai_app.data.db import Base, engine, SessionLocal
from ai_app.app.routers import health, rag, chat
from ai_app.ai.llm.base import get_llm_provider
from ai_app.ai.llm import echo_provider, openai_provider  # noqa: F401
from ai_app.ai.embeddings.base import get_embeddings_provider
from ai_app.ai.embeddings import local_embeddings, openai_embeddings  # noqa: F401
from ai_app.services.rag_service import RAGService
from ai_app.services.chat_service import ChatService

setup_logging()

app = FastAPI(title="Aurora Fullstack AI", version="0.1.0")

# Globals for simple DI
rag_service: RAGService | None = None
chat_service: ChatService | None = None

@app.on_event("startup")
def on_startup():
    global rag_service, chat_service
    # Create tables
    Base.metadata.create_all(bind=engine)
    # Providers
    embeddings = get_embeddings_provider(settings.EMBEDDINGS_PROVIDER)
    llm = get_llm_provider(settings.LLM_PROVIDER)
    # Services
    rag_service = RAGService(embeddings=embeddings, db_sessionmaker=SessionLocal)
    rag_service.index_from_db()
    chat_service = ChatService(llm=llm, rag=rag_service)

# Routers
app.include_router(health.router)
app.include_router(rag.router)
app.include_router(chat.router)
