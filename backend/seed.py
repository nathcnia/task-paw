"""Isi database dengan 12 resep awal dari koleksi.json. Aman dijalankan sekali saja."""
import json
from pathlib import Path

from sqlalchemy import select

from app import models
from app.database import SessionLocal

SUMBER = Path(__file__).resolve().parent.parent / "frontend" / "public" / "data" / "koleksi.json"

with SessionLocal() as db:
    if db.scalar(select(models.Item.id).limit(1)) is not None:
        print("Data sudah ada, seed dilewati.")
        raise SystemExit

    for r in json.loads(SUMBER.read_text(encoding="utf-8")):
        kat = db.scalar(select(models.Kategori).where(models.Kategori.nama == r["kategori"]))
        if kat is None:
            kat = models.Kategori(nama=r["kategori"])
            db.add(kat)
            db.flush()
        db.add(models.Item(
            judul=r["judul"], daerah_asal=r["daerahAsal"], waktu_masak=r["waktuMasak"],
            tingkat_kesulitan=r["tingkatKesulitan"], kategori_id=kat.id,
        ))
    db.commit()
    print("Seed selesai.")
