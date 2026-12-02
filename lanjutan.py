import math


def pangkat(a, b):
    hasil = a ** b
    if isinstance(hasil, complex):
        raise ValueError("Hasil pangkat bukan bilangan real")
    return hasil


def akar(a):
    if a < 0:
        raise ValueError("Akar dari bilangan negatif tidak didukung")
    return math.sqrt(a)


def modulus(a, b):
    if b == 0:
        raise ValueError("Modulus dengan nol tidak bisa dihitung")
    return a % b
