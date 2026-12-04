INSERT INTO mahasiswa (nim, nama, prodi) VALUES
('123140011', 'Raka Pratama', 'Teknik Informatika'),
('123140015', 'Nadia Putri', 'Teknik Informatika'),
('123140022', 'Dimas Saputra', 'Teknik Informatika');

INSERT INTO matkul (kode, nama, sks) VALUES
('IF2101', 'Pemrograman Web', 3),
('IF2102', 'Basis Data', 3),
('IF2103', 'Struktur Data', 3),
('IF2104', 'Jaringan Komputer', 2),
('IF2105', 'Sistem Operasi', 3);

INSERT INTO krs (nim, kode_mk, semester) VALUES
('123140011', 'IF2101', 3),
('123140011', 'IF2102', 3),
('123140011', 'IF2103', 3),
('123140015', 'IF2101', 3),
('123140015', 'IF2104', 3),
('123140022', 'IF2105', 3);
