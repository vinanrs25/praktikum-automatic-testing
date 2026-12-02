"""Logika API nilai: POST /api/nilai dan GET /api/nilai/<nim>."""
import json
import sqlite3
import threading
from service import ServiceNilai, RepoNilai

REPO = RepoNilai()          # database SQLite di memori
KUNCI = threading.Lock()    # database dipakai satu request pada satu waktu

class RepoGagal:            # STUB, hanya untuk latihan: database "mati"
    def simpan(self, nim, status):
        raise sqlite3.OperationalError("simulasi database gagal")

def angka(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)

def post_nilai(isi, simulasi=""):
    salah = 400, {"error": "Format data salah"}
    try:
        data = json.loads(isi)
        nim = data["nim"]
        nilai = [data[k] for k in ("tugas", "uts", "uas")]
    except (ValueError, KeyError, TypeError):
        return salah
    if not (isinstance(nim, str) and nim and all(map(angka, nilai))):
        return salah

    repo = RepoGagal() if simulasi == "db-gagal" else REPO
    with KUNCI:
        status = ServiceNilai(repo).proses(nim, *nilai)

    if status == "Error: Nilai tidak valid":
        return 422, {"error": "Nilai tidak valid"}
    if status == "Error: Gagal menyimpan":
        return 503, {"error": "Gagal menyimpan"}
    return 200, {"nim": nim, "status": status}

def get_nilai(nim):
    with KUNCI:
        status = REPO.ambil(nim)
    if status is None:
        return 404, {"error": "Data tidak ditemukan"}
    return 200, {"nim": nim, "status": status}
