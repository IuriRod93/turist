import requests
import os

def gerar_cobranca_mercadopago(email, plano, tipo_pagamento):
    # Valores dos planos
    valores = {
        "basico": 99.00,
        "pro": 199.00,
        "premium": 299.00
    }
    valor = valores.get(plano, 99.00)
    descricao = f"Plano {plano.capitalize()} - Turist"
    access_token = os.getenv("MERCADOPAGO_ACCESS_TOKEN", "")
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    # Monta payload para Mercado Pago
    payload = {
        "title": descricao,
        "description": descricao,
        "external_reference": email,
        "notification_url": "https://seusite.com/notificacao",
        "total_amount": valor,
        "items": [
            {
                "title": descricao,
                "description": descricao,
                "quantity": 1,
                "unit_price": valor
            }
        ],
        "payer": {
            "email": email
        }
    }
    # Endpoint Mercado Pago QR Code
    url = "https://api.mercadopago.com/instore/orders/qr/seller/collectors/{YOUR_COLLECTOR_ID}/pos/{YOUR_POS_ID}/orders"
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        # QR code Pix
        qr_code_url = data.get("qr_data", "")
        # Link de boleto (exemplo, pode variar conforme API)
        boleto_url = data.get("boleto_url", "")
        return {
            "qr_code": qr_code_url,
            "boleto_url": boleto_url,
            "valor": f"{valor:.2f}",
            "plano": plano.capitalize(),
            "tipo_pagamento": tipo_pagamento
        }
    except Exception as e:
        # Fallback para QR code fictício
        fake_qr_url = "/static/images/qr_pix_ficticio.png"
        fake_boleto_url = "https://www.mercadopago.com.br/boletos/ficticio"
        return {
            "qr_code": fake_qr_url,
            "boleto_url": fake_boleto_url,
            "valor": f"{valor:.2f}",
            "plano": plano.capitalize(),
            "tipo_pagamento": tipo_pagamento,
            "error": f"Cobrança Mercado Pago não gerada: {str(e)} (exibindo QR/Boleto fictício)"
        }
