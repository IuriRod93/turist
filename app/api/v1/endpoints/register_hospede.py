from fastapi import APIRouter, Request, Form, UploadFile, File, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
import os

router = APIRouter()

@router.post("/hospede")
async def register_hospede(
    request: Request,
    username: str = Form(...),
    full_name: str = Form(...),
    email: str = Form(...),
    telefone: str = Form(...),
    cnpj: str = Form(...),
    password: str = Form(...),
    foto_perfil: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    # Verifica se já existe usuário
    if db.query(User).filter(User.email == email).first():
        return {"error": "E-mail já cadastrado."}
    # Cria usuário hóspede com campos corretos
    user = User(
        username=username,
        full_name=full_name,
        email=email,
        phone=telefone,
        document=cnpj,
        user_type="hospede"
    )
    user.set_password(password)
    db.add(user)
    db.commit()
    db.refresh(user)
    # Salva foto de perfil se enviada
    if foto_perfil:
        ext = os.path.splitext(foto_perfil.filename)[1]
        safe_email = email.replace('@', '_').replace('.', '_')
        user_dir = os.path.join("uploads/usuarios", safe_email)
        os.makedirs(user_dir, exist_ok=True)
        filename = f"foto_perfil{ext}"
        path = os.path.join(user_dir, filename)
        with open(path, "wb") as f:
            f.write(foto_perfil.file.read())
    # Gerar QR Code Pix (stub)
    import qrcode
    pix_code = f"00020126580014BR.GOV.BCB.PIX0136{email}@pix.com.br52040000530398654041.005802BR5920{full_name}6009Sao Paulo62070503***6304ABCD"
    qr = qrcode.make(pix_code)
    safe_email = email.replace('@', '_').replace('.', '_')
    user_dir = os.path.join("uploads/usuarios", safe_email)
    os.makedirs(user_dir, exist_ok=True)
    qr_path = os.path.join(user_dir, f"{safe_email}_pix_qr.png")
    qr.save(qr_path)
    # Redireciona para página de pagamento após cadastro
    return RedirectResponse(url="/pagamento_empresa.html", status_code=303)
