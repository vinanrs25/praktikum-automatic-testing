# Back-to-back: versi lama (versi/nilai_v1.py) vs versi Anda (nilai.py)
import os, sys
from itertools import product
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from versi.nilai_v1 import hitung_nilai_akhir as v1
from nilai import hitung_nilai_akhir as v2

beda = [n for n in product(range(101), repeat=3) if v1(*n) != v2(*n)]
print("Total kombinasi:", 101 ** 3)
print("Hasil berbeda  :", len(beda))
print("Contoh         :", beda[:3])
