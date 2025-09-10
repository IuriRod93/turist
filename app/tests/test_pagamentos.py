import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_listar_pagamentos():
    response = client.get("/api/pagamentos")
    assert response.status_code == 200
    # Adicione validações conforme o retorno esperado
