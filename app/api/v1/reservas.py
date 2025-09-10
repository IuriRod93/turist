from fastapi import APIRouter, Request
from app.core.database import get_db
from app.models.reserva import Reserva
from app.models.user import User
from app.models.anuncio import Anuncio
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse

router = APIRouter()

@router.get("/reservas")
def listar_reservas():
    """
    Lista todas as reservas cadastradas no sistema.
    
    Returns:
        List[dict]: Lista de reservas com dados resumidos.
    
    Exemplo de resposta:
    [
        {
            "id": 1,
            "anuncio_id": 10,
            "anuncio_titulo": "Passeio Ilha",
            "nome_cliente": "João Silva",
            "contato_cliente": "(99)99999-9999",
            "check_in": "10/09/2025",
            "check_out": "12/09/2025",
            "observacoes": "Sem restrições",
            "status": "confirmada",
            "created_at": "07/09/2025 14:00"
        }
    ]
    """
    db: Session = get_db()
    reservas = db.query(Reserva).order_by(Reserva.created_at.desc()).all()
    resultado = []
    for r in reservas:
        resultado.append({
            "id": r.id,
            "anuncio_id": getattr(r, "anuncio_id", None),
            "anuncio_titulo": getattr(r, "anuncio_titulo", ""),
            "nome_cliente": r.nome_cliente,
            "contato_cliente": r.contato_cliente,
            "check_in": r.check_in.strftime("%d/%m/%Y") if r.check_in else "",
            "check_out": r.check_out.strftime("%d/%m/%Y") if r.check_out else "",
            "observacoes": r.observacoes,
            "status": r.status,
            "created_at": r.created_at.strftime("%d/%m/%Y %H:%M") if r.created_at else ""
        })
    return resultado

@router.post("/reservar")
def reservar(request: Request):
    """
    Cria uma nova reserva a partir dos dados enviados pelo cliente.
    
    Parâmetros (JSON no body):
        anuncio_id (int): ID do anúncio/passeio
        nome (str): Nome do cliente
        contato (str): Telefone ou e-mail do cliente
        checkin (str): Data de check-in (formato dd/mm/yyyy)
        checkout (str): Data de check-out (formato dd/mm/yyyy)
        observacoes (str, opcional): Observações adicionais
    
    Exemplo de requisição:
    {
        "anuncio_id": 10,
        "nome": "João Silva",
        "contato": "(99)99999-9999",
        "checkin": "10/09/2025",
        "checkout": "12/09/2025",
        "observacoes": "Sem restrições"
    }
    
    Exemplo de resposta:
    {
        "sucesso": True,
        "id": 1,
        "mensagem": "Reserva realizada com sucesso!"
    }
    """
    import datetime
    import pytz
    data = request.json()
    anuncio_id = data.get("anuncio_id")
    nome = data.get("nome")
    contato = data.get("contato")
    checkin = data.get("checkin")
    checkout = data.get("checkout")
    observacoes = data.get("observacoes")
    if not anuncio_id or not nome or not contato or not checkin or not checkout:
        return JSONResponse({"sucesso": False, "mensagem": "Dados obrigatórios faltando."}, status_code=400)
    db: Session = get_db()
    anuncio = db.query(Anuncio).filter(Anuncio.id == anuncio_id).first()
    if not anuncio:
        return JSONResponse({"sucesso": False, "mensagem": "Anúncio não encontrado."}, status_code=404)
    # Converter datas para datetime
    try:
        tz = pytz.timezone("America/Sao_Paulo")
        checkin_dt = tz.localize(datetime.datetime.strptime(checkin, "%Y-%m-%d"))
        checkout_dt = tz.localize(datetime.datetime.strptime(checkout, "%Y-%m-%d"))
    except Exception:
        return JSONResponse({"sucesso": False, "mensagem": "Formato de data inválido."}, status_code=400)
    reserva = Reserva(anuncio_id=anuncio_id, nome_cliente=nome, contato_cliente=contato, check_in=checkin_dt, check_out=checkout_dt, observacoes=observacoes, status="pendente")
    db.add(reserva)
    db.commit()
    db.refresh(reserva)
    return JSONResponse({"sucesso": True, "id": reserva.id, "mensagem": "Reserva realizada com sucesso!"})
