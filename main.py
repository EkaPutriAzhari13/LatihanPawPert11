from fastapi import FastAPI

app = FastAPI()

daftar_matkul = [
    {"kode": "IF2101", "nama": "Pemrograman Web", "sks": 3},
    {"kode": "IF2102", "nama": "Basis Data", "sks": 3},
    {"kode": "IF2103", "nama": "Jaringan Komputer", "sks": 2},
]

@app.get("/")
def beranda():
    return {"pesan": "Selamat datang di API KRS"}