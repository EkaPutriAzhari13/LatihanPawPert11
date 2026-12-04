from fastapi import FastAPI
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
]

@app.get("/")
def beranda():
    return {"pesan": "Selamat datang di API KRS"}