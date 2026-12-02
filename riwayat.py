_riwayat = []


def tambah_riwayat(teks):
    _riwayat.append(teks)


def tampilkan_riwayat():
    if not _riwayat:
        print("Riwayat masih kosong.")
        return
    print("--- Riwayat Perhitungan ---")
    for nomor, item in enumerate(_riwayat, start=1):
        print(f"{nomor}. {item}")


def hapus_riwayat():
    _riwayat.clear()
    print("Riwayat berhasil dihapus.")
