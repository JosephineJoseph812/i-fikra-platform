from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_generate_module():

    response = client.post(
        "/api/generators/modules/generate",
        json={
            "microservice": "user-service",
            "module": "auth",
            "runtime": "python"
        }
    )

    print(response.json())

test_generate_module()