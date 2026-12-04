INSERT INTO mahasiswa (nim, nama, prodi)
VALUES ('123140028', 'Eka Putri', 'Teknik Informatika');

INSERT INTO krs (nim, kode_mk, semester) VALUES
('123140028', 'IF2101', 3),
('123140028', 'IF2102', 3),
('123140028', 'IF2103', 3);

SELECT m.nim, m.nama, mk.kode, mk.nama AS matkul, mk.sks, k.semester
FROM krs k
JOIN mahasiswa m ON k.nim = m.nim
JOIN matkul mk ON k.kode_mk = mk.kode
WHERE k.semester = 3;

SELECT m.nim, m.nama, SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON k.nim = m.nim
JOIN matkul mk ON k.kode_mk = mk.kode
GROUP BY m.nim, m.nama
HAVING SUM(mk.sks) > 6;
