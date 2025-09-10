from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.anuncio_quarto import AnuncioQuarto
from app.models.anuncio import Anuncio

router = APIRouter()

# Corrige erro 405: adiciona GET para /api/v1/anuncios
@router.get("", response_model=List[dict])
def get_anuncios(db: Session = Depends(get_db), tipo: str = Query(None), limit: int = Query(24), q: str = Query(None)):
    from app.models.user import User
    import time
    from fastapi import Request
    request = None
    try:
        import inspect
        for frame in inspect.stack():
            if 'request' in frame.frame.f_locals:
                request = frame.frame.f_locals['request']
                break
    except:
        pass
    if request:
        login_time = request.cookies.get("login_time")
        now = int(time.time())
        if not login_time or (now - int(login_time)) > 300:
            from fastapi.responses import RedirectResponse
            return RedirectResponse(url="/hospede/login", status_code=302)
    anuncios = []
    if tipo == "hospedagem":
        anuncios = db.query(AnuncioQuarto, User).join(
            User, AnuncioQuarto.user_id == User.id
        ).filter(
            (AnuncioQuarto.tipos.contains(["hospedagem"])) |
            (AnuncioQuarto.tipos.contains("hospedagem"))
        ).order_by(AnuncioQuarto.created_at.desc()).limit(limit).all()
        normalizar = lambda x: {
            "id": x[0].id,
            "tipo": "hospedagem",
            "titulo": getattr(x[0], "titulo", "") or getattr(x[0], "quarto", ""),
            "quarto": getattr(x[0], "quarto", ""),
            "valor": getattr(x[0], "valor", 0),
            "descricao": getattr(x[0], "descricao", ""),
            "localidade": getattr(x[0], "localidade", ""),
            "nota": getattr(x[0], "nota", 0),
            "beneficios": getattr(x[0], "beneficios", []),
            "link_contato": getattr(x[0], "link_contato", ""),
            "imagem_principal": getattr(x[0], "imagem_principal", ""),
            "imagens": getattr(x[0], "imagens", []),
            "publicado_por": {
                "id": x[1].id,
                "nome": x[1].full_name,
                "foto": x[1].get_profile_picture_path()
            }
        }
        return [normalizar(a) for a in anuncios]
    elif tipo == "frotista":
        # Fazer join com a tabela de usuários para obter informações do proprietário
        anuncios = db.query(AnuncioQuarto, User).join(
            User, AnuncioQuarto.user_id == User.id
        ).filter(
            (AnuncioQuarto.tipos.contains(["frotista"])) |
            (AnuncioQuarto.tipos.contains(["frota"])) |
            (AnuncioQuarto.tipos.contains("frotista")) |
            (AnuncioQuarto.tipos.contains("frota"))
        ).order_by(AnuncioQuarto.created_at.desc()).limit(limit).all()
        
        normalizar = lambda x: {
            "id": x[0].id,
            "tipo": "frotista",
            "modelo": getattr(x[0], "modelo", ""),
            "titulo": getattr(x[0], "titulo", "") or getattr(x[0], "quarto", ""),
            "valor": getattr(x[0], "valor", 0),
            "descricao": getattr(x[0], "descricao", ""),
            "localidade": getattr(x[0], "localidade", ""),
            "nota": getattr(x[0], "nota", 0),
            "beneficios": getattr(x[0], "beneficios", []),
            "publicado_por": x[1].full_name,  # Nome completo do usuário
            "link_contato": getattr(a, "link_contato", ""),
            "imagem_principal": getattr(a, "imagem_principal", ""),
            "imagens": getattr(a, "imagens", []),
        }
        return [normalizar(a) for a in anuncios]
    elif tipo == "guia":
        anuncios = db.query(Anuncio, User).join(
            User, Anuncio.guia_id == User.id
        ).filter(Anuncio.tipos.contains(["guia"]) | Anuncio.tipos.contains(["agencia"])).order_by(Anuncio.created_at.desc()).limit(limit).all()
        normalizar = lambda x: {
            "id": x[0].id,
            "tipo": "guia",
            "titulo": getattr(x[0], "titulo", ""),
            "tipo_evento": getattr(x[0], "tipo_evento", ""),
            "preco": getattr(x[0], "preco", 0),
            "descricao": getattr(x[0], "descricao", ""),
            "local": getattr(x[0], "local", ""),
            "nota": getattr(x[0], "nota", 0),
            "beneficios": getattr(x[0], "beneficios", []),
            "link_contato": getattr(x[0], "link_contato", ""),
            "imagem_principal": getattr(x[0], "imagem_principal", ""),
            "imagens": getattr(x[0], "imagens", []),
            "publicado_por": x[1].full_name,
        }
        return [normalizar(a) for a in anuncios]
    else:
        # Todos os anúncios
        from fastapi import Request
        request = None
        try:
            import inspect
            for frame in inspect.stack():
                if 'request' in frame.frame.f_locals:
                    request = frame.frame.f_locals['request']
                    break
        except:
            pass
        user_id = None
        if request:
            user_id = request.cookies.get("user_id")
        query = db.query(AnuncioQuarto)
        if user_id:
            query = query.filter(AnuncioQuarto.user_id == int(user_id))
        anuncios_hosp = query.order_by(AnuncioQuarto.created_at.desc()).limit(limit).all()
        anuncios_guia = db.query(Anuncio).order_by(Anuncio.created_at.desc()).limit(limit).all()
        lista = []
        for a in anuncios_hosp:
            lista.append({
                "id": a.id,
                "tipo": "hospedagem" if "hospedagem" in getattr(a, "tipos", []) else "frotista",
                "titulo": getattr(a, "titulo", "") or getattr(a, "quarto", ""),
                "quarto": getattr(a, "quarto", ""),
                "modelo": getattr(a, "modelo", ""),
                "valor": getattr(a, "valor", 0),
                "descricao": getattr(a, "descricao", ""),
                "localidade": getattr(a, "localidade", ""),
                "nota": getattr(a, "nota", 0),
                "beneficios": getattr(a, "beneficios", []),
                "link_contato": getattr(a, "link_contato", ""),
                "imagem_principal": getattr(a, "imagem_principal", ""),
                "imagens": getattr(a, "imagens", []),
            })
        for a in anuncios_guia:
            lista.append({
                "id": a.id,
                "tipo": "guia",
                "titulo": getattr(a, "titulo", ""),
                "tipo_evento": getattr(a, "tipo_evento", ""),
                "preco": getattr(a, "preco", 0),
                "descricao": getattr(a, "descricao", ""),
                "local": getattr(a, "local", ""),
                "nota": getattr(a, "nota", 0),
                "beneficios": getattr(a, "beneficios", []),
                "link_contato": getattr(a, "link_contato", ""),
                "imagem_principal": getattr(a, "imagem_principal", ""),
                "imagens": getattr(a, "imagens", []),
            })
        return lista

