def tampilkan_header():
    print("=" * 30)
    print("      KALKULATOR PYTHON")
    print("=" * 30)


def tampilkan_menu():
    print("\n1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (x)")
    print("4. Bagi (/)")
    print("5. Pangkat (^)")
    print("6. Akar kuadrat")
    print("7. Modulus (mod)")
    print("8. Lihat riwayat")
    print("9. Hapus riwayat")
    print("0. Keluar")


def format_angka(x):
    """Tampilkan 5.0 sebagai 5, dan 3.14159265 sebagai 3.141593."""
    if float(x).is_integer():
        return str(int(x))
    return str(round(x, 6))