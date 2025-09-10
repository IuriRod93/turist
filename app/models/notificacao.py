from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from app.core.database import Base

class Notificacao(Base):
    __tablename__ = "notificacoes"
    id = Column(Integer, primary_key=True, index=True)
    mensagem = Column(String(255))
    usuario_id = Column(Integer, ForeignKey("users.id"))
    lida = Column(Boolean, default=False)
    criada_em = Column(DateTime)
    usuario = relationship("User", back_populates="notificacoes")
