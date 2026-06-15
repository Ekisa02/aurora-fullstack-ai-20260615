import os
from fastapi.testclient import TestClient

# Ensure echo provider is used
os.environ["LLM_PROVIDER"] = "echo"

from ai_app.app.main import app  # noqa: E402

client = TestClient(app)

def test_chat_echo():
    r = client.post("/api/chat", json={"message": "Hello", "use_context": False})
    assert r.status_code == 200
    data = r.json()
    assert "reply" in data
    assert data["reply"].startswith("[echo]")
