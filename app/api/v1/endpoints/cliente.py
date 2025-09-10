# Endpoint para ranking de usuários mais requisitados
from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse
from sqlalchemy import func
templates = Jinja2Templates(directory="templates")
router = APIRouter()

@router.get("/cliente/ranking-usuarios", response_class=HTMLResponse)
def ranking_usuarios(request: Request, db: Session = Depends(get_db)):
    from app.models.user import User
    from app.models.reserva import Reserva
    from app.models.anuncio import Anuncio
    # Busca todos usuários que criaram anúncios
    usuarios_com_anuncios = db.query(User).join(Anuncio, Anuncio.guia_id == User.id).distinct().all()
    # Para cada usuário, conta reservas recebidas em seus anúncios
    ranking = []
    for usuario in usuarios_com_anuncios:
        total_reservas = db.query(func.count(Reserva.id)).join(Anuncio, Reserva.passeio_id == Anuncio.id).filter(Anuncio.guia_id == usuario.id).scalar()
        ranking.append({
            "id": usuario.id,
            "full_name": usuario.full_name,
            "username": usuario.username,
            "email": usuario.email,
            "plano": usuario.plano,
            "is_active": usuario.is_active,
            "total_reservas": total_reservas or 0
        })
    # Ordena pelo total de reservas recebidas
    ranking = sorted(ranking, key=lambda x: x["total_reservas"], reverse=True)
    return templates.TemplateResponse("cliente/ranking_usuarios.html", {"request": request, "ranking": ranking})
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from fastapi.templating import Jinja2Templates
templates = Jinja2Templates(directory="templates")

router = APIRouter()

# Página de colaboradores (todos usuários cadastrados)
@router.get("/cliente/colaboradores", response_class=HTMLResponse)
def colaboradores(request: Request, db: Session = Depends(get_db)):
    colaboradores = db.query(User).all()
    return templates.TemplateResponse("cliente/colaboradores.html", {"request": request, "colaboradores": colaboradores})
from fastapi import APIRouter, HTTPException, Depends, Request
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse


router = APIRouter()

from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
@router.get("/dashboard", response_class=None)
def cliente_dashboard(request: Request, db: Session = Depends(get_db)):
    user_id = request.cookies.get("user_id")
    if not user_id:
        return RedirectResponse(url="/cliente/login", status_code=302)
    user = db.query(User).filter(User.id == user_id).first()
    if not user or user.user_type != "cliente":
        return RedirectResponse(url="/cliente/login", status_code=302)
    from fastapi.templating import Jinja2Templates
    templates = Jinja2Templates(directory="templates")
    return templates.TemplateResponse("cliente/dashboard.html", {"request": request, "user": user})

@router.get("/", response_model=list[UserResponse])
def listar_clientes(db: Session = Depends(get_db)):
    clientes = db.query(User).filter(User.user_type == "cliente").all()
    if not clientes:
        raise HTTPException(status_code=404, detail="Nenhum cliente encontrado.")
    return clientes

@router.get("/{id}", response_model=UserResponse)
def obter_cliente(id: int, db: Session = Depends(get_db)):
    cliente = db.query(User).filter(User.id == id, User.user_type == "cliente").first()
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado.")
    return cliente
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User
from app.models.anuncio import Anuncio
from fastapi.templating import Jinja2Templates
templates = Jinja2Templates(directory="templates")

router = APIRouter()

# Página de frotistas para clientes
@router.get("/cliente/frotistas", response_class=HTMLResponse)
def cliente_frotistas(request: Request, db: Session = Depends(get_db)):
    from app.models.anuncio_quarto import AnuncioQuarto
    anuncios_frotistas = db.query(AnuncioQuarto).filter(AnuncioQuarto.tipos.contains(["frotista"])).all()

    def serialize(obj):
        if hasattr(obj, 'isoformat'):
            return obj.isoformat()
        elif isinstance(obj, dict):
            result = {k: serialize(v) for k, v in obj.items()}
            # Garante que beneficios seja lista de strings
            if 'beneficios' in result:
                if isinstance(result['beneficios'], str):
                    result['beneficios'] = [result['beneficios']]
                elif not isinstance(result['beneficios'], list):
                    result['beneficios'] = []
            return result
        elif isinstance(obj, list):
            return [serialize(v) for v in obj]
        else:
            return obj

    anuncios_dict = []
    for a in anuncios_frotistas:
        d = a.__dict__.copy()
        d.pop('_sa_instance_state', None)
        d = serialize(d)
        anuncios_dict.append(d)
    return templates.TemplateResponse("cliente/frotistas.html", {"request": request, "anuncios_frotistas": anuncios_dict})
