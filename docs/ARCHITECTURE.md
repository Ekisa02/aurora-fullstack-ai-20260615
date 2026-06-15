# Architecture Deep Dive

This document details the architecture choices and extension points for Aurora Fullstack AI.

## Layers
- app: FastAPI application and routers (HTTP interface)
- services: Business logic (Chat, RAG)
- ai: AI provider interfaces and implementations (LLM, embeddings, vector store)
- data: Persistence (SQLite via SQLAlchemy)
- core: Configuration and logging

## Providers
- LLM Provider:
  - echo: development-only deterministic responses
  - openai: uses OpenAI Chat Completions API via the `openai` Python SDK
- Embeddings Provider:
  - local: lightweight hashing-based embeddings for development
  - openai: uses OpenAI embedding API

Switch providers using environment variables (LLM_PROVIDER and EMBEDDINGS_PROVIDER).

## RAG
- Documents stored in SQLite for durability
- In-memory vector store for fast search
- On startup, the service loads documents from DB and indexes them
- Retrieval returns top-k documents with cosine similarity scores

## Extensibility
- Implement new LLM provider by extending `LLMProvider` and registering it
- Implement new embeddings provider by extending `EmbeddingsProvider`
- Replace vector store with FAISS/milvus by implementing a common interface

## Sequence: Ingestion
1. API receives texts to ingest
2. Service stores them in DB
3. Service embeds and indexes them in vector store

## Sequence: Chat
1. API receives chat request (with or without context)
2. If context requested, RAG performs search for top-k context docs
3. Service composes messages and calls LLM provider
4. Response returned to client with context references
