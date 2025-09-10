
from fastapi import APIRouter, Request, UploadFile, File, Form, Depends, Query
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi import status
import os
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from .cliente_perfil import save_foto_perfil

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/cliente/editar_perfil")
async def editar_perfil_get(request: Request, email: str = "cliente@exemplo.com", db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == email).first()
    safe_email = email.replace('@', '_').replace('.', '_')
    foto_perfil = None
    if user and user.avatar_url:
        if '/uploads/usuarios/' in user.avatar_url:
            foto_perfil = user.avatar_url.replace(email, safe_email)
        else:
            foto_perfil = user.avatar_url
    cliente = {
        "nome": user.full_name if user else "Cliente Exemplo",
        "email": email,
        "telefone": user.phone if user else "",
        "foto_perfil": foto_perfil,
        "data_cadastro": user.created_at.strftime("%Y-%m-%d") if user and user.created_at else "2025-08-19"
    }
    return templates.TemplateResponse("cliente/editar_perfil.html", {"request": request, "cliente": cliente})

from fastapi import Query


@router.post("/cliente/editar_perfil")
async def editar_perfil_post(
    request: Request,
    nome: str = Form(...),
    telefone: str = Form(""),
    foto_perfil: UploadFile = File(None),
    email: str = Form(None),
    email_query: str = Query(None),
    db: Session = Depends(get_db)
):
    email_final = email or email_query
    if not email_final:
        return templates.TemplateResponse("cliente/editar_perfil.html", {"request": request, "cliente": {"nome": nome, "telefone": telefone, "email": "", "foto_perfil": None, "data_cadastro": ""}, "erro": "Email não informado."})
    safe_email = email_final.replace('@', '_').replace('.', '_')
    user = db.query(User).filter(User.email == email_final).first()
    foto_url = None
    if foto_perfil:
        foto_url = save_foto_perfil(foto_perfil, email_final)
        # Corrige o caminho salvo no banco
        if '/uploads/usuarios/' in foto_url:
            foto_url = foto_url.replace(email_final, safe_email)
    if user:
        user.full_name = nome
        user.phone = telefone
        if foto_url:
            user.avatar_url = foto_url
        db.commit()
    return RedirectResponse(url=f"/cliente/perfil?email={email_final}", status_code=status.HTTP_303_SEE_OTHER)
