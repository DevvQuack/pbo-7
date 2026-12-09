-- Jalankan SEKALI untuk database db_kost yang dibuat sebelum ada kolom jam_masuk:
--   mysql -u root -p < database/migrasi_jam_masuk.sql
-- Data lama tetap ada; jam_masuk-nya kosong (NULL) dan bisa diisi lewat fitur Edit.
-- Jika muncul "Duplicate column name 'jam_masuk'", berarti migrasi sudah pernah dijalankan.
USE db_kost;
ALTER TABLE penyewaan ADD COLUMN jam_masuk TIME NULL AFTER tanggal_masuk;
