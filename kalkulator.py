from operasi import tambah, kurang, kali, bagi
from lanjutan import pangkat, akar, modulus
from validasi import minta_angka, minta_pilihan
from riwayat import tambah_riwayat, tampilkan_riwayat, hapus_riwayat
from tampilan import tampilkan_header, tampilkan_menu, format_angka

OPERASI_DUA_ANGKA = {
    "1": ("+", tambah),
    "2": ("-", kurang),
    "3": ("x", kali),
    "4": ("/", bagi),
    "5": ("^", pangkat),
    "7": ("mod", modulus),
}

PILIHAN_VALID = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}


def hitung_dua_angka(simbol, fungsi):
    a = minta_angka("Angka pertama: ")
    b = minta_angka("Angka kedua: ")
    try:
        hasil = fungsi(a, b)
    except (ValueError, OverflowError) as error:
        print(f"Error: {error}")
        return
    teks = f"{format_angka(a)} {simbol} {format_angka(b)} = {format_angka(hasil)}"
    print("Hasil:", teks)
    tambah_riwayat(teks)


def hitung_akar():
    a = minta_angka("Masukkan angka: ")
    try:
        hasil = akar(a)
    except ValueError as error:
        print(f"Error: {error}")
        return
    teks = f"akar({format_angka(a)}) = {format_angka(hasil)}"
    print("Hasil:", teks)
    tambah_riwayat(teks)


def main():
    tampilkan_header()
    while True:
        tampilkan_menu()
        pilihan = minta_pilihan("Pilih menu: ", PILIHAN_VALID)

        if pilihan == "0":
            print("Terima kasih telah menggunakan kalkulator!")
            break
        elif pilihan in OPERASI_DUA_ANGKA:
            simbol, fungsi = OPERASI_DUA_ANGKA[pilihan]
            hitung_dua_angka(simbol, fungsi)
        elif pilihan == "6":
            hitung_akar()
        elif pilihan == "8":
            tampilkan_riwayat()
        elif pilihan == "9":
            hapus_riwayat()


if __name__ == "__main__":
    main()
