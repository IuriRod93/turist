
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.passeio import Passeio
from app.schemas.passeio import PasseioCreate, PasseioResponse
from typing import List

router = APIRouter()

# Mock: guia_id fixo (em produção, pegar do usuário autenticado)
GUIA_ID_FIXO = 1

@router.get("/guia", response_model=List[PasseioResponse])
def listar_passeios_guia(db: Session = Depends(get_db)):
    """
    Lista todos os passeios cadastrados para o guia autenticado.
    
    Exemplo de resposta:
    [
        {
            "id": 1,
            "titulo": "Passeio Ilha",
            "descricao": "Passeio completo pela ilha...",
            "preco_base": 150.0,
            "duracao_horas": 4,
            ...
        }
    ]
    """
    passeios = db.query(Passeio).filter(Passeio.guia_id == GUIA_ID_FIXO).all()
    return passeios

@router.post("/guia", response_model=PasseioResponse, status_code=status.HTTP_201_CREATED)
def criar_passeio_guia(passeio: PasseioCreate, db: Session = Depends(get_db)):
    """
    Cria um novo passeio para o guia autenticado.
    
    Parâmetros (JSON no body):
        titulo (str): Título do passeio
        descricao (str): Descrição detalhada
        preco_base (float): Preço base do passeio
        duracao_horas (int): Duração em horas
        ...
    
    Exemplo de requisição:
    {
        "titulo": "Passeio Ilha",
        "descricao": "Passeio completo pela ilha...",
        "preco_base": 150.0,
        "duracao_horas": 4
    }
    
    Exemplo de resposta:
    {
        "id": 1,
        "titulo": "Passeio Ilha",
        "descricao": "Passeio completo pela ilha...",
        "preco_base": 150.0,
        "duracao_horas": 4,
        ...
    }
    """
    novo = Passeio(**passeio.dict(), guia_id=GUIA_ID_FIXO)
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo
