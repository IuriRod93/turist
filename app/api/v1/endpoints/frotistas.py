
from fastapi import APIRouter, HTTPException, Depends, Form, Request
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.models.passeio import Veiculo
from app.schemas.user import UserResponse

router = APIRouter()

@router.get("/dashboard", response_class=HTMLResponse)
def frotista_dashboard(request: Request, db: Session = Depends(get_db)):
    user_id = request.cookies.get("user_id")
    if not user_id:
        return RedirectResponse(url="/frotista/login", status_code=302)
    user = db.query(User).filter(User.id == user_id).first()
    if not user or user.user_type != "frotista":
        return RedirectResponse(url="/frotista/login", status_code=302)
    templates = Jinja2Templates(directory="templates")
    return templates.TemplateResponse("frotista/dashboard.html", {"request": request, "user": user})

@router.post("/", response_model=UserResponse)
def criar_frotista(
    nome_frota: str = Form(...),
    veiculo: str = Form(...),
    contato: str = Form(...),
    db: Session = Depends(get_db)
):
    # Cria usuário do tipo frotista
    novo_frotista = User(
        username=nome_frota.lower().replace(" ", "_") + "_frotista",
        full_name=nome_frota,
        email=f"{nome_frota.lower().replace(' ', '_')}@turist.com.br",
        hashed_password="123456",  # senha padrão, deve ser alterada depois
        user_type="frotista",
        phone=contato,
        is_active=True,
        is_verified=False
    )
    db.add(novo_frotista)
    db.commit()
    db.refresh(novo_frotista)
    # Cria veículo associado
    novo_veiculo = Veiculo(
        modelo=veiculo,
        placa="",
        capacidade=0,
        tipo="",
        foto="",
        frotista_id=novo_frotista.id,
        ativo=True
    )
    db.add(novo_veiculo)
    db.commit()
    return novo_frotista
