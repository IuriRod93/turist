from dotenv import load_dotenv
load_dotenv()

import requests
import os
import uuid

def gerar_pagamento_online_mercadopago(plano, tipo_pagamento):
    precos = {"basico": 99, "pro": 199, "premium": 299}
    valor = precos.get(plano.lower(), 0)
    descricao = f"Plano {plano.capitalize()} - Turist"
    payload = {
        "transaction_amount": valor,
        "description": descricao,
        "payment_method_id": "pix",
        "payer": {
            "email": os.getenv("MERCADOPAGO_PAYER_EMAIL", "pagador@exemplo.com"),
            "first_name": os.getenv("MERCADOPAGO_PAYER_FIRST_NAME", "Pagador"),
            "last_name": os.getenv("MERCADOPAGO_PAYER_LAST_NAME", "Turist"),
            "identification": {
                "type": "CPF",
                "number": os.getenv("MERCADOPAGO_PAYER_CPF", "12345678909")
            }
        }
    }
    url = "https://api.mercadopago.com/v1/payments"
    headers = {
        "Authorization": f"Bearer {os.getenv('MERCADOPAGO_ACCESS_TOKEN')}",
        "X-Idempotency-Key": str(uuid.uuid4())
    }
    try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"[MercadoPago] Status: {response.status_code}")
        print(f"[MercadoPago] Body: {response.text}")
        response.raise_for_status()
        data = response.json()
        qr_code_base64 = data.get("point_of_interaction", {}).get("transaction_data", {}).get("qr_code_base64", "")
        copia_cola_pix = data.get("point_of_interaction", {}).get("transaction_data", {}).get("qr_code", "")
        return {
            "qr_code_base64": qr_code_base64,
            "copia_cola": copia_cola_pix,
            "valor": f"{valor:.2f}",
            "plano": plano.capitalize(),
            "tipo_pagamento": "pix",
            "error": None
        }
    except Exception as e:
        import traceback
        print("[MercadoPago] Erro ao gerar cobrança:", traceback.format_exc())
        return {
            "qr_code_base64": "",
            "copia_cola": "",
            "valor": f"{valor:.2f}",
            "plano": plano.capitalize(),
            "tipo_pagamento": "pix",
            "error": f"Erro inesperado no pagamento: {str(e)}"
        }
