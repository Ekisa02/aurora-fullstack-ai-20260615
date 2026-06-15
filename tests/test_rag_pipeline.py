import os
from fastapi.testclient import TestClient

# Use local embeddings to avoid external deps
os.environ["EMBEDDINGS_PROVIDER"] = "local"

from ai_app.app.main import app  # noqa: E402

client = TestClient(app)

def test_ingest_and_search_and_chat():
    # ingest
    docs = [
        "Python is a popular programming language created by Guido van Rossum.",
        "FastAPI is a modern, fast (high-performance) web framework for building APIs with Python.",
    ]
    r = client.post("/api/ingest", json={"texts": docs})
    assert r.status_code == 200
    ids = r.json()["ingested_ids"]
    assert len(ids) == 2

    # search
    r2 = client.get("/api/search", params={"query": "What is FastAPI?", "k": 2})
    assert r2.status_code == 200
    results = r2.json()["results"]
    assert len(results) >= 1

    # chat with context using echo llm
    r3 = client.post("/api/chat", json={"message": "Tell me about FastAPI", "use_context": True, "top_k": 2})
    assert r3.status_code == 200
    data = r3.json()
    assert "reply" in data
    assert isinstance(data.get("contexts"), list)
