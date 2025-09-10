from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.services.user_storage import UserStorageService
from typing import List
import json

class Anuncio(Base):
    __tablename__ = "anuncios"
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(255), nullable=False)
    tipo_evento = Column(String(50), nullable=True)  # Passeio, Viagem, Excursão, Evento (legado)
    tipos = Column(JSON, default=list)  # Lista de strings: passeio, viagem, evento, hospedagem, frotista
    descricao = Column(String(500), nullable=False)
    local = Column(String(255), nullable=False)
    data_evento = Column(Date, nullable=True)
    preco = Column(Float, nullable=True)
    link_contato = Column(String(255), nullable=True)
    imagens = Column(JSON, default=list)  # Lista de caminhos relativos das imagens
    beneficios = Column(JSON, default=list)  # Lista de benefícios
    guia_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    guia = relationship("User", back_populates="anuncios")
    
    async def add_image(self, file, user_email: str) -> str:
        """Adiciona uma nova imagem ao anúncio"""
        image_path = await UserStorageService.save_anuncio_image(user_email, file, self.id)
        if isinstance(self.imagens, str):
            current_images = json.loads(self.imagens)
        else:
            current_images = self.imagens or []
        current_images.append(image_path)
        self.imagens = current_images
        return image_path

    def get_image_urls(self) -> List[str]:
        """Retorna a lista de URLs das imagens do anúncio"""
        if isinstance(self.imagens, str):
            return json.loads(self.imagens)
        return self.imagens or []

    def get_primary_image(self) -> str:
        """Retorna a URL da primeira imagem ou uma imagem padrão"""
        images = self.get_image_urls()
        return images[0] if images else "/static/images/default_anuncio.png"
