from pydantic import BaseModel
from typing import Optional

class ReservaHospedagemCreate(BaseModel):
    anuncio_id: int
    nome: str
    contato: str
    data_inicio: str
    data_fim: str
    quantidade_dias: int
    observacoes: Optional[str] = None

class ReservaHospedagemResponse(BaseModel):
    id: int
    anuncio_id: int
    nome: str
    contato: str
    data_inicio: str
    data_fim: str
    quantidade_dias: int
    observacoes: Optional[str] = None
    status: str
