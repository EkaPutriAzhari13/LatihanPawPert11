from database import SessionLocal
from models import Matkul

db = SessionLocal()

daftar = db.query(Matkul).filter(Matkul.sks == 3).order_by(Matkul.nama).all()
for m in daftar:
    print(m.kode, "-", m.nama, f"({m.sks} SKS)")

db.close()