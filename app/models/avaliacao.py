from sqlalchemy import Column, Integer, String, ForeignKey, Text, Float
from sqlalchemy.orm import relationship
from app.core.database import Base

class Avaliacao(Base):
    __tablename__ = "avaliacoes"
    id = Column(Integer, primary_key=True, index=True)
    nota = Column(Float, nullable=True)
    comentario = Column(Text, nullable=True)
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    passeio_id = Column(Integer, ForeignKey("passeios.id"), nullable=True)
    reserva_id = Column(Integer, ForeignKey("reservas.id"), nullable=True)
    # Relacionamentos mínimos
    usuario = relationship("User", back_populates="avaliacoes")
    passeio = relationship("Passeio", back_populates="avaliacoes")
    reserva = relationship("Reserva", back_populates="avaliacao", uselist=False)
