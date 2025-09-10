from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class LogBase(BaseModel):
    acao: str
    detalhes: Optional[str]
    data: datetime
    usuario_id: Optional[int]
    ip: Optional[str]

class LogResponse(LogBase):
    id: int
    usuario_nome: Optional[str]

    class Config:
        from_attributes = True
