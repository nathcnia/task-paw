# Resep Masakan Nusantara (Tugas 3 PEMWEB)

Nama: Nathania Calista Hutapea · NIM: 124140101 · Kelas: RA

Stack: React + Vite (frontend), FastAPI + SQLAlchemy + Alembic (backend), PostgreSQL.

## Menjalankan

### 1. Database
Buat database kosong bernama `uts_resep` di PostgreSQL (lewat pgAdmin atau `createdb uts_resep`).

### 2. Backend
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env          # lalu isi password di .env
alembic upgrade head            # membuat tabel
python seed.py                  # mengisi 12 resep awal
uvicorn app.main:app --reload
```
Dokumentasi API otomatis: http://localhost:8000/docs

### 3. Frontend
```bash
cd frontend
npm install
npm run dev
```

## Endpoint
| Method | Path | Fungsi |
|---|---|---|
| GET | /items | daftar semua resep |
| GET | /items/{id} | detail satu resep |
| POST | /items | tambah resep |
| PUT | /items/{id} | ubah resep |
| DELETE | /items/{id} | hapus resep |
