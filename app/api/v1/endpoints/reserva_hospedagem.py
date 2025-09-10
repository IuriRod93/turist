from fastapi import APIRouter, Depends, Request, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.reserva_hospedagem import ReservaHospedagemCreate, ReservaHospedagemResponse
from typing import List

router = APIRouter()

# Simulação: salvar em lista (substitua por modelo/banco real)
reservas_hospedagem_db = []

@router.post("/hospedagem", response_model=ReservaHospedagemResponse)
def criar_reserva_hospedagem(reserva: ReservaHospedagemCreate, db: Session = Depends(get_db)):
    nova_reserva = reserva.dict()
    nova_reserva['id'] = len(reservas_hospedagem_db) + 1
    nova_reserva['status'] = 'pendente'
    reservas_hospedagem_db.append(nova_reserva)
    return nova_reserva

@router.get("/hospedagem", response_model=List[ReservaHospedagemResponse])
def listar_reservas_hospedagem(db: Session = Depends(get_db)):
    return reservas_hospedagem_db
