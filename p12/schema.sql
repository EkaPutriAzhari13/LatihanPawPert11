CREATE TABLE mahasiswa (
    nim VARCHAR(15) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    prodi VARCHAR(50) NOT NULL
);

CREATE TABLE matkul (
    kode VARCHAR(10) PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    sks INT NOT NULL
);

CREATE TABLE krs (
    id SERIAL PRIMARY KEY,
    nim VARCHAR(15) NOT NULL REFERENCES mahasiswa(nim),
    kode_mk VARCHAR(10) NOT NULL REFERENCES matkul(kode),
    semester INT NOT NULL
);
