# Aurora Fullstack AI

Aurora Fullstack AI is a professional scaffold for building full-stack AI applications. It provides a modular FastAPI backend with pluggable LLM and embeddings providers, a lightweight in-memory vector store for Retrieval-Augmented Generation (RAG), and a simple React frontend to interact with the system.

Core capabilities:
- Modular AI providers (OpenAI and local/dummy for development)
- RAG pipeline (document ingestion, embeddings, vector search)
- Clean architecture with services, routers, and configuration layers
- Minimal React frontend for chat and document management
- Unit tests for API and services


## Architecture

### Component Diagram
```mermaid
flowchart LR
  subgraph Frontend [React Frontend]
    UI[Chat UI]
    UI -->|REST| API
  end

  subgraph Backend [FastAPI Backend]
    R1[health router]
    R2[chat router]
    R3[rag router]
    S1[RAG Service]
    S2[Chat Service]
    P1[LLM Provider]
    P2[Embeddings Provider]
    VS[(In-Memory Vector Store)]
    DB[(SQLite)]

    R2 --> S2
    R3 --> S1
    S2 --> P1
    S2 --> S1
    S1 --> P2
    S1 --> VS
    S1 --> DB
  end
```

### RAG Sequence (Chat with Context)
```mermaid
sequenceDiagram
  participant UI as Frontend
  participant API as FastAPI
  participant RAG as RAG Service
  participant Embed as Embeddings Provider
  participant VS as Vector Store
  participant LLM as LLM Provider

  UI->>API: POST /api/chat {message, use_context: true}
  API->>RAG: search(message, k)
  RAG->>Embed: embed(query)
  RAG->>VS: search(query_vector, k)
  VS-->>RAG: top-k docs
  RAG-->>API: contexts
  API->>LLM: generate(messages + contexts)
  LLM-->>API: response
  API-->>UI: response + contexts
```

### Directory Structure
- src/ai_app
  - app: FastAPI app, routers, dependencies
  - ai: AI providers (LLM, embeddings) and vector store
  - services: RAG and Chat business logic
  - core: config and logging
  - data: database models, engine, CRUD
- frontend: React UI with Vite
- tests: Unit tests for API and services
- docs: Architecture documentation
- config: Environment examples


## Quickstart

### Prerequisites
- Python 3.10+
- Node.js 18+

### Backend Setup
1. Create and activate a virtual environment
   - macOS/Linux: `python3 -m venv .venv && source .venv/bin/activate`
   - Windows: `python -m venv .venv && .venv\\Scripts\\activate`
2. Install dependencies
   - `pip install -r requirements.txt`
3. Configure environment
   - Copy `config/.env.example` to `.env` and set values as needed
4. Run the API
   - `uvicorn ai_app.app.main:app --reload`
5. API docs available at `http://localhost:8000/docs`

### Frontend Setup
1. Install dependencies
   - `cd frontend && npm install`
2. Start the dev server
   - `npm run dev`
3. Open `http://localhost:5173` in your browser

By default, the frontend calls the backend at `http://localhost:8000`. Adjust `API_BASE` in `frontend/src/App.jsx` if needed.


## Configuration
Environment variables (see `config/.env.example`):
- APP_ENV: environment (e.g., development, production)
- LOG_LEVEL: info|debug|warning|error
- DATABASE_URL: defaults to sqlite:///./app.db
- LLM_PROVIDER: echo|openai (default: echo)
- EMBEDDINGS_PROVIDER: local|openai (default: local)
- OPENAI_API_KEY: required if using openai providers
- OPENAI_CHAT_MODEL: e.g., gpt-4o-mini or gpt-3.5-turbo
- OPENAI_EMBEDDING_MODEL: e.g., text-embedding-3-small


## Usage
- Ingest documents
  - `POST /api/ingest` with body `{ "texts": ["Doc 1 text", "Doc 2 text"] }`
- Search documents
  - `GET /api/search?query=your+query&k=3`
- Chat
  - `POST /api/chat` with `{ "message": "What is in the docs?", "use_context": true }`

Example curl:
```
curl -X POST http://localhost:8000/api/ingest \
  -H 'Content-Type: application/json' \
  -d '{"texts": ["Python is a programming language.", "FastAPI is a modern web framework."]}'

curl 'http://localhost:8000/api/search?query=What%20is%20FastAPI&k=2'

curl -X POST http://localhost:8000/api/chat \
  -H 'Content-Type: application/json' \
  -d '{"message": "Tell me about FastAPI", "use_context": true}'
```


## Testing
- Run all tests: `pytest -q`


## Contributing
- Fork the repo and create a feature branch
- Add tests for new features
- Ensure `pytest` passes and `ruff`/`black` (if you use them) are clean
- Submit a PR with a clear description


## Roadmap
- Pluggable vector stores (FAISS, milvus)
- Background ingestion and indexing
- AuthN/AuthZ and multi-tenant sessions
- Docker Compose for full dev setup


## License
MIT
