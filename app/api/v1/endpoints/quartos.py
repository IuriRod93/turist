from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import HospedeHotel
from app.schemas.hospedehotel import HospedeHotelCreate, HospedeHotelResponse
from typing import List

router = APIRouter()

@router.get("/", response_model=List[HospedeHotelResponse])
def listar_quartos(db: Session = Depends(get_db)):
    return db.query(HospedeHotel).all()

@router.post("/", response_model=HospedeHotelResponse)
def criar_quarto(quarto: HospedeHotelCreate, db: Session = Depends(get_db)):
    print('Recebido no endpoint criar_quarto:', quarto.dict())
    db_quarto = HospedeHotel(**quarto.dict())
    print('Objeto HospedeHotel a ser salvo:', db_quarto)
    db.add(db_quarto)
    try:
        db.commit()
        db.refresh(db_quarto)
        print('Quarto salvo com sucesso:', db_quarto)
        return db_quarto
    except Exception as e:
        db.rollback()
        print('Erro ao salvar quarto:', e)
        raise HTTPException(status_code=500, detail=str(e))
