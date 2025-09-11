"""
Modelos de usuário
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, Enum, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum

class UserType(enum.Enum):
    JOB_SEEKER = "job_seeker"  # Future employee (job seeker)
    EMPLOYER = "employer"      # Employer (company/HR)
    ADMIN = "admin"           # Admin panel for software owner
    # Legacy types for compatibility
    HOSPEDE = "hospede"
    GUIA = "guia"
    AGENCIA = "agencia"
    CLIENTE = "cliente"
    FROTISTA = "frotista"

class User(Base):
    def set_password(self, password: str):
        from app.core.security import get_password_hash
        self.hashed_password = get_password_hash(password)

    def get_profile_picture_path(self) -> str:
        from app.services.user_storage import UserStorageService
        return UserStorageService.get_user_profile_picture(self.email) or "/static/images/default_profile.png"

    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    hashed_password = Column(String(255), nullable=False)
    user_type = Column(String(20), nullable=False)
    phone = Column(String(20))
    document = Column(String(20))  # CPF/CNPJ
    # Plano: basico, profissional, premium
    plano = Column(String(20), default="basico")
    # Status de pagamento: True=pago, False=pendente
    status_pagamento = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    avatar_url = Column(String(500))  # Caminho relativo para a foto de perfil
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    # Relacionamentos
    passeios = relationship("Passeio", back_populates="guia")
    reservas = relationship("Reserva", back_populates="cliente")
    veiculos = relationship("Veiculo", back_populates="frotista")
    avaliacoes = relationship("Avaliacao", back_populates="usuario")
    notificacoes = relationship("Notificacao", back_populates="usuario")
    # Job platform relationships
    job_postings = relationship("JobPosting", back_populates="employer")
    job_applications = relationship("JobApplication", back_populates="applicant")

# Importação tardia para evitar problemas de referência circular
from app.models.anuncio import Anuncio
User.anuncios = relationship("Anuncio", back_populates="guia")

class Hotel(Base):
    __tablename__ = "hoteis"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)
    endereco = Column(String(500))
    telefone = Column(String(20))
    email = Column(String(255))
    cnpj = Column(String(20), unique=True)
    desconto_percentual = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relacionamentos
    hospedes = relationship("HospedeHotel", back_populates="hotel")

class HospedeHotel(Base):
    __tablename__ = "hospedes_hotel"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    hotel_id = Column(Integer, ForeignKey("hoteis.id"), nullable=False)
    quarto = Column(String(50))
    check_in = Column(DateTime(timezone=True))
    check_out = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relacionamentos
    user = relationship("User")
    hotel = relationship("Hotel", back_populates="hospedes")