from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, Form, Query, Request, Body
from fastapi.responses import HTMLResponse, JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy import or_
from pydantic import BaseModel
from typing import List
import os
import shutil
from datetime import date
from app.core.database import get_db
from app.models.anuncio_quarto import AnuncioQuarto
from app.schemas.anuncio_quarto import AnuncioQuartoResponse
from app.models.anuncio import Anuncio
from app.schemas.anuncio import AnuncioResponse

router = APIRouter()
GUIA_ID_FIXO = 1

class AnuncioTodosResponse(BaseModel):
    hospedagem: list
    frotista: list
    guia: list
    passeio: list = []
    viagem: list = []

@router.get("/todos", response_model=AnuncioTodosResponse)
def listar_todos_anuncios(db: Session = Depends(get_db)):
    # Hospedagem
    hospedagem = db.query(AnuncioQuarto).filter(AnuncioQuarto.tipos.contains(["hospedagem"]))\
        .order_by(AnuncioQuarto.created_at.desc()).all()
    def normalizar_hosp(a):
        imagens = a.imagens if a.imagens else []
        if hasattr(a, 'imagem_principal') and a.imagem_principal and a.imagem_principal not in imagens:
            imagens = [a.imagem_principal] + imagens
        return {
            "id": a.id or "",
            "titulo": getattr(a, "titulo", "") or getattr(a, "quarto", ""),
            "quarto": getattr(a, "quarto", ""),
            "valor": getattr(a, "valor", 0),
            "tipos": getattr(a, "tipos", []),
            "descricao": getattr(a, "descricao", ""),
            "localidade": getattr(a, "localidade", ""),
            "nota": getattr(a, "nota", 0),
            "beneficios": getattr(a, "beneficios", []),
            "detalhes": getattr(a, "detalhes", ""),
            "link_contato": getattr(a, "link_contato", ""),
            "imagem_principal": getattr(a, "imagem_principal", "") or (imagens[0] if imagens else ""),
            "imagens": imagens,
            "created_at": getattr(a, "created_at", ""),
            "user_id": getattr(a, "user_id", None),
        }
    # Frotista
    frotista = db.query(AnuncioQuarto).filter((AnuncioQuarto.tipos.contains(["frota"])) | (AnuncioQuarto.tipos.contains(["frotista"])))\
        .order_by(AnuncioQuarto.created_at.desc()).all()
    def normalizar_frot(a):
        imagens = a.imagens if a.imagens else []
        if hasattr(a, 'imagem_principal') and a.imagem_principal and a.imagem_principal not in imagens:
            imagens = [a.imagem_principal] + imagens
        return {
            "id": a.id or "",
            "titulo": getattr(a, "titulo", "") or getattr(a, "quarto", ""),
            "quarto": getattr(a, "quarto", ""),
            "valor": getattr(a, "valor", 0),
            "tipos": getattr(a, "tipos", []),
            "tipo_frota": getattr(a, "tipo_frota", ""),
            "localidade": getattr(a, "localidade", ""),
            "nota": getattr(a, "nota", 0),
            "beneficios": getattr(a, "beneficios", []),
            "detalhes": getattr(a, "detalhes", ""),
            "link_contato": getattr(a, "link_contato", ""),
            "imagem_principal": getattr(a, "imagem_principal", "") or (imagens[0] if imagens else ""),
            "imagens": imagens,
            "created_at": getattr(a, "created_at", ""),
        }
    # Guia
    guia = db.query(Anuncio).filter((Anuncio.tipos.contains(["guia"])) | (Anuncio.guia_id == 1))\
        .order_by(Anuncio.id.desc()).all()
    def normalizar_guia(a):
        imagens = a.imagens if a.imagens else []
        if hasattr(a, 'imagem_principal') and a.imagem_principal and a.imagem_principal not in imagens:
            imagens = [a.imagem_principal] + imagens
        return {
            "id": a.id or "",
            "titulo": getattr(a, "titulo", ""),
            "tipos": getattr(a, "tipos", []),
            "descricao": getattr(a, "descricao", ""),
            "local": getattr(a, "local", ""),
            "nota": getattr(a, "nota", 0),
            "beneficios": getattr(a, "beneficios", []),
            "link_contato": getattr(a, "link_contato", ""),
            "imagem_principal": getattr(a, "imagem_principal", "") or (imagens[0] if imagens else ""),
            "imagens": imagens,
            "created_at": getattr(a, "created_at", ""),
        }
    # Passeio
    passeio = db.query(Anuncio).filter(Anuncio.tipos.contains(["passeio"])).order_by(Anuncio.id.desc()).all()
    def normalizar_passeio(a):
        imagens = a.imagens if a.imagens else []
        if hasattr(a, 'imagem_principal') and a.imagem_principal and a.imagem_principal not in imagens:
            imagens = [a.imagem_principal] + imagens
        return {
            "id": a.id or "",
            "titulo": getattr(a, "titulo", ""),
            "tipos": getattr(a, "tipos", []),
            "descricao": getattr(a, "descricao", ""),
            "local": getattr(a, "local", ""),
            "nota": getattr(a, "nota", 0),
            "beneficios": getattr(a, "beneficios", []),
            "link_contato": getattr(a, "link_contato", ""),
            "imagem_principal": getattr(a, "imagem_principal", "") or (imagens[0] if imagens else ""),
            "imagens": imagens,
            "created_at": getattr(a, "created_at", ""),
        }
    # Viagem
    viagem = db.query(Anuncio).filter(Anuncio.tipos.contains(["viagem"])).order_by(Anuncio.id.desc()).all()
    def normalizar_viagem(a):
        imagens = a.imagens if a.imagens else []
        if hasattr(a, 'imagem_principal') and a.imagem_principal and a.imagem_principal not in imagens:
            imagens = [a.imagem_principal] + imagens
        return {
            "id": a.id or "",
            "titulo": getattr(a, "titulo", ""),
            "tipos": getattr(a, "tipos", []),
            "descricao": getattr(a, "descricao", ""),
            "local": getattr(a, "local", ""),
            "nota": getattr(a, "nota", 0),
            "beneficios": getattr(a, "beneficios", []),
            "link_contato": getattr(a, "link_contato", ""),
            "imagem_principal": getattr(a, "imagem_principal", "") or (imagens[0] if imagens else ""),
            "imagens": imagens,
            "created_at": getattr(a, "created_at", ""),
        }
    return AnuncioTodosResponse(
        hospedagem=[normalizar_hosp(a) for a in hospedagem],
        frotista=[normalizar_frot(a) for a in frotista],
        guia=[normalizar_guia(a) for a in guia],
        passeio=[normalizar_passeio(a) for a in passeio],
        viagem=[normalizar_viagem(a) for a in viagem],
    )
