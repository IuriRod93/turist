from fastapi import APIRouter, Form, Request, Depends
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from app.services.mercadopago_online_api import gerar_pagamento_online_mercadopago
from app.utils.plano_utils import registrar_log
from app.models.user import User
from app.core.database import get_db

router = APIRouter()

@router.post("/pagamento/empresa/pix")
async def pagamento_empresa_pix(
    request: Request,
    plano: str = Form(...),
    tipo_pagamento: str = Form("pix"),
    db: Session = Depends(get_db)
):
    try:
        resultado = gerar_pagamento_online_mercadopago(plano, tipo_pagamento)
        # Tenta identificar usuário logado (via cookie user_id)
        user_id = request.cookies.get("user_id")
        usuario_nome = None
        if user_id:
            user = db.query(User).filter(User.id == user_id).first()
            if user:
                usuario_nome = user.full_name
        # Registrar log da geração do Pix
        detalhes_log = f"Pix gerado para plano: {plano}. Valor: {resultado.get('valor')}. Copia e Cola: {resultado.get('copia_cola')}. Usuário: {usuario_nome or user_id or '-'}"
        registrar_log(db, acao="Pagamento Pix", detalhes=detalhes_log, usuario_id=user_id)
        return JSONResponse(content=resultado)
    except Exception as e:
        return JSONResponse(content={
            "error": f"Erro inesperado no pagamento: {str(e)}",
            "qr_code": "",
            "valor": "0.00",
            "plano": plano.capitalize(),
            "tipo_pagamento": tipo_pagamento
        })
