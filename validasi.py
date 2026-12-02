def minta_angka(pesan):
    """Minta input angka sampai pengguna memasukkan angka yang valid."""
    while True:
        teks = input(pesan).strip().replace(",", ".")
        try:
            return float(teks)
        except ValueError:
            print("Input tidak valid. Masukkan angka, contoh: 12 atau 3.5")


def minta_pilihan(pesan, pilihan_valid):
    """Minta input menu sampai pilihannya ada di daftar pilihan_valid."""
    while True:
        pilihan = input(pesan).strip()
        if pilihan in pilihan_valid:
            return pilihan
        print("Pilihan tidak tersedia, coba lagi.")