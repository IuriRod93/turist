from fastapi import APIRouter
from app.core.database import get_db
from app.models.reserva import Reserva
from app.models.anuncio import Anuncio
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse

router = APIRouter()

@router.get("/reservas")
def listar_reservas():
    db: Session = get_db()
    reservas = db.query(Reserva).order_by(Reserva.id.desc()).all()
    resultado = []
    for r in reservas:
        anuncio = db.query(Anuncio).filter(Anuncio.id == r.anuncio_id).first()
        resultado.append({
            "id": r.id,
            "anuncio_id": r.anuncio_id,
            "anuncio_titulo": anuncio.titulo if anuncio else "",
            "nome_cliente": r.nome_cliente,
            "contato_cliente": r.contato_cliente,
            "status": r.status
        })
    return JSONResponse(resultado)
