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
def hospede_dashboard(request: Request, db: Session = Depends(get_db)):
    import time
    user_id = request.cookies.get("user_id")
    login_time = request.cookies.get("login_time")
    now = int(time.time())
    if not login_time or (now - int(login_time)) > 300:
        return RedirectResponse(url="/hospede/login", status_code=302)
    if not user_id:
        print("Cookie user_id não encontrado!")
        return RedirectResponse(url="/hospede/login", status_code=302)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        print(f"Usuário não encontrado para user_id: {user_id}")
        return RedirectResponse(url="/hospede/login", status_code=302)
    if not hasattr(user, "user_type") or user.user_type != "hospede":
        print(f"Usuário inválido ou tipo diferente: {getattr(user, 'user_type', None)}")
        return RedirectResponse(url="/hospede/login", status_code=302)
    print(f"Usuário retornado do banco: {user.__dict__}")

    # Importar modelos
    from app.models.anuncio import Anuncio
    from app.models.anuncio_quarto import AnuncioQuarto
    from app.models.passeio import Passeio
    from app.models.reserva import Reserva
    from app.models.user import User


    # Buscar anúncios baseado no tipo do usuário logado
    def add_autor_nome(anuncios, user_field="user_id"):
        result = []
        for a in anuncios:
            autor = db.query(User).filter(User.id == getattr(a, user_field, None)).first()
            autor_nome = autor.full_name if autor else "-"
            a_dict = a.__dict__.copy()
            a_dict["autor_nome"] = autor_nome
            result.append(a_dict)
        return result

    hospedagens = db.query(AnuncioQuarto).filter(AnuncioQuarto.tipos != None, AnuncioQuarto.tipos.contains(["hospedagem"])).all()
    hospedagens_data = add_autor_nome(hospedagens, user_field="user_id")

    frotistas = db.query(AnuncioQuarto).filter(AnuncioQuarto.tipos != None, AnuncioQuarto.tipos.contains(["frotista"])).all()
    frotistas_data = add_autor_nome(frotistas, user_field="user_id")

    passeios = db.query(Anuncio).filter(Anuncio.tipos != None, Anuncio.tipos.contains(["passeio"])).all()
    passeios_data = add_autor_nome(passeios, user_field="guia_id")

    guias_agencias = db.query(Anuncio).filter(Anuncio.tipos != None, (Anuncio.tipos.contains(["guia"]) | Anuncio.tipos.contains(["agencia"]))).all()
    guias_agencias_data = add_autor_nome(guias_agencias, user_field="guia_id")

    # Buscar interações dos clientes (reservas) relacionadas aos anúncios do usuário logado
    # Exemplo: reservas em hospedagens, passeios, etc.
    reservas_hospedagens = db.query(Reserva).filter(
        Reserva.anuncio_quarto_id.in_([h.id for h in hospedagens])
    ).all()

    # Preparar dados para o template
    from fastapi.templating import Jinja2Templates
    templates = Jinja2Templates(directory="templates")
    
    # Verificar se o usuário existe
    if not user:
        # Usuário padrão para debug - remover em produção
        user = {
            "full_name": "Usuário Temporário",
            "user_type": "hospede"
        }
    
    # Imprimir informações para debug
    print(f"User ID do cookie: {user_id}")
    print(f"Usuário encontrado: {user}")
    
    return templates.TemplateResponse(
        "hospede/dashboard.html",
        {
            "request": request,
            "user": user,
            "hospedagens": hospedagens_data,
            "frotistas": frotistas_data,
            "passeios": passeios_data,
            "guias_agencias": guias_agencias_data,
            "reservas": reservas_hospedagens,
        }
    )

@router.get("/{id}", response_model=UserResponse)
def obter_hospede(id: int, db: Session = Depends(get_db)):
    hospede = db.query(User).filter(User.id == id, User.tipo == "hospede").first()
    if not hospede:
        raise HTTPException(status_code=404, detail="Hóspede não encontrado.")
    return hospede
