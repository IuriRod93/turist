
"""
Criação da tabela de logs para auditoria de ações do sistema
"""
from alembic import op
import sqlalchemy as sa

# Revisão Alembic
revision = 'add_log_table'
down_revision = 'e4fcdddcd5c4'
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'logs',
        sa.Column('id', sa.Integer, primary_key=True, index=True),
        sa.Column('usuario_id', sa.Integer, sa.ForeignKey('users.id'), nullable=True),
        sa.Column('acao', sa.String(100), nullable=False),
        sa.Column('detalhes', sa.Text),
        sa.Column('data', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column('ip', sa.String(50), nullable=True),
    )

def downgrade():
    op.drop_table('logs')
