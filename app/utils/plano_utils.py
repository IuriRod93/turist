from app.models.log import Log
from sqlalchemy.orm import Session
import datetime

def registrar_log(db: Session, acao: str, detalhes: str = None, usuario_id: int = None, ip: str = None):
    log = Log(
        usuario_id=usuario_id,
        acao=acao,
        detalhes=detalhes,
        data=datetime.datetime.now(),
        ip=ip
    )
    db.add(log)
    db.commit()
def get_limite_anuncios_plano(plano: str) -> int:
    if plano == "basico":
        return 5
    elif plano == "profissional":
        return 10
    elif plano == "premium":
        return 20
    return 5
