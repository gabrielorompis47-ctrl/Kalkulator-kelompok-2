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
**Alur program**

1. Program dimulai dan menampilkan header serta menu.
2. Pengguna memasukkan nomor menu. Jika tidak valid, program meminta ulang.
3. Menu `0` mengakhiri program.
4. Menu `1` sampai `5` dan `7` meminta dua angka, menu `6` meminta satu angka.
5. Perhitungan dilakukan oleh fungsi di `operasi.py` atau `lanjutan.py`. Jika terjadi error (misalnya bagi nol), pesan error ditampilkan.
6. Jika berhasil, hasil ditampilkan dan disimpan ke riwayat.
7. Menu `8` menampilkan riwayat, menu `9` menghapusnya. Setelah itu program kembali ke menu.

**Struktur program**

| File | Fungsi |
|---|---|
| `kalkulator.py` | Program utama: menu dan alur program |
| `operasi.py` | Tambah, kurang, kali, bagi |
| `lanjutan.py` | Pangkat, akar kuadrat, modulus |
| `validasi.py` | Validasi input angka dan pilihan menu |
| `riwayat.py` | Menyimpan, menampilkan, dan menghapus riwayat |
| `tampilan.py` | Header, menu, dan format angka |
| `test_operasi.py` | Tes otomatis fungsi perhitungan |


**Daftar Kontributor**

| No | Nama Lengkap | NIM | Link GitHub | Peran | Kontribusi |

| 1 | Gabrielo Septian Rompis | 260211060060 | https://github.com/gabrielorompis47-ctrl | Project Maintainer | Menu utama (`kalkulator.py`), kerangka README |

| 2 | Karen Putri Prasetio Theola | 260211060032| https://github.com/karentheola | Contributor | Operasi dasar (`operasi.py`) |

| 3 | Jessica Felice Vricillya | 260211060031 | https://github.com/Jaecaa | Contributor | Dokumentasi dan tes (`test_operasi.py`, `README.md`) |

| 4 | Lian Christy Felisitas Rattu | 26021060035 | https://github.com/lianrattu | Contributor | Validasi input (`validasi.py`) |

| 5 | Jonathan Jeremi Imanuel Suoth | 260211060049 | https://github.com/Jonathansuoth | Contributor | Riwayat perhitungan (`riwayat.py`) |

| 6 | Jessica Arlitha Novena Karongkong | 2602211060030 | https://github.com/jessicakarongkong026-lgtm | Contributor | Tampilan (`tampilan.py`) |

| 7 | Richardo Reynol Clentin Karamoy | 260211060058| https://github.com/richardokaramoy | Contributor | Operasi lanjutan (`lanjutan.py`) |
