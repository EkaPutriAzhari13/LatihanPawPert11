from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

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
class MatkulIn(BaseModel):
    kode: str = Field(min_length=3, max_length=10)
    nama: str = Field(min_length=3, max_length=100)
    sks: int = Field(ge=1, le=6)


class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(data: MatkulIn):
    if any(m["kode"] == data.kode for m in daftar_matkul):
        raise HTTPException(status_code=409, detail="Kode sudah ada")
    daftar_matkul.append(data.model_dump())
    return data


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulIn):
    for i, m in enumerate(daftar_matkul):
        if m["kode"] == kode:
            daftar_matkul[i] = data.model_dump()
            return data
    raise HTTPException(status_code=404, detail="Matkul tidak ditemukan")

@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for i, m in enumerate(daftar_matkul):
        if m["kode"] == kode:
            daftar_matkul.pop(i)
            return
    raise HTTPException(status_code=404, detail="Matkul tidak ditemukan")