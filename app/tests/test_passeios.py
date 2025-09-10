import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_listar_passeios():
    response = client.get("/api/passeios")
    assert response.status_code == 200
    # Adicione validações conforme o retorno esperado
