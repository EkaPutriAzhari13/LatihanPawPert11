from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

daftar_matkul = [
    {"kode": "IF2101", "nama": "Pemrograman Web", "sks": 3},
    {"kode": "IF2102", "nama": "Basis Data", "sks": 3},
    {"kode": "IF2103", "nama": "Jaringan Komputer", "sks": 2},
    {"kode": "IF2104", "nama": "Struktur Data", "sks": 4},
    {"kode": "IF2105", "nama": "Sistem Operasi", "sks": 3},
    {"kode": "IF2106", "nama": "Basis Data Lanjut", "sks": 2},
]


@app.get("/")
def beranda():
    return {"pesan": "Selamat datang di API KRS"}


# TODO 1: query sks opsional, batas bawaan 13 (5 + 8)
@app.get("/matkul")
def list_matkul(sks: int | None = None, batas: int = 13):
    hasil = [m for m in daftar_matkul if sks is None or m["sks"] == sks]
    return hasil[:batas]


# TODO 2: detail matkul, 404 bila tidak ada
@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for m in daftar_matkul:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail="Matkul tidak ditemukan")


# Soal 4: sapaan
@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}