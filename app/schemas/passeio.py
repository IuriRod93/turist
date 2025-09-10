"""
Schemas de passeios
"""

from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime
from app.models.passeio import Veiculo

class PasseioBase(BaseModel):
    titulo: str = Field(..., min_length=3, max_length=255)
    descricao: Optional[str] = None
    preco_base: float = Field(..., gt=0)
    preco_hospede: Optional[float] = None
    duracao_horas: int = Field(..., gt=0)
    max_participantes: int = Field(..., gt=0, le=100)
    local_encontro: str = Field(..., min_length=5, max_length=500)
    incluso: Optional[List[str]] = []
    nao_incluso: Optional[List[str]] = []
    requisitos: Optional[List[str]] = []
    observacoes: Optional[str] = None
    imagem_principal: Optional[str] = None
    imagens: Optional[List[str]] = []
    ativo: bool = True

class PasseioCreate(PasseioBase):
    pass

class PasseioUpdate(BaseModel):
    titulo: Optional[str] = None
    descricao: Optional[str] = None
    preco_base: Optional[float] = None
    preco_hospede: Optional[float] = None
    duracao_horas: Optional[int] = None
    max_participantes: Optional[int] = None
    local_encontro: Optional[str] = None
    incluso: Optional[List[str]] = None
    nao_incluso: Optional[List[str]] = None
    requisitos: Optional[List[str]] = None
    observacoes: Optional[str] = None
    imagem_principal: Optional[str] = None
    imagens: Optional[List[str]] = None
    ativo: Optional[bool] = None

class PasseioResponse(PasseioBase):
    id: int
    guia_id: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

class DisponibilidadeBase(BaseModel):
    data_hora: datetime
    vagas_disponiveis: int = Field(..., gt=0)
    preco_especial: Optional[float] = None
    ativo: bool = True

class DisponibilidadeCreate(DisponibilidadeBase):
    passeio_id: int

class DisponibilidadeResponse(DisponibilidadeBase):
    id: int
    passeio_id: int
    
    class Config:
        from_attributes = True

class VeiculoBase(BaseModel):
    modelo: str = Field(..., min_length=2, max_length=255)
    placa: str = Field(..., min_length=5, max_length=10)
    capacidade: int = Field(..., gt=0, le=100)
    tipo: str = Field(..., min_length=3, max_length=50)
    foto: Optional[str] = None
    ativo: bool = True

class VeiculoCreate(VeiculoBase):
    frotista_id: int

class VeiculoResponse(VeiculoBase):
    id: int
    frotista_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
