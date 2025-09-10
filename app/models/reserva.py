"""
Modelos de reservas
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey, Enum, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum

class StatusReserva(enum.Enum):
    PENDENTE = "pendente"
    CONFIRMADA = "confirmada"
    PAGO = "pago"
    CANCELADA = "cancelada"
    CONCLUIDA = "concluida"

class TipoPagamento(enum.Enum):
    PIX = "pix"
    CARTAO = "cartao"
    BOLETO = "boleto"
    DINHEIRO = "dinheiro"

class Reserva(Base):
    __tablename__ = "reservas"
    id = Column(Integer, primary_key=True, index=True)
    codigo_reserva = Column(String(50), unique=True, nullable=False)
    cliente_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    passeio_id = Column(Integer, ForeignKey("passeios.id"), nullable=False)
    disponibilidade_id = Column(Integer, ForeignKey("disponibilidades.id"), nullable=False)
    veiculo_id = Column(Integer, ForeignKey("veiculos.id"), nullable=True)

    # Informações da reserva
    quantidade_pessoas = Column(Integer, nullable=False)
    preco_total = Column(Float, nullable=False)
    preco_desconto = Column(Float, default=0)
    observacoes = Column(Text)
    check_in = Column(DateTime(timezone=True), nullable=True)
    check_out = Column(DateTime(timezone=True), nullable=True)

    # Status e pagamento
    status = Column(String(20), default=StatusReserva.PENDENTE.value)
    tipo_pagamento = Column(String(20))
    pago = Column(Boolean, default=False)
    valor_pago = Column(Float, default=0)

    # Datas importantes
    data_reserva = Column(DateTime(timezone=True), server_default=func.now())
    data_confirmacao = Column(DateTime(timezone=True))
    data_pagamento = Column(DateTime(timezone=True))
    data_cancelamento = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Informações do cliente
    nome_cliente = Column(String(255), nullable=False)
    email_cliente = Column(String(255), nullable=False)
    telefone_cliente = Column(String(20))

    # Relacionamentos
    cliente = relationship("User", back_populates="reservas")
    passeio = relationship("Passeio", back_populates="reservas")
    disponibilidade = relationship("Disponibilidade", back_populates="reservas")
    veiculo = relationship("Veiculo", back_populates="reservas")
    pagamentos = relationship("Pagamento", back_populates="reserva")
    avaliacao = relationship("Avaliacao", back_populates="reserva", uselist=False)

class Pagamento(Base):
    __tablename__ = "pagamentos"
    
    id = Column(Integer, primary_key=True, index=True)
    reserva_id = Column(Integer, ForeignKey("reservas.id"), nullable=False)
    valor = Column(Float, nullable=False)
    taxa = Column(Float, default=0)
    valor_liquido = Column(Float, nullable=False)
    
    # Informações do pagamento
    tipo_pagamento = Column(String(20), nullable=False)
    status = Column(String(50), default="pendente")
    transacao_id = Column(String(255))  # ID da transação no gateway
    comprovante_url = Column(String(500))
    
    # Comissões
    comissao_guia = Column(Float, default=0)
    comissao_plataforma = Column(Float, default=0)
    
    # Datas
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
    atualizado_em = Column(DateTime(timezone=True), onupdate=func.now())
    pago_em = Column(DateTime(timezone=True))
    
    # Relacionamentos
    reserva = relationship("Reserva", back_populates="pagamentos")
