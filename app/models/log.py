from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    acao = Column(String(100), nullable=False)
    detalhes = Column(Text)
    data = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    ip = Column(String(50), nullable=True)

    usuario = relationship("User")
