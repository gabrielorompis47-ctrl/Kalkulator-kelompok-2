Kalkulator Python

Pendahuluan
Kalkulator Python adalah program berbasis terminal yang membantu pengguna melakukan perhitungan matematika sederhana melalui menu bernomor. Program ini dibuat sebagai proyek kolaborasi kelompok menggunakan Git dan GitHub, dengan setiap anggota mengerjakan fitur pada branch masing-masing.
Program menerima input angka dari pengguna, memprosesnya dengan fungsi yang sesuai, lalu menampilkan hasil beserta riwayat perhitungan selama program berjalan. Input yang salah dan kesalahan perhitungan, seperti pembagian dengan nol, ditangani dengan pesan yang jelas.

Fitur Utama
- **Operasi dasar:** penjumlahan, pengurangan, perkalian, dan pembagian.
- **Operasi lanjutan:** pangkat, akar kuadrat, dan modulus.
- **Validasi input:** program meminta ulang jika input bukan angka, dan menerima koma sebagai pemisah desimal.
- **Penanganan error:** pesan jelas untuk pembagian dengan nol, modulus dengan nol, dan akar bilangan negatif.
- **Riwayat perhitungan:** melihat dan menghapus riwayat selama program berjalan.
- **Tampilan rapi:** hasil `5.0` ditampilkan sebagai `5`, dan menu bernomor mudah dipakai.
- **Tes otomatis:** `test_operasi.py` memeriksa fungsi perhitungan.

Panduan Instalasi
1. Pastikan **Python 3** sudah terpasang. Cek dengan:
   ```bash
   python --version
   ```
2. Pastikan **Git** sudah terpasang:
   ```bash
   git --version
   ```
3. Unduh (clone) repositori:
   ```bash
   git clone https://github.com/gabrielorompis47-ctrl/Kalkulator-kelompok-2.git
   ```
4. Masuk ke folder proyek:
   ```bash
   cd Kalkulator-kelompok-2
   ```

Program hanya memakai pustaka bawaan Python, jadi tidak ada library tambahan yang perlu dipasang.


Panduan Menjalankan
Jalankan program dari folder proyek:

```bash
python kalkulator.py
```

Ketik nomor menu lalu tekan Enter. Contoh penggunaan:

```
==============================
      KALKULATOR PYTHON
==============================

1. Tambah (+)
2. Kurang (-)
...
0. Keluar
Pilih menu: 1
Angka pertama: 2
Angka kedua: 3
Hasil: 2 + 3 = 5
```

Untuk menjalankan tes otomatis:

```bash
python test_operasi.py
```

Dokumentasi Teknis

Flowchart
```mermaid
flowchart TD
    A([Mulai]) --> B[Tampilkan header dan menu]
    B --> C[/Pengguna memilih menu/]
    C --> D{Pilihan valid?}
    D -- Tidak --> C
    D -- Ya --> E{Menu yang dipilih}
    E -- "0" --> Z([Selesai])
    E -- "1 sampai 5 dan 7" --> F[/Input dua angka/]
    E -- "6" --> K[/Input satu angka/]
    E -- "8" --> M[Tampilkan riwayat]
    E -- "9" --> N[Hapus riwayat]
    F --> G[Hitung dengan fungsi operasi]
    K --> G
    G --> H{Terjadi error?}
    H -- Ya --> I[Tampilkan pesan error]
    H -- Tidak --> J[Tampilkan hasil dan simpan ke riwayat]
    I --> B
    J --> B
    M --> B
    N --> B
```

Penjelasan Flowchart dan Struktur Program
(Anggota 6: ganti baris ini dengan penjelasan)

Daftar Kontributor
(Anggota 7: ganti baris ini dengan tabel kontributor)