@router.get("/passeios")
def listar_passeios(db: Session = Depends(get_db), limit: int = 100, offset: int = 0):
    query = db.query(Anuncio).filter(Anuncio.tipos != None, Anuncio.tipos.contains(["passeio"]))
    query = query.order_by(Anuncio.id.desc())
    from fastapi import Request
    request = None
    try:
        import inspect
        for frame in inspect.stack():
            if 'request' in frame.frame.f_locals:
                request = frame.frame.f_locals['request']
                break
    except:
        pass
    user_id = None
    if request:
        user_id = request.cookies.get("user_id")
    if user_id:
        query = query.filter(Anuncio.user_id == int(user_id))
    passeios = query.offset(max(offset, 0)).limit(max(min(limit, 500), 1)).all()
    def normalizar(a):
        return {
            "id": a.id,
            "tipos": a.tipos or ([a.tipo_evento.lower()] if a.tipo_evento else []),
            "tipo_evento": a.tipo_evento,
            "titulo": a.titulo,
            "descricao": a.descricao,
            "localidade": a.local,
            "valor": a.preco,
            "nota": None,
            "beneficios": [],
            "link_contato": a.link_contato,
            "imagem_principal": a.imagens[0] if a.imagens and len(a.imagens) > 0 else None,
            "imagens": a.imagens,
            "data_evento": str(a.data_evento) if a.data_evento else None,
            "created_at": None,
        }
    return [normalizar(a) for a in passeios]

