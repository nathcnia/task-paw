"""buat tabel kategori dan item

Revision ID: 0001
Revises:
"""
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "kategori",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nama", sa.String(50), nullable=False, unique=True),
    )
    op.create_table(
        "item",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("judul", sa.String(120), nullable=False),
        sa.Column("daerah_asal", sa.String(80), nullable=False),
        sa.Column("waktu_masak", sa.Integer(), nullable=False),
        sa.Column("tingkat_kesulitan", sa.String(10), nullable=False),
        sa.Column("kategori_id", sa.Integer(), sa.ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("dibuat_pada", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.CheckConstraint("waktu_masak > 0", name="ck_item_waktu_masak_positif"),
        sa.CheckConstraint("tingkat_kesulitan IN ('mudah','sedang','sulit')", name="ck_item_tingkat_kesulitan"),
    )


def downgrade():
    op.drop_table("item")
    op.drop_table("kategori")
