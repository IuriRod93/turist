import os
import sys
import shutil
from pathlib import Path
import json
from sqlalchemy.orm import Session

# Adiciona o diretório raiz do projeto ao PYTHONPATH
projeto_dir = Path(__file__).parent.parent
sys.path.append(str(projeto_dir))

from app.models.user import User
from app.models.anuncio import Anuncio
from app.core.database import SessionLocal
from app.services.user_storage import UserStorageService

def migrar_arquivos_existentes(modo_teste=True):
    """Migra os arquivos existentes para o novo sistema de armazenamento
    
    Args:
        modo_teste (bool): Se True, apenas simula a migração sem fazer alterações
    """
    db = SessionLocal()
    try:
        print(f"Iniciando migração em {'modo de teste' if modo_teste else 'modo real'}...")
        
        # Criar diretório base se não existir
        uploads_dir = Path("uploads")
        usuarios_dir = uploads_dir / "usuarios"
        if not modo_teste and not usuarios_dir.exists():
            usuarios_dir.mkdir(parents=True)
        elif modo_teste:
            print(f"[TESTE] Criaria diretório: {usuarios_dir}")
        
        # Migrar usuários
        usuarios = db.query(User).all()
        for usuario in usuarios:
            # Criar diretório do usuário
            user_dir = UserStorageService.ensure_user_directory(usuario.email)
            
            # Migrar avatar se existir
            if usuario.avatar_url and Path(usuario.avatar_url).exists():
                ext = Path(usuario.avatar_url).suffix
                new_avatar_path = user_dir / f"profile{ext}"
                shutil.copy2(usuario.avatar_url, new_avatar_path)
                usuario.avatar_url = str(new_avatar_path.relative_to(uploads_dir.parent))
            
            # Migrar anúncios do usuário
            anuncios = db.query(Anuncio).filter(Anuncio.guia_id == usuario.id).all()
            for anuncio in anuncios:
                # Criar diretório do anúncio
                anuncio_dir = user_dir / "anuncios" / str(anuncio.id)
                anuncio_dir.mkdir(parents=True, exist_ok=True)
                
                # Migrar imagens do anúncio
                if isinstance(anuncio.imagens, str):
                    imagens = json.loads(anuncio.imagens)
                else:
                    imagens = anuncio.imagens or []
                
                new_imagens = []
                for img_path in imagens:
                    if Path(img_path).exists():
                        new_img_path = anuncio_dir / Path(img_path).name
                        shutil.copy2(img_path, new_img_path)
                        new_imagens.append(str(new_img_path.relative_to(uploads_dir.parent)))
                
                anuncio.imagens = new_imagens
        
        # Salvar alterações no banco
        db.commit()
        
        print("Migração concluída com sucesso!")
        
    except Exception as e:
        print(f"Erro durante a migração: {str(e)}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description='Migra arquivos para nova estrutura')
    parser.add_argument('--teste', action='store_true', help='Executa em modo de teste')
    args = parser.parse_args()
    
    if args.teste:
        print("Executando em modo de teste (nenhuma alteração será feita)...")
        migrar_arquivos_existentes(modo_teste=True)
    else:
        resposta = input("Isso irá migrar os arquivos para a nova estrutura. Tem backup? (s/N): ")
        if resposta.lower() == 's':
            print("Executando migração real...")
            migrar_arquivos_existentes(modo_teste=False)
        else:
            print("Migração cancelada. Por favor, faça backup antes de continuar.")
