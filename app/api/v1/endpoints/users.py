
from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
import os

router = APIRouter()

# Endpoint para upload de foto de perfil
@router.post("/avatar")
async def upload_avatar(request: Request, db: Session = Depends(get_db), foto: UploadFile = File(...)):
    """
    Faz upload da foto de perfil do usuário autenticado.
    
    Parâmetros:
        foto (UploadFile): Arquivo de imagem enviado via multipart/form-data.
    
    Exemplo de resposta:
    {
        "avatar_url": "/uploads/usuarios/user_1.png"
    }
    """
    user_id = request.cookies.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Não autenticado")
    usuario = db.query(User).filter(User.id == int(user_id)).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    pasta_upload = "uploads/usuarios"
    os.makedirs(pasta_upload, exist_ok=True)
    ext = os.path.splitext(foto.filename)[1]
    nome_arquivo = f"user_{usuario.id}{ext}"
    caminho_arquivo = os.path.join(pasta_upload, nome_arquivo)
    with open(caminho_arquivo, "wb") as f:
        f.write(await foto.read())
    usuario.avatar_url = f"/{caminho_arquivo.replace('\\', '/')}"
    db.commit()
    return {"avatar_url": usuario.avatar_url}

@router.get("/test")
def test():
    """
    Endpoint de teste para usuários.
    
    Exemplo de resposta:
    {
        "msg": "users ok"
    }
    """
    return {"msg": "users ok"}

# Endpoint para retornar dados do usuário logado
@router.get("/me")
def get_me(request: Request, db: Session = Depends(get_db)):
    """
    Retorna os dados do usuário autenticado.
    
    Exemplo de resposta:
    {
        "id": 1,
        "username": "joaosilva",
        "email": "joao@exemplo.com",
        "full_name": "João Silva",
        "avatar_url": "/uploads/usuarios/user_1.png",
        ...
    }
    """
    user_id = request.cookies.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Não autenticado")
    usuario = db.query(User).filter(User.id == int(user_id)).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return {
        "id": usuario.id,
        "full_name": usuario.full_name,
        "username": usuario.username,
        "email": usuario.email,
        "user_type": usuario.user_type,
        "phone": usuario.phone,
        "document": usuario.document,
        "plano": usuario.plano,
        "avatar_url": usuario.avatar_url,
    }
