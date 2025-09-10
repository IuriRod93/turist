"""
Migration para adicionar o campo 'beneficios' (JSON) na tabela anuncios e anuncios_quarto
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import sqlite

# Revisão Alembic
revision = 'add_beneficios_to_anuncios'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Adiciona o campo beneficios (JSON) na tabela anuncios
    op.add_column('anuncios', sa.Column('beneficios', sa.JSON(), nullable=True, server_default='[]'))
    # Adiciona o campo beneficios (JSON) na tabela anuncios_quarto, se existir
    try:
        op.add_column('anuncios_quarto', sa.Column('beneficios', sa.JSON(), nullable=True, server_default='[]'))
    except Exception:
        pass  # Se não existir, ignora

def downgrade():
    op.drop_column('anuncios', 'beneficios')
    try:
        op.drop_column('anuncios_quarto', 'beneficios')
    except Exception:
        pass
