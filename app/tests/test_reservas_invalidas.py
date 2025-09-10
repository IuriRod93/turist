import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_reservar_dados_invalidos():
    payload = {"dados": "invalidos"}
    response = client.post("/api/reservar", json=payload)
    assert response.status_code in [400, 422]
    # Adicione validações conforme o retorno esperado
