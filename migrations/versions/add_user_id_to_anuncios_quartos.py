
"""
Adiciona coluna user_id à tabela anuncios_quartos
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'add_user_id_to_anuncios_quartos'
down_revision: Union[str, Sequence[str], None] = '4dbf585e854e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    op.add_column('anuncios_quartos', sa.Column('user_id', sa.Integer(), nullable=True))

def downgrade():
    op.drop_column('anuncios_quartos', 'user_id')
