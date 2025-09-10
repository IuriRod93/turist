import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_listar_usuarios():
    response = client.get("/api/v1/admin/usuarios-mais-requisitados")
    assert response.status_code == 200
    # Adicione validações conforme o retorno esperado
