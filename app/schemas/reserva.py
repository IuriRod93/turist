from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime
from app.models.reserva import StatusReserva, TipoPagamento

"""
Schemas de reservas
"""

from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime
from app.models.reserva import StatusReserva, TipoPagamento

class ReservaBase(BaseModel):
    quantidade_pessoas: int = Field(..., gt=0, le=50)
    observacoes: Optional[str] = None

class ReservaCreate(ReservaBase):
    passeio_id: int
    disponibilidade_id: int
    veiculo_id: Optional[int] = None

class ReservaUpdate(BaseModel):
    quantidade_pessoas: Optional[int] = None
    observacoes: Optional[str] = None
    status: Optional[StatusReserva] = None
    tipo_pagamento: Optional[TipoPagamento] = None

class ReservaResponse(BaseModel):
    id: int
    codigo_reserva: str
    cliente_id: int
    passeio_id: int
    disponibilidade_id: int
    veiculo_id: Optional[int] = None
    quantidade_pessoas: int
    preco_total: float
    preco_desconto: float = 0
    status: StatusReserva
    tipo_pagamento: Optional[TipoPagamento] = None
    pago: bool = False
    valor_pago: float = 0
    nome_cliente: str
    email_cliente: str
    telefone_cliente: Optional[str] = None
    check_in: Optional[datetime] = None
    check_out: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class ReservaComWhatsappResponse(BaseModel):
    reserva: ReservaResponse
    whatsapp: Optional[str] = None

class PagamentoBase(BaseModel):
    valor: float = Field(..., gt=0)
    tipo_pagamento: TipoPagamento

class PagamentoCreate(PagamentoBase):
    reserva_id: int

class PagamentoResponse(PagamentoBase):
    id: int
    reserva_id: int
    valor: float
    taxa: float = 0
    valor_liquido: float
    status: str
    transacao_id: Optional[str] = None
    comprovante_url: Optional[str] = None
    criado_em: datetime
    pago_em: Optional[datetime] = None
    
    class Config:
        from_attributes = True
