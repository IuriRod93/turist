"""
Modelos de passeios
"""

from sqlalchemy import Column, Integer, String, Text, Float, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Passeio(Base):
    __tablename__ = "passeios"
    
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(255), nullable=False)
    descricao = Column(Text)
    preco_base = Column(Float, nullable=False)
    preco_hospede = Column(Float)  # Preço especial para hóspedes
    duracao_horas = Column(Integer)
    max_participantes = Column(Integer, default=10)
    local_encontro = Column(String(500))
    incluso = Column(JSON)  # Lista de itens incluídos
    nao_incluso = Column(JSON)  # Lista de itens não incluídos
    requisitos = Column(JSON)  # Requisitos para participar
    observacoes = Column(Text)
    imagem_principal = Column(String(500))
    imagens = Column(JSON)  # Lista de URLs de imagens
    ativo = Column(Boolean, default=True)
    guia_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    whatsapp_contato = Column(String(20), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relacionamentos
    guia = relationship("User", back_populates="passeios")
    reservas = relationship("Reserva", back_populates="passeio")
    avaliacoes = relationship("Avaliacao", back_populates="passeio")
    disponibilidades = relationship("Disponibilidade", back_populates="passeio")

class Disponibilidade(Base):
    __tablename__ = "disponibilidades"
    
    id = Column(Integer, primary_key=True, index=True)
    passeio_id = Column(Integer, ForeignKey("passeios.id"), nullable=False)
    data_hora = Column(DateTime(timezone=True), nullable=False)
    vagas_disponiveis = Column(Integer, nullable=False)
    preco_especial = Column(Float)  # Preço diferente para esta data
    ativo = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relacionamentos
    passeio = relationship("Passeio", back_populates="disponibilidades")
    reservas = relationship("Reserva", back_populates="disponibilidade")

class Veiculo(Base):
    __tablename__ = "veiculos"
    
    id = Column(Integer, primary_key=True, index=True)
    modelo = Column(String(255), nullable=False)
    placa = Column(String(10), unique=True, nullable=False)
    capacidade = Column(Integer, nullable=False)
    tipo = Column(String(50))  # van, ônibus, micro-ônibus, etc
    foto = Column(String(500))
    frotista_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    ativo = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relacionamentos
    frotista = relationship("User", back_populates="veiculos")
    reservas = relationship("Reserva", back_populates="veiculo")
