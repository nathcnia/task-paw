from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    items: Mapped[list["Item"]] = relationship(back_populates="kategori")


class Item(Base):
    __tablename__ = "item"
    __table_args__ = (
        CheckConstraint("waktu_masak > 0", name="ck_item_waktu_masak_positif"),
        CheckConstraint(
            "tingkat_kesulitan IN ('mudah','sedang','sulit')",
            name="ck_item_tingkat_kesulitan",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(120), nullable=False)
    daerah_asal: Mapped[str] = mapped_column(String(80), nullable=False)
    waktu_masak: Mapped[int] = mapped_column(Integer, nullable=False)
    tingkat_kesulitan: Mapped[str] = mapped_column(String(10), nullable=False)
    kategori_id: Mapped[int] = mapped_column(
        ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False
    )
    dibuat_pada: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    kategori: Mapped[Kategori] = relationship(back_populates="items")