# Hospedagens (quartos)
@router.get("/hospedagens", response_model=list[AnuncioQuartoResponse])
def listar_hospedagens(
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    query = db.query(AnuncioQuarto).filter(AnuncioQuarto.tipos.contains(["hospedagem"]))
    query = query.order_by(AnuncioQuarto.created_at.desc())
    return query.offset(max(offset, 0)).limit(max(min(limit, 500), 1)).all()

# Frotistas (frotas)
@router.get("/frotistas", response_model=list[AnuncioQuartoResponse])
def listar_frotistas(
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    # Aceita tanto 'frota' quanto 'frotista' no campo tipos
    query = db.query(AnuncioQuarto).filter(
        (AnuncioQuarto.tipos.contains(["frota"])) | (AnuncioQuarto.tipos.contains(["frotista"]))
    )
    query = query.order_by(AnuncioQuarto.created_at.desc())
    return query.offset(max(offset, 0)).limit(max(min(limit, 500), 1)).all()

# Guias/Eventos (lista principal)
@router.get("/guias", response_model=list[AnuncioResponse])
def listar_guias(
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    # Retorna eventos, passeios e todos anúncios do guia padrão
    from fastapi import Request
    request = None
    try:
        import inspect
        for frame in inspect.stack():
            if 'request' in frame.frame.f_locals:
                request = frame.frame.f_locals['request']
                break
    except:
        pass
    user_id = None
    if request:
        user_id = request.cookies.get("user_id")
    from sqlalchemy.orm import joinedload
    query = db.query(Anuncio).options(joinedload(Anuncio.guia)).filter(
        ((Anuncio.tipos.contains(["evento"])) |
        (Anuncio.tipos.contains(["passeio"])) |
        (Anuncio.guia_id == GUIA_ID_FIXO))
    )
    if user_id:
        query = query.filter(Anuncio.user_id == int(user_id))
    query = query.order_by(Anuncio.id.desc())
    anuncios = query.offset(max(offset, 0)).limit(max(min(limit, 500), 1)).all()
    from app.models.user import User
    def normalizar(a):
        publicado_por = "Usuário Anônimo"
        foto_publicado_por = "/static/images/avatar.png"
        guia_id = getattr(a, 'guia_id', None)
        if guia_id:
            guia = db.query(User).filter(User.id == guia_id).first()
            if guia:
                publicado_por = getattr(guia, 'full_name', None) or getattr(guia, 'username', None) or "Usuário Anônimo"
                foto_publicado_por = getattr(guia, 'avatar_url', None) or "/static/images/avatar.png"
        return {
            "id": a.id,
            "titulo": a.titulo or "",
            "tipo_evento": a.tipo_evento or "",
            "tipos": a.tipos or [],
            "descricao": a.descricao or "",
            "local": a.local or "",
            "data_evento": a.data_evento,
            "preco": a.preco,
            "link_contato": a.link_contato or "",
            "imagens": a.imagens or [],
            "beneficios": a.beneficios or [],
            "guia_id": a.guia_id,
            "publicado_por": publicado_por,
            "foto_publicado_por": foto_publicado_por,
            "created_at": getattr(a, "created_at", None)
        }
    # Retorna apenas anúncios válidos
    return [normalizar(a) for a in anuncios if a.titulo and a.descricao and a.local and len(a.titulo) >= 3 and len(a.descricao) >= 5 and len(a.local) >= 3]
# Alias para compatibilidade: alguns templates/JS chamam /api/v1/anuncios/guia
@router.get("/guia", response_model=list[AnuncioResponse])
def listar_guias_alias(
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    return listar_guias(limit=limit, offset=offset, db=db)

# Endpoint para buscar um anúncio de guia específico por ID
@router.get("/guia/{id}", response_model=AnuncioResponse)
def obter_anuncio_guia(id: int, db: Session = Depends(get_db)):
    anuncio = db.query(Anuncio).filter(Anuncio.id == id).first()
    if not anuncio:
        raise HTTPException(status_code=404, detail="Anúncio de guia não encontrado.")
    return anuncio


@router.post("/guia", response_model=AnuncioResponse, status_code=201)
async def criar_anuncio_guia(
    titulo: str = Form(...),
    tipo_evento: str = Form(None),
    descricao: str = Form(...),
    local: str = Form(...),
    data_evento: str = Form(None),
    preco: float = Form(None),
    link_contato: str = Form(None),
    imagens: list[UploadFile] = File(None),
    beneficios: str | list[str] = Form(None),
    # tipos removido do formulário, será definido automaticamente
    db: Session = Depends(get_db),
    guia_id: int = Form(None)
):
    import os
    from datetime import datetime
    from app.models.user import User
    from app.utils.plano_utils import get_limite_anuncios_plano

    # Validação de usuário ativo e limite de anúncios do plano
    if guia_id:
        user = db.query(User).filter(User.id == guia_id).first()
        if not user:
            raise HTTPException(status_code=403, detail="Usuário não encontrado.")
        if not user.is_active:
            raise HTTPException(status_code=403, detail="Acesso não liberado pelo admin.")
        limite = get_limite_anuncios_plano(user.plano)
        anuncios_count = db.query(Anuncio).filter(Anuncio.guia_id == guia_id).count()
        if anuncios_count >= limite:
            raise HTTPException(status_code=403, detail=f"Limite de anúncios do plano ({user.plano}) atingido.")
    # Não exige guia_id, não valida usuário, cria anúncio normalmente
    UPLOAD_DIR = "uploads/anuncios"
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    imagens_urls = []
    if imagens:
        for img in imagens:
            ext = os.path.splitext(img.filename)[-1]
            nome_arquivo = f"anuncio_{datetime.now().strftime('%Y%m%d%H%M%S%f')}{ext}"
            caminho = os.path.join(UPLOAD_DIR, nome_arquivo)
            with open(caminho, "wb") as f:
                f.write(await img.read())
            imagens_urls.append(f"/uploads/anuncios/{nome_arquivo}")
    # Converte data_evento de string para date, se necessário
    data_evento_date = None
    if data_evento:
        try:
            data_evento_date = datetime.strptime(data_evento, "%Y-%m-%d").date()
        except Exception:
            data_evento_date = None
    # Define tipo automaticamente para eventos/viagens
    tipos_list = ["evento"]
    if tipo_evento:
        tipos_list = [tipo_evento.lower()]

    # Aceita beneficios como lista (vários campos) ou string separada por vírgula
    beneficios_list = []
    if beneficios:
        if isinstance(beneficios, list):
            beneficios_list = [b.strip() for b in beneficios if b.strip()]
        elif isinstance(beneficios, str):
            beneficios_list = [b.strip() for b in beneficios.split(',') if b.strip()]

    # Validação extra para campos obrigatórios
    if not titulo or len(titulo.strip()) < 3:
        raise HTTPException(status_code=422, detail="O título deve ter pelo menos 3 caracteres.")
    if not descricao or len(descricao.strip()) < 5:
        raise HTTPException(status_code=422, detail="A descrição deve ter pelo menos 5 caracteres.")
    if not local or len(local.strip()) < 3:
        raise HTTPException(status_code=422, detail="O local deve ter pelo menos 3 caracteres.")

    anuncio_dict = dict(
        titulo=titulo,
        tipo_evento=tipo_evento,
        tipos=tipos_list,
        descricao=descricao,
        local=local,
        data_evento=data_evento_date,
        preco=preco,
        link_contato=link_contato,
        imagens=imagens_urls,
        guia_id=guia_id,
        beneficios=beneficios_list
    )
    # Se o esquema do banco exigir guia_id NOT NULL, usa um guia padrão (GUIA_ID_FIXO)
    if anuncio_dict.get('guia_id') is None:
        try:
            anuncio_dict['guia_id'] = GUIA_ID_FIXO
        except NameError:
            anuncio_dict['guia_id'] = 1

    novo = Anuncio(**anuncio_dict)
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

UPLOAD_DIR = "uploads/anuncios"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.get("/{id}", response_model=AnuncioQuartoResponse)
def obter_anuncio(id: int, db: Session = Depends(get_db)):
    anuncio = db.query(AnuncioQuarto).filter(AnuncioQuarto.id == id).first()
    if not anuncio:
        raise HTTPException(status_code=404, detail="Anúncio não encontrado.")
    # Garante que imagem_principal e imagens sempre são válidos
    imagens = anuncio.imagens if anuncio.imagens else []
    if anuncio.imagem_principal and anuncio.imagem_principal not in imagens:
        imagens = [anuncio.imagem_principal] + imagens
    return {
        **anuncio.__dict__,
        "imagem_principal": anuncio.imagem_principal or (imagens[0] if imagens else None),
        "imagens": imagens,
    }


# Endpoint UNIFICADO para criação de anúncios de qualquer tipo (hospedagem, frotista, guia, passeio, viagem)
@router.post("/")
async def criar_anuncio(
    request: Request,
    db: Session = Depends(get_db),
    anuncio: dict = Body(default=None),
    quarto: str | None = Form(default=None),
    quartoFrota: str | None = Form(default=None),
    valor: str | None = Form(default=None),
    valorFrota: float | None = Form(default=None),
    valorGuia: float | None = Form(default=None),
    valorPasseio: float | None = Form(default=None),
    valorViagem: float | None = Form(default=None),
    descricao: str | None = Form(default=None),
    detalhes: str | None = Form(default=None),
    titulo: str | None = Form(default=None),
    localidade: str | None = Form(default=None),
    localidadeFrota: str | None = Form(default=None),
    localGuia: str | None = Form(default=None),
    localPasseio: str | None = Form(default=None),
    localViagem: str | None = Form(default=None),
    nota: float | None = Form(default=None),
    beneficios: str | None = Form(default=None, description="lista separada por vírgulas"),
    link_contato: str | None = Form(default=None),
    imagem_principal: UploadFile | None = File(default=None),
    imagens: list[UploadFile] = File(default_factory=list),
    tipos: str | None = Form(default=None),
    tipo_veiculo: str | None = Form(default=None),
    tipo_evento: str | None = Form(default=None),
    guia_id: int | None = Form(default=None),
    user_id: int | None = Form(default=None),
):
    import json
    # Detecta se veio JSON puro
    if anuncio:
        # Se veio via JSON, usa os dados do dict
        data = anuncio.copy()
        # Normaliza tipos
        tipos_final = data.get("tipos", ["hospedagem"])
        if isinstance(tipos_final, str):
            try:
                tipos_final = json.loads(tipos_final) if tipos_final.startswith("[") else [tipos_final]
            except Exception:
                tipos_final = [tipos_final]
        # Trata alias 'frota' como 'frotista'
        tipos_final = ["frotista" if t == "frota" else t for t in tipos_final]
        data["tipos"] = tipos_final
        # Normaliza beneficios
        if "beneficios" in data and isinstance(data["beneficios"], str):
            data["beneficios"] = [b.strip() for b in data["beneficios"].split(",")]
        # Normaliza valor
        if "valor" not in data:
            for k in ["valorFrota", "valorGuia", "valorPasseio", "valorViagem"]:
                if k in data:
                    data["valor"] = data[k]
                    break
        # Normaliza quarto
        if "quarto" not in data:
            if "quartoFrota" in data:
                data["quarto"] = data["quartoFrota"]
        # Normaliza localidade/local
        if "localidade" not in data:
            if "localidadeFrota" in data:
                data["localidade"] = data["localidadeFrota"]
        if "local" not in data:
            for k in ["localGuia", "localPasseio", "localViagem"]:
                if k in data:
                    data["local"] = data[k]
                    break
        # Salva user_id se vier
        if "user_id" not in data and user_id is not None:
            data["user_id"] = user_id
        # Remove campos None
        data = {k: v for k, v in data.items() if v is not None}
    else:
        # Se veio via Form, monta como antes
        tipos_final = ["hospedagem"]
        if tipos:
            try:
                tipos_final = json.loads(tipos) if isinstance(tipos, str) and tipos.startswith("[") else [tipos]
            except Exception:
                tipos_final = [tipos]
        # Trata alias 'frota' como 'frotista'
        tipos_final = ["frotista" if t == "frota" else t for t in tipos_final]
        # Monta o dict dos dados do formulário
        # Garantir que valor seja float
        def parse_valor(v):
            try:
                return float(v)
            except (TypeError, ValueError):
                return None
        valor_final = valor or valorFrota or valorGuia or valorPasseio or valorViagem
        valor_final = parse_valor(valor_final)
        data = {
            "quarto": quarto or quartoFrota or (titulo if (not quarto and titulo) else None),
            "valor": valor_final,
            "descricao": descricao,
            "detalhes": detalhes,
            "titulo": titulo,
            "localidade": localidade or localidadeFrota,
            "local": localGuia or localPasseio or localViagem,
            "nota": nota,
            "beneficios": [b.strip() for b in beneficios.split(",") if beneficios] if beneficios else [],
            "link_contato": link_contato,
            "tipos": tipos_final,
            "tipo_veiculo": tipo_veiculo,
            "tipo_evento": tipo_evento,
            "guia_id": guia_id,
            "user_id": user_id,
        }
        # Remove campos None
        data = {k: v for k, v in data.items() if v is not None}
        # Garante que tipo está definido antes de usar
        tipo = tipos_final[0] if tipos_final and len(tipos_final) > 0 else "hospedagem"
        # Remove 'nota' para tipos que não usam esse campo
        if 'nota' in data and tipo not in ['hospedagem', 'frotista']:
            data.pop('nota')
        data = {k: v for k, v in data.items() if v is not None}

    # Validação dos campos obrigatórios por tipo
    # Verifica limite de anúncios por plano
    if user_id:
        from app.models.user import User
        usuario = db.query(User).filter(User.id == user_id).first()
        if usuario:
            plano = usuario.plano or 'basico'
            limites = {'basico': 5, 'pro': 10, 'premium': 20}
            limite = limites.get(plano, 5)
            # Conta anúncios ativos do usuário
            total_anuncios = db.query(AnuncioQuarto).filter(AnuncioQuarto.user_id == user_id).count()
            if total_anuncios >= limite:
                raise HTTPException(status_code=403, detail=f"Limite de anúncios atingido para o plano {plano.capitalize()}.")
    obrigatorios = []
    tipo = data["tipos"][0] if "tipos" in data and data["tipos"] else "hospedagem"
    # Normaliza tipo alias
    if tipo == "frota":
        tipo = "frotista"
    # Mapear campo legado 'tipo_veiculo' para campos existentes do modelo
    # evita passar 'tipo_veiculo' diretamente para o construtor do SQLAlchemy
    if 'tipo_veiculo' in data:
        tipo_v = data.pop('tipo_veiculo')
        # mapear para tipo_frota quando não existir
        if 'tipo_frota' not in data or not data.get('tipo_frota'):
            data['tipo_frota'] = tipo_v
        # também preencher 'modelo' se estiver vazio (útil para frotistas)
        if 'modelo' not in data or not data.get('modelo'):
            data['modelo'] = tipo_v
    if tipo == "hospedagem":
        obrigatorios = ["quarto", "valor", "descricao"]
    elif tipo == "frotista":
        obrigatorios = ["quarto", "valor", "descricao"]
    elif tipo == "guia":
        obrigatorios = ["titulo", "descricao", "local"]
    elif tipo == "passeio":
        obrigatorios = ["titulo", "descricao", "local"]
    elif tipo == "viagem":
        obrigatorios = ["titulo", "descricao", "local"]
    faltando = [campo for campo in obrigatorios if campo not in data or not data[campo]]
    if faltando:
        raise HTTPException(status_code=422, detail=f"Campos obrigatórios ausentes: {', '.join(faltando)}")

    # Remove campo 'local' se não existir no modelo
    if 'local' in data and tipo in ['hospedagem', 'frotista']:
        data.pop('local')

    # Remove campo 'nota' se não existir no modelo Anuncio
    if 'nota' in data and tipo not in ['hospedagem', 'frotista']:
        data.pop('nota')
    # Garante que guia_id nunca seja None para tipos que exigem
    if tipo in ['guia', 'passeio', 'viagem']:
        if 'guia_id' not in data or data['guia_id'] is None:
            data['guia_id'] = 1  # valor fixo para testes, troque por um ID válido
        if 'local' not in data or data['local'] is None:
            data['local'] = ''
    # Garante que guia_id nunca seja None para tipos que exigem
    if tipo in ['guia', 'passeio', 'viagem']:
        if 'guia_id' not in data or data['guia_id'] is None:
            data['guia_id'] = 1  # valor fixo para testes, troque por um ID válido
    # Decide qual modelo criar
    if tipo in ['guia', 'passeio', 'viagem']:
        data['guia_id'] = 1  # Sempre define guia_id como 1 para esses tipos
    print('DEBUG ANUNCIO DATA:', data)
    # Garante que guia_id nunca seja removido por filtragem
    data_final = data.copy()
    if 'guia_id' not in data_final or data_final['guia_id'] is None:
        data_final['guia_id'] = 1
    if tipo in ['hospedagem', 'frotista']:
        # Remove guia_id se existir
        if 'guia_id' in data_final:
            data_final.pop('guia_id')
        novo_anuncio = AnuncioQuarto(**data_final)
    else:
        novo_anuncio = Anuncio(**data_final)

    # Imagens (apenas se veio via Form)
    UPLOAD_DIR = "uploads/anuncios"
    import os, shutil
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    if imagem_principal is not None and imagem_principal.filename:
        path = os.path.join(UPLOAD_DIR, imagem_principal.filename)
        if not os.path.isdir(path):
            with open(path, "wb") as f:
                shutil.copyfileobj(imagem_principal.file, f)
            novo_anuncio.imagem_principal = "/" + path.replace("\\", "/") if not path.startswith("/") else path.replace("\\", "/")
    if imagens:
        saved = []
        for img in imagens[:5]:
            if img and img.filename:
                p = os.path.join(UPLOAD_DIR, img.filename)
                if not os.path.isdir(p):
                    with open(p, "wb") as f:
                        shutil.copyfileobj(img.file, f)
                    saved.append("/" + p.replace("\\", "/") if not p.startswith("/") else p.replace("\\", "/"))
        if saved:
            novo_anuncio.imagens = saved
    db.add(novo_anuncio)
    db.commit()
    db.refresh(novo_anuncio)
    return novo_anuncio

@router.delete("/{id}", status_code=204)
def excluir_anuncio(id: int, db: Session = Depends(get_db)):
    anuncio = db.query(AnuncioQuarto).filter(AnuncioQuarto.id == id).first()
    if not anuncio:
        from app.models.anuncio import Anuncio
        anuncio = db.query(Anuncio).filter(Anuncio.id == id).first()
        if not anuncio:
            raise HTTPException(status_code=404, detail="Anúncio não encontrado.")
    db.delete(anuncio)
    db.commit()
    return None
