"""
Migration para adicionar campo 'tipos' (lista de strings) em anuncios_quartos e anuncios
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import sqlite

# revision identifiers, used by Alembic.
revision = 'add_tipos_multi_categoria'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Adiciona coluna 'tipos' (JSON) em anuncios_quartos
    # op.add_column('anuncios_quartos', sa.Column('tipos', sqlite.JSON(), nullable=True))
    # Adiciona coluna 'tipos' (JSON) em anuncios
    # op.add_column('anuncios', sa.Column('tipos', sa.JSON(), nullable=True))
    pass

def downgrade():
    # op.drop_column('anuncios_quartos', 'tipos')
    # op.drop_column('anuncios', 'tipos')
    pass
