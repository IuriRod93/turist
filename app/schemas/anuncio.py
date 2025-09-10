from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

from typing import List

class AnuncioBase(BaseModel):
    titulo: str = Field(..., min_length=3, max_length=255)
    tipo_evento: Optional[str] = None  # legado
    tipos: Optional[List[str]] = []    # passeio, viagem, evento, hospedagem, frotista
    descricao: str = Field(..., min_length=5, max_length=500)
    local: str = Field(..., min_length=3, max_length=255)
    data_evento: Optional[date]
    preco: Optional[float]
    link_contato: Optional[str]
    imagens: Optional[List[str]] = []
    beneficios: Optional[List[str]] = []

class AnuncioCreate(AnuncioBase):
    pass

class AnuncioResponse(AnuncioBase):
    id: int
    guia_id: int
    created_at: Optional[date] = None
    usuario_nome: Optional[str] = None
    usuario_avatar: Optional[str] = None
    class Config:
        from_attributes = True
