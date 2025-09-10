
from fastapi import APIRouter, Request, UploadFile, File, Form, Depends
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi import status
import os
import json
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User

router = APIRouter()
templates = Jinja2Templates(directory="templates")
UPLOAD_DIR = "uploads/usuarios"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Mock: banco de dados em memória para exemplo
CLIENTES = {}

def save_foto_perfil(file: UploadFile, email: str) -> str:
    ext = os.path.splitext(file.filename)[1]
    # Sanitize email for folder name
    safe_email = email.replace('@', '_').replace('.', '_')
    user_dir = os.path.join(UPLOAD_DIR, safe_email)
    os.makedirs(user_dir, exist_ok=True)
    filename = f"foto_perfil{ext}"
    path = os.path.join(user_dir, filename)
    with open(path, "wb") as f:
        f.write(file.file.read())
    return f"/uploads/usuarios/{safe_email}/{filename}"

@router.post("/cliente/register")
async def cliente_register(
    request: Request,
    nome: str = Form(...),
    email: str = Form(...),
    telefone: str = Form(...),
    password: str = Form(...),
    foto_perfil: UploadFile = File(None)
):
    foto_url = None
    if foto_perfil:
        foto_url = save_foto_perfil(foto_perfil, email)
    # Sanitize email for folder name
    safe_email = email.replace('@', '_').replace('.', '_')
    user_dir = os.path.join(UPLOAD_DIR, safe_email)
    os.makedirs(user_dir, exist_ok=True)
    dados = {
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "foto_perfil": foto_url,
        "data_cadastro": "2025-08-19"
    }
    CLIENTES[email] = dados
    # Salva JSON
    with open(os.path.join(user_dir, "dados.json"), "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
    return RedirectResponse(url="/cliente/perfil?email="+email, status_code=status.HTTP_303_SEE_OTHER)



@router.get("/cliente/perfil")
async def cliente_perfil(request: Request, db: Session = Depends(get_db)):
    import time
    user_id = request.cookies.get("user_id")
    login_time = request.cookies.get("login_time")
    now = int(time.time())
    if not login_time or (now - int(login_time)) > 300:
        from fastapi.responses import RedirectResponse
        return RedirectResponse(url="/hospede/login", status_code=302)
    if not user_id:
        return RedirectResponse(url="/hospede/login", status_code=302)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return RedirectResponse(url="/hospede/login", status_code=302)
    # Sanitize email for folder name
    email = user.email
    safe_email = email.replace('@', '_').replace('.', '_')
    foto_perfil = None
    if user.avatar_url:
        if '/uploads/usuarios/' in user.avatar_url:
            foto_perfil = user.avatar_url.replace(email, safe_email)
        else:
            foto_perfil = user.avatar_url
    cliente = {
        "nome": user.full_name,
        "email": email,
        "telefone": user.phone,
        "foto_perfil": foto_perfil,
        "data_cadastro": user.created_at.strftime("%Y-%m-%d") if user.created_at else "2025-08-19"
    }
    return templates.TemplateResponse("cliente/perfil.html", {"request": request, "cliente": cliente})
