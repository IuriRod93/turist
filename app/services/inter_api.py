# Integração real com a API Pix do Banco Inter
import requests
import os
from app.core.config import Settings

def gerar_cobranca_pix_inter(email, plano):
    # Definir valores dos planos
    valores = {
        "basico": 99.00,
        "pro": 199.00,
        "premium": 299.00
    }
    valor = valores.get(plano, 99.00)
    descricao = f"Plano {plano.capitalize()} - Turist"
    # Dados da API Inter
    client_id = os.getenv("INTER_CLIENT_ID", "")
    client_secret = os.getenv("INTER_CLIENT_SECRET", "")
    # Aqui você deve obter o access_token via OAuth2 (não implementado neste stub)
    access_token = os.getenv("INTER_ACCESS_TOKEN", "")
    # Monta payload da cobrança
    payload = {
        "calendario": {"expiracao": 3600},
        "devedor": {"email": email},
        "valor": {"original": f"{valor:.2f}"},
        "chave": os.getenv("INTER_PIX_KEY", ""),
        "solicitacaoPagador": descricao
    }
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    # Endpoint Pix Cobrança (exemplo)
    url = "https://cdpj.partners.bancointer.com.br/pix/v2/cob"
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        # Retorna os dados necessários para exibir o QR Code Pix
        return {
            "copia_cola": data.get("pixCopiaECola", ""),
            "qr_code": data.get("qrCode", ""),
            "valor": f"{valor:.2f}",
            "plano": plano.capitalize()
        }
    except Exception as e:
        # Gera QR code fictício
        fake_qr_url = "/static/images/qr_pix_ficticio.png"
        fake_copia_cola = f"00020126580014BR.GOV.BCB.PIX0136{email}5204000053039865404{valor:.2f}5802BR5920Turist6009Sao Paulo62070503***6304FAKE"
        return {
            "copia_cola": fake_copia_cola,
            "qr_code": fake_qr_url,
            "valor": f"{valor:.2f}",
            "plano": plano.capitalize(),
            "error": f"Cobrança Pix real não gerada: {str(e)} (exibindo QR fictício)"
        }
# Stub temporário para listar pagamentos do Inter

def listar_pagamentos_inter():
    # Retorna uma lista de pagamentos fake para testes
    return [
        {"id": 1, "cliente": "Cliente Teste", "valor": 100.0, "status": "pago", "data": "2025-08-27"},
        {"id": 2, "cliente": "Outro Cliente", "valor": 200.0, "status": "pendente", "data": "2025-08-26"},
    ]