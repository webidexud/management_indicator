"""initial

Revision ID: 001
Revises:
Create Date: 2024-01-01
"""
from alembic import op
import sqlalchemy as sa

revision = '001'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table('areas',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('nombre', sa.String(200), nullable=False),
        sa.Column('color_hex', sa.String(7), nullable=False, server_default='#185FA5'),
        sa.Column('orden', sa.Integer(), server_default='0'),
    )
    op.create_table('indicadores',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('area_id', sa.Integer(), sa.ForeignKey('areas.id', ondelete='CASCADE'), nullable=False),
        sa.Column('nombre', sa.String(300), nullable=False),
        sa.Column('descripcion', sa.Text(), nullable=False),
        sa.Column('meta', sa.String(300), nullable=False),
        sa.Column('frecuencia', sa.String(100), nullable=False),
        sa.Column('tipo_medicion', sa.Enum('porcentaje','numero','texto', name='tipomedicion'), nullable=False, server_default='porcentaje'),
        sa.Column('orden', sa.Integer(), server_default='0'),
    )
    op.create_table('registros_indicador',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('indicador_id', sa.Integer(), sa.ForeignKey('indicadores.id', ondelete='CASCADE'), nullable=False),
        sa.Column('fecha_registro', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('valor_numerico', sa.Numeric(10,2), nullable=True),
        sa.Column('valor_texto', sa.Text(), nullable=True),
        sa.Column('comentario', sa.Text(), nullable=True),
        sa.Column('semaforo', sa.Enum('verde','amarillo','rojo','sin_dato', name='estadosemaforo'), nullable=False, server_default='sin_dato'),
        sa.Column('archivo_nombre', sa.String(300), nullable=True),
        sa.Column('archivo_path', sa.String(500), nullable=True),
    )

def downgrade():
    op.drop_table('registros_indicador')
    op.drop_table('indicadores')
    op.drop_table('areas')
    op.execute("DROP TYPE IF EXISTS tipomedicion")
    op.execute("DROP TYPE IF EXISTS estadosemaforo")
