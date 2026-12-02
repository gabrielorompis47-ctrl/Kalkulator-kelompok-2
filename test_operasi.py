import unittest
from operasi import tambah, kurang, kali, bagi
from lanjutan import pangkat, akar, modulus


class TestOperasi(unittest.TestCase):
    def test_dasar(self):
        self.assertEqual(tambah(2, 3), 5)
        self.assertEqual(kurang(5, 3), 2)
        self.assertEqual(kali(4, 3), 12)
        self.assertEqual(bagi(10, 4), 2.5)

    def test_bagi_nol(self):
        with self.assertRaises(ValueError):
            bagi(5, 0)

    def test_lanjutan(self):
        self.assertEqual(pangkat(2, 3), 8)
        self.assertEqual(akar(16), 4)
        self.assertEqual(modulus(10, 3), 1)

    def test_akar_negatif(self):
        with self.assertRaises(ValueError):
            akar(-4)


if __name__ == "__main__":
    unittest.main()
