"""
Modelo simples para anúncios de quartos/hospedagens
"""

from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from sqlalchemy.sql import func
from sqlalchemy.dialects.sqlite import JSON as SQLITE_JSON
from app.core.database import Base


class AnuncioQuarto(Base):
    __tablename__ = "anuncios_quartos"

    id = Column(Integer, primary_key=True, index=True)
    quarto = Column(String(255), nullable=False)  # título curto/identificador
    valor = Column(Float, nullable=False)         # diária/preço
    descricao = Column(Text, nullable=False)      # descrição detalhada
    detalhes = Column(Text)                       # observações adicionais
    # Novos campos
    titulo = Column(String(255))                  # título de destaque
    localidade = Column(String(255))              # cidade/bairro
    nota = Column(Float)                          # 0..10
    beneficios = Column(SQLITE_JSON)              # lista de strings
    link_contato = Column(String(500))            # url/whatsapp
    imagem_principal = Column(String(500))
    imagens = Column(SQLITE_JSON)
    # Campos para frota/veículo
    tipo_frota = Column(String(50))               # Carro, Van, Ônibus (legado)
    # Novo campo: lista de tipos (ex: ["hospedagem", "frotista"])
    tipos = Column(SQLITE_JSON, default=list)     # Lista de strings: hospedagem, frotista, passeio, viagem
    marca = Column(String(100))
    modelo = Column(String(100))
    ano = Column(String(10))
    capacidade = Column(String(10))
    cor = Column(String(50))
    placa = Column(String(20))
    opcionais = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    user_id = Column(Integer, nullable=True)  # ID do usuário criador
