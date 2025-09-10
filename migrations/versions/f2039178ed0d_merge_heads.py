"""merge heads

Revision ID: f2039178ed0d
Revises: 93f5434b4219, add_user_id_to_anuncios_quartos
Create Date: 2025-09-04 13:02:27.972705

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f2039178ed0d'
down_revision: Union[str, Sequence[str], None] = ('93f5434b4219', 'add_user_id_to_anuncios_quartos')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
