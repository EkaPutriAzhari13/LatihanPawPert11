from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Matkul

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class MatkulCreate(BaseModel):
    kode: str
    nama: str
    sks: int
    deskripsi: Optional[str] = None

class MatkulUpdate(BaseModel):
    nama: str
    sks: int
    deskripsi: Optional[str] = None

@app.get("/matkul")
def get_matkul(db: Session = Depends(get_db)):
    return db.query(Matkul).all()

@app.post("/matkul", status_code=201)
def create_matkul(data: MatkulCreate, db: Session = Depends(get_db)):
    cek = db.query(Matkul).filter(Matkul.kode == data.kode).first()
    if cek:
        raise HTTPException(status_code=400, detail="Kode matkul sudah ada")
    mk = Matkul(**data.model_dump())
    db.add(mk)
    db.commit()
    db.refresh(mk)
    return mk

@app.put("/matkul/{kode}")
def update_matkul(kode: str, data: MatkulUpdate, db: Session = Depends(get_db)):
    mk = db.query(Matkul).filter(Matkul.kode == kode).first()
    if not mk:
        raise HTTPException(status_code=404, detail="Matkul tidak ditemukan")
    mk.nama = data.nama
    mk.sks = data.sks
    mk.deskripsi = data.deskripsi
    db.commit()
    db.refresh(mk)
    return mk

@app.delete("/matkul/{kode}")
def delete_matkul(kode: str, db: Session = Depends(get_db)):
    mk = db.query(Matkul).filter(Matkul.kode == kode).first()
    if not mk:
        raise HTTPException(status_code=404, detail="Matkul tidak ditemukan")
    db.delete(mk)
    db.commit()
    return {"pesan": f"Matkul {kode} berhasil dihapus"}