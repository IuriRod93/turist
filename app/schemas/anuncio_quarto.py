"""
Schemas para AnuncioQuarto
"""
from typing import Optional, List
from pydantic import BaseModel, field_validator
from datetime import datetime


class AnuncioQuartoBase(BaseModel):
    quarto: Optional[str] = None
    valor: float
    descricao: str
    detalhes: Optional[str] = None
    titulo: Optional[str] = None
    localidade: Optional[str] = None
    nota: Optional[float] = None
    beneficios: Optional[List[str]] = []
    link_contato: Optional[str] = None
    imagem_principal: Optional[str] = None
    imagens: Optional[List[str]] = []
    # Campos de frota/veículo
    tipo_frota: Optional[str] = None  # legado
    tipos: Optional[List[str]] = []   # hospedagem, frotista, passeio, viagem
    marca: Optional[str] = None
    modelo: Optional[str] = None
    ano: Optional[str] = None
    capacidade: Optional[str] = None
    cor: Optional[str] = None
    placa: Optional[str] = None
    opcionais: Optional[str] = None

    @field_validator('valor')
    @classmethod
    def valida_valor(cls, v):
        if v is None or v <= 0:
            raise ValueError('valor deve ser maior que zero')
        return v

    @field_validator('nota')
    @classmethod
    def valida_nota(cls, v):
        if v is None:
            return v
        if v < 0 or v > 10:
            raise ValueError('nota deve estar entre 0 e 10')
        return v


class AnuncioQuartoCreate(AnuncioQuartoBase):
    pass


class AnuncioQuartoResponse(AnuncioQuartoBase):

    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
