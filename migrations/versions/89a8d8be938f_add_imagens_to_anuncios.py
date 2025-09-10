"""add imagens to anuncios

Revision ID: 89a8d8be938f
Revises: 4dbf585e854e
Create Date: 2025-08-22 18:23:24.445784

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '89a8d8be938f'
down_revision: Union[str, Sequence[str], None] = '4dbf585e854e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Adiciona apenas a coluna 'imagens' na tabela 'anuncios'.
    # (Comentado para evitar erro de coluna duplicada caso já exista)
    # op.add_column('anuncios', sa.Column('imagens', sa.JSON(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    # Remove apenas a coluna 'imagens' da tabela 'anuncios'.
    op.drop_column('anuncios', 'imagens')
