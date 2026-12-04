from sqlalchemy import Column, String, Integer
from database import Base

class Matkul(Base):
    __tablename__ = "matkul"

    kode = Column(String(10), primary_key=True)
    nama = Column(String(100), nullable=False)
    sks = Column(Integer, nullable=False)
    deskripsi = Column(String(255), nullable=True)