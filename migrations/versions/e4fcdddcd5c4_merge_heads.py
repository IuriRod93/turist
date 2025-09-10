"""merge heads

Revision ID: e4fcdddcd5c4
Revises: 89a8d8be938f, add_tipos_multi_categoria
Create Date: 2025-08-23 10:13:49.110607

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e4fcdddcd5c4'
down_revision: Union[str, Sequence[str], None] = ('89a8d8be938f', 'add_tipos_multi_categoria')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
