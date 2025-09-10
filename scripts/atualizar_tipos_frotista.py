# Script para atualizar campo 'tipos' dos anúncios de frota no banco de dados
# Adiciona 'frotista' ao campo tipos de todos os registros que não possuem

from app.core.database import SessionLocal
from app.models.anuncio_quarto import AnuncioQuarto
import json

def atualizar_tipos_frotista():
    db = SessionLocal()
    anuncios = db.query(AnuncioQuarto).all()
    atualizados = 0
    for anuncio in anuncios:
        tipos = anuncio.tipos or []
        # Se for frota e não tem 'frotista' no tipos
        if (
            (getattr(anuncio, 'tipo_frota', None) or '').lower() in ['van', 'ônibus', 'onibus', 'carro', 'frota']
            or 'frotista' in (getattr(anuncio, 'titulo', '').lower())
        ) and 'frotista' not in tipos:
            tipos.append('frotista')
            anuncio.tipos = tipos
            atualizados += 1
    db.commit()
    print(f"Atualizados {atualizados} anúncios com 'frotista' no campo tipos.")
    db.close()

if __name__ == "__main__":
    atualizar_tipos_frotista()
