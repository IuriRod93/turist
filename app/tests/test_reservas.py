import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_listar_reservas():
    response = client.get("/api/reservas")
    assert response.status_code == 200
    # Adicione validações conforme o retorno esperado

def test_reservar():
    payload = {"exemplo": "dados"}  # Ajuste conforme o modelo esperado
    response = client.post("/api/reservar", json=payload)
    assert response.status_code in [200, 201, 400]  # Ajuste conforme a lógica
