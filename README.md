# Sistem Logika Fuzzy - Kontrol Kecepatan Kipas Angin

Proyek ini adalah implementasi sistem logika fuzzy menggunakan Python dan library `scikit-fuzzy` untuk menentukan kecepatan kipas angin berdasarkan kondisi suhu dan kelembapan lingkungan.

## Deskripsi
Sistem ini menggunakan dua input utama:
1. **Suhu (0-40 °C)**: Menggunakan himpunan Dingin, Normal, dan Panas.
2. **Kelembapan (0-100 %)**: Menggunakan himpunan Kering, Lembap, dan Basah.

Output dari sistem ini adalah **Kecepatan Kipas (0-100)** dengan himpunan Lambat, Sedang, dan Cepat.

## Prasyarat
Pastikan Anda telah menginstal pustaka yang diperlukan sebelum menjalankan program:
```bash
pip install scikit-fuzzy scipy numpy matplotlib networkx
```

## Cara Menjalankan
1. Pastikan Anda berada di direktori proyek.
2. Jalankan skrip Python:
   ```bash
   python fuzzy_fan.py
   ```
3. Masukkan nilai Suhu dan Kelembapan saat diminta oleh program.

## Struktur File
- `fuzzy_fan.py`: Kode program utama sistem fuzzy.
- `laporan.txt`: Laporan detail sistem dalam format teks polos (sesuai ketentuan praktikum).
- `README.md`: Dokumentasi proyek ini.

## Aturan Fuzzy
1. **Rule 1**: JIKA Suhu Dingin MAKA Kecepatan Lambat.
2. **Rule 2**: JIKA Suhu Normal DAN Kelembapan Lembap MAKA Kecepatan Sedang.
3. **Rule 3**: JIKA Suhu Panas ATAU Kelembapan Basah MAKA Kecepatan Cepat.

---
Dibuat untuk tugas Praktikum Kecerdasan Buatan - Pertemuan 2.
