"""merge heads

Revision ID: 93f5434b4219
Revises: add_beneficios_to_anuncios, add_log_table
Create Date: 2025-09-03 20:24:19.287583

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '93f5434b4219'
down_revision: Union[str, Sequence[str], None] = ('add_beneficios_to_anuncios', 'add_log_table')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
