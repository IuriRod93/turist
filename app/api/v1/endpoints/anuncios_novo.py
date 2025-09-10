@router.delete("/frotistas/{anuncio_id}", response_model=dict)
def delete_anuncio_frotista(anuncio_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    anuncio = db.query(Anuncio).filter(Anuncio.id == anuncio_id, Anuncio.guia_id == user.id, Anuncio.tipo == "frotista").first()
    if not anuncio:
        raise HTTPException(status_code=404, detail="Anúncio não encontrado ou não pertence ao usuário")
    db.delete(anuncio)
    db.commit()
    return {"detail": "Anúncio apagado com sucesso"}
@router.delete("/guia/{anuncio_id}", response_model=dict)
def delete_anuncio_guia(anuncio_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    anuncio = db.query(Anuncio).filter(Anuncio.id == anuncio_id, Anuncio.guia_id == user.id, Anuncio.tipo == "guia").first()
    if not anuncio:
        raise HTTPException(status_code=404, detail="Anúncio não encontrado ou não pertence ao usuário")
    db.delete(anuncio)
    db.commit()
    return {"detail": "Anúncio apagado com sucesso"}
@router.delete("/{anuncio_id}", response_model=dict)
def delete_anuncio(anuncio_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    anuncio = db.query(Anuncio).filter(Anuncio.id == anuncio_id, Anuncio.guia_id == user.id).first()
    if not anuncio:
        raise HTTPException(status_code=404, detail="Anúncio não encontrado ou não pertence ao usuário")
    db.delete(anuncio)
    db.commit()
    return {"detail": "Anúncio apagado com sucesso"}
@router.delete("/guia/{anuncio_id}", response_model=dict)
def delete_anuncio_guia(anuncio_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    anuncio = db.query(Anuncio).filter(Anuncio.id == anuncio_id, Anuncio.guia_id == user.id, Anuncio.tipo == "guia").first()
    if not anuncio:
        raise HTTPException(status_code=404, detail="Anúncio não encontrado ou não pertence ao usuário")
    db.delete(anuncio)
    db.commit()
    return {"detail": "Anúncio apagado com sucesso"}

@router.delete("/frotistas/{anuncio_id}", response_model=dict)
def delete_anuncio_frotista(anuncio_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    anuncio = db.query(Anuncio).filter(Anuncio.id == anuncio_id, Anuncio.guia_id == user.id, Anuncio.tipo == "frotista").first()
    if not anuncio:
        raise HTTPException(status_code=404, detail="Anúncio não encontrado ou não pertence ao usuário")
    db.delete(anuncio)
    db.commit()
    return {"detail": "Anúncio apagado com sucesso"}

@router.get("/guia", response_model=List[AnuncioResponse])
def list_anuncios_guia(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
    skip: int = 0,
    limit: int = 100
):
    """
    Lista apenas os anúncios do tipo 'guia' do usuário logado
    """
    anuncios = db.query(Anuncio).filter(
        Anuncio.tipo == "guia",
        Anuncio.guia_id == user.id
    ).offset(skip).limit(limit).all()
    # Adiciona nome e avatar do usuário
    for anuncio in anuncios:
        dono = db.query(User).filter(User.id == anuncio.guia_id).first()
        anuncio.usuario_nome = dono.full_name if dono else ""
        anuncio.usuario_avatar = dono.avatar_url if dono else ""
    return anuncios

@router.get("/frotistas", response_model=List[AnuncioResponse])
def list_anuncios_frotistas(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
    skip: int = 0,
    limit: int = 100
):
    """
    Lista apenas os anúncios do tipo 'frotista' do usuário logado
    """
    anuncios = db.query(Anuncio).filter(
        Anuncio.tipo == "frotista",
        Anuncio.guia_id == user.id
    ).offset(skip).limit(limit).all()
    for anuncio in anuncios:
        dono = db.query(User).filter(User.id == anuncio.guia_id).first()
        anuncio.usuario_nome = dono.full_name if dono else ""
        anuncio.usuario_avatar = dono.avatar_url if dono else ""
    return anuncios
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import List, Optional

from app.models.anuncio import Anuncio, AnuncioQuarto
from app.models.user import User
from app.schemas.anuncio import AnuncioResponse, AnuncioCreate, AnuncioQuartoResponse
from app.api.deps import get_db
from app.core.security import get_current_user

router = APIRouter()

@router.get("/", response_model=List[AnuncioResponse])
def list_anuncios(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
    skip: int = 0, 
    limit: int = 100,
    filtro: Optional[str] = None,
    categoria: Optional[str] = None
):
    """
    Lista apenas os anúncios do usuário logado, opcionalmente filtrados
    """
    query = db.query(Anuncio).filter(Anuncio.guia_id == user.id)
    if filtro:
        query = query.filter(
            (Anuncio.titulo.ilike(f"%{filtro}%")) |
            (Anuncio.descricao.ilike(f"%{filtro}%")) |
            (Anuncio.localidade.ilike(f"%{filtro}%"))
        )
    if categoria:
        query = query.filter(Anuncio.tipo == categoria)
    anuncios = query.offset(skip).limit(limit).all()
        for anuncio in anuncios:
            dono = db.query(User).filter(User.id == anuncio.guia_id).first()
            anuncio.usuario_nome = getattr(dono, "full_name", "Usuário desconhecido") if dono else "Usuário desconhecido"
            anuncio.usuario_avatar = getattr(dono, "avatar_url", "/static/images/default_avatar.png") if dono and getattr(dono, "avatar_url", None) else "/static/images/default_avatar.png"
    return anuncios

@router.get("/destaques-cidades")
def get_destaques_cidades(
    db: Session = Depends(get_db),
    limit: int = 8
):
    """
    Retorna as cidades com mais anúncios para a seção de destaques
    """
    # Agrupar anúncios por cidade e contar
    result = db.query(
        Anuncio.localidade.label('cidade'),
        func.count(Anuncio.id).label('total')
    ).group_by(Anuncio.localidade).order_by(desc('total')).limit(limit).all()
    
    # Formatar resultado e obter uma imagem representativa para cada cidade
    destaques = []
    for cidade_info in result:
        # Pular registros sem localidade
        if not cidade_info.cidade:
            continue
            
        # Buscar primeira imagem de anúncio para essa cidade
        amostra = db.query(Anuncio).filter(Anuncio.localidade == cidade_info.cidade).first()
        imagem = None
        if amostra:
            if amostra.imagens and len(amostra.imagens) > 0:
                imagem = amostra.imagens[0]
            elif amostra.imagem_principal:
                imagem = amostra.imagem_principal
                
        destaques.append({
            "cidade": cidade_info.cidade,
            "total": cidade_info.total,
            "imagem": imagem
        })
    
    return destaques

@router.get("/{anuncio_id}", response_model=AnuncioResponse)
def get_anuncio(anuncio_id: int, db: Session = Depends(get_db)):
    anuncio = db.query(Anuncio).filter(Anuncio.id == anuncio_id).first()
    if not anuncio:
        raise HTTPException(status_code=404, detail="Anúncio não encontrado")
    return anuncio

@router.post("/", response_model=AnuncioResponse)
def create_anuncio(anuncio: AnuncioCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    # Garante que o anúncio será sempre vinculado ao usuário logado
    db_anuncio = Anuncio(**anuncio.dict(), usuario_id=user.id)
    db.add(db_anuncio)
    db.commit()
    db.refresh(db_anuncio)
    return db_anuncio

@router.get("/quartos/hospede/{hospede_id}", response_model=List[AnuncioQuartoResponse])
def get_anuncios_quartos_by_hospede(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    """
    Retorna todos os anúncios de quarto do hóspede logado
    """
    anuncios = db.query(AnuncioQuarto).filter(AnuncioQuarto.user_id == user.id).all()
    return anuncios

@router.post("/quartos/", response_model=AnuncioQuartoResponse)
def create_anuncio_quarto(
    anuncio: dict, 
    db: Session = Depends(get_db), 
    user: User = Depends(get_current_user)
):
    """
    Cria um novo anúncio de quarto
    """
    # Validar se o usuário é um hospede
    if user.tipo != "hospede":
        raise HTTPException(status_code=403, detail="Apenas hóspedes podem criar anúncios de quarto")
    
    # Criar anúncio de quarto associado ao hospede
    db_anuncio = AnuncioQuarto(
        titulo=anuncio.get("titulo"),
        quarto=anuncio.get("quarto"),
        descricao=anuncio.get("descricao"),
        valor=anuncio.get("valor"),
        localidade=anuncio.get("localidade"),
        beneficios=anuncio.get("beneficios", []),
        imagens=anuncio.get("imagens", []),
        imagem_principal=anuncio.get("imagem_principal"),
        user_id=user.id
    )
    
    db.add(db_anuncio)
    db.commit()
    db.refresh(db_anuncio)
    return db_anuncio

@router.delete("/quartos/{anuncio_id}", response_model=dict)
def create_anuncio_quarto(
    anuncio: dict, 
    db: Session = Depends(get_db), 
    user: User = Depends(get_current_user)
):
    """
    Cria um novo anúncio de quarto vinculado ao hóspede logado
    """
    if user.tipo != "hospede":
        raise HTTPException(status_code=403, detail="Apenas hóspedes podem criar anúncios de quarto")
    db_anuncio = AnuncioQuarto(
        titulo=anuncio.get("titulo"),
        quarto=anuncio.get("quarto"),
        valor=anuncio.get("valor"),
        localidade=anuncio.get("localidade"),
        beneficios=anuncio.get("beneficios", []),
        imagens=anuncio.get("imagens", []),
        imagem_principal=anuncio.get("imagem_principal"),
        user_id=user.id
    )
    db.add(db_anuncio)
    db.commit()
    db.refresh(db_anuncio)
    return db_anuncio
