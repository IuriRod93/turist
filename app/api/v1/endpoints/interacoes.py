from fastapi import APIRouter, Depends, Request, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.reserva import Reserva, StatusReserva
from app.schemas.reserva import ReservaCreate, ReservaResponse
from datetime import datetime, timedelta

router = APIRouter()

@router.post("/", response_model=ReservaResponse)
def criar_interacao_reserva(reserva: ReservaCreate, db: Session = Depends(get_db), request: Request = None):
    """
    Cria uma nova reserva/interação a partir dos dados enviados pelo modal dos cards.
    """
    from random import randint
    import string
    # Gerar código de reserva único
    codigo_reserva = "R" + ''.join([str(randint(0,9)) for _ in range(8)])
    # Aqui você pode pegar o cliente_id do usuário logado (exemplo simplificado)
    cliente_id = request.session.get("user_id") if request and hasattr(request, "session") else 1
    nova_reserva = Reserva(
        codigo_reserva=codigo_reserva,
        cliente_id=cliente_id,
        passeio_id=reserva.passeio_id,
        disponibilidade_id=reserva.disponibilidade_id,
        veiculo_id=reserva.veiculo_id,
        quantidade_pessoas=reserva.quantidade_pessoas,
        preco_total=0, # Calcule conforme sua lógica
        preco_desconto=0,
        observacoes=reserva.observacoes,
        status=StatusReserva.PENDENTE,
    )
    db.add(nova_reserva)
    db.commit()
    db.refresh(nova_reserva)
    return nova_reserva
@router.get("/clientes")
def listar_interacoes_clientes(request: Request, db: Session = Depends(get_db)):
    """
    Retorna interações de clientes (reservas recentes) para exibição no dashboard do hóspede.
    - Se houver usuário logado como hóspede, retornamos as últimas 100 reservas recentes.
    - Caso contrário, também retorna as últimas 100 (uso público/sem filtro específico).
    """
    # Considera apenas últimas 90 dias para manter leve
    limite_data = datetime.utcnow() - timedelta(days=90)
    reservas = (
        db.query(Reserva)
        .filter((Reserva.data_reserva == None) | (Reserva.data_reserva >= limite_data))
        .order_by(Reserva.id.desc())
        .limit(100)
        .all()
    )

    def to_dict(r: Reserva):
        return {
            "id": r.id,
            "codigo_reserva": r.codigo_reserva,
            "nome_cliente": r.nome_cliente,
            "email_cliente": r.email_cliente,
            "status": getattr(r, "status", None),
            "preco_total": float(getattr(r, "preco_total", 0) or 0),
            "check_in": r.check_in.isoformat() if getattr(r, "check_in", None) else None,
            "check_out": r.check_out.isoformat() if getattr(r, "check_out", None) else None,
            "data_reserva": r.data_reserva.isoformat() if getattr(r, "data_reserva", None) else None,
        }

    return [to_dict(r) for r in reservas]
