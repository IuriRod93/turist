import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_relatorios_admin():
    response = client.get("/admin/relatorios")
    assert response.status_code == 200
    # Adicione validações conforme o retorno esperado
