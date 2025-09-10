import os
import shutil
from pathlib import Path
from typing import Optional
from fastapi import UploadFile
from app.models.user import User

class UserStorageService:
    BASE_PATH = Path("uploads/usuarios")
    
    @classmethod
    def get_user_directory(cls, email: str) -> Path:
        """Retorna o diretório do usuário baseado no email"""
        email_path = email.replace("@", "_").replace(".", "_")
        return cls.BASE_PATH / email_path
    
    @classmethod
    def ensure_user_directory(cls, email: str) -> Path:
        """Garante que o diretório do usuário existe e retorna o caminho"""
        user_dir = cls.get_user_directory(email)
        user_dir.mkdir(parents=True, exist_ok=True)
        return user_dir
    
    @classmethod
    async def save_profile_picture(cls, email: str, file: UploadFile) -> str:
        """Salva a foto do perfil do usuário e retorna o caminho relativo"""
        user_dir = cls.ensure_user_directory(email)
        
        # Determina a extensão do arquivo
        extension = Path(file.filename).suffix
        file_name = f"profile{extension}"
        file_path = user_dir / file_name
        
        # Salva o arquivo
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
            
        return str(file_path.relative_to(cls.BASE_PATH.parent))
    
    @classmethod
    async def save_anuncio_image(cls, email: str, file: UploadFile, anuncio_id: int) -> str:
        """Salva uma imagem de anúncio no diretório do usuário"""
        user_dir = cls.ensure_user_directory(email)
        anuncios_dir = user_dir / "anuncios" / str(anuncio_id)
        anuncios_dir.mkdir(parents=True, exist_ok=True)
        
        # Salva o arquivo
        file_path = anuncios_dir / file.filename
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
            
        return str(file_path.relative_to(cls.BASE_PATH.parent))
    
    @classmethod
    def get_user_profile_picture(cls, email: str) -> Optional[str]:
        """Retorna o caminho da foto de perfil do usuário, se existir"""
        user_dir = cls.get_user_directory(email)
        if not user_dir.exists():
            return None
            
        for ext in ['.jpg', '.jpeg', '.png', '.gif']:
            profile_pic = user_dir / f"profile{ext}"
            if profile_pic.exists():
                return str(profile_pic.relative_to(cls.BASE_PATH.parent))
        
        return None

    @classmethod
    def delete_user_directory(cls, email: str) -> None:
        """Remove todo o diretório do usuário"""
        user_dir = cls.get_user_directory(email)
        if user_dir.exists():
            shutil.rmtree(user_dir)
