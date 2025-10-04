from fastapi.testclient import TestClient
from etest7 import app

client = TestClient(app)

def test_batch_generate():
    response = client.post("/batch-generate", json={"prompts": ["Hello"]})
    assert response.status_code == 200
    data = response.json()
    assert "responses" in data
    assert isinstance(data["responses"], list)



