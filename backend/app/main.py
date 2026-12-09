import os

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models
from .database import get_db
from .schemas import ItemIn, ItemOut

load_dotenv()

app = FastAPI(title="API Resep Masakan Nusantara")

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:5173").split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)


def ke_keluaran(item: models.Item) -> ItemOut:
    # ubah baris database (snake_case) ke bentuk JSON yang dipakai frontend
    return ItemOut(
        id=str(item.id),
        judul=item.judul,
        kategori=item.kategori.nama,
        daerahAsal=item.daerah_asal,
        waktuMasak=item.waktu_masak,
        tingkatKesulitan=item.tingkat_kesulitan,
    )


def ambil_atau_buat_kategori(db: Session, nama: str) -> models.Kategori:
    kat = db.scalar(select(models.Kategori).where(models.Kategori.nama == nama))
    if kat is None:
        kat = models.Kategori(nama=nama)
        db.add(kat)
        db.flush()
    return kat


def ambil_item(db: Session, item_id: int) -> models.Item:
    item = db.get(models.Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    return item


@app.get("/items", response_model=list[ItemOut])
def daftar_item(db: Session = Depends(get_db)):
    baris = db.scalars(select(models.Item).order_by(models.Item.id)).all()
    return [ke_keluaran(b) for b in baris]


@app.get("/items/{item_id}", response_model=ItemOut)
def detail_item(item_id: int, db: Session = Depends(get_db)):
    return ke_keluaran(ambil_item(db, item_id))


@app.post("/items", response_model=ItemOut, status_code=201)
def tambah_item(data: ItemIn, db: Session = Depends(get_db)):
    kat = ambil_atau_buat_kategori(db, data.kategori)
    item = models.Item(
        judul=data.judul,
        daerah_asal=data.daerahAsal,
        waktu_masak=data.waktuMasak,
        tingkat_kesulitan=data.tingkatKesulitan,
        kategori_id=kat.id,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return ke_keluaran(item)


@app.put("/items/{item_id}", response_model=ItemOut)
def ubah_item(item_id: int, data: ItemIn, db: Session = Depends(get_db)):
    item = ambil_item(db, item_id)
    kat = ambil_atau_buat_kategori(db, data.kategori)
    item.judul = data.judul
    item.daerah_asal = data.daerahAsal
    item.waktu_masak = data.waktuMasak
    item.tingkat_kesulitan = data.tingkatKesulitan
    item.kategori_id = kat.id
    db.commit()
    db.refresh(item)
    return ke_keluaran(item)


@app.delete("/items/{item_id}", status_code=204)
def hapus_item(item_id: int, db: Session = Depends(get_db)):
    item = ambil_item(db, item_id)
    db.delete(item)
    db.commit()
    return Response(status_code=204)
