from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

def setup_static_files(app: FastAPI):
    """Configura os arquivos estáticos incluindo os uploads dos usuários"""
    
    # Montar diretório de uploads de usuários
    uploads_path = Path("uploads")
    if not uploads_path.exists():
        uploads_path.mkdir(parents=True)
    
    app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
    
    # Montar diretório estático padrão
    app.mount("/static", StaticFiles(directory="static"), name="static")
