import sqlite3
from nilai import hitung_nilai_akhir

class RepoNilai:
    def __init__(self, db=":memory:"):
        # check_same_thread=False: server web memakai beberapa thread
        self.db = sqlite3.connect(db, check_same_thread=False)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS nilai (nim TEXT PRIMARY KEY, status TEXT)")

    def simpan(self, nim, status):
        self.db.execute("INSERT OR REPLACE INTO nilai VALUES (?, ?)", (nim, status))
        self.db.commit()

    def ambil(self, nim):
        baris = self.db.execute(
            "SELECT status FROM nilai WHERE nim = ?", (nim,)).fetchone()
        return baris[0] if baris else None

class ServiceNilai:
    def __init__(self, repo, hitung=hitung_nilai_akhir):
        self.repo = repo
        self.hitung = hitung

    def proses(self, nim, tugas, uts, uas):
        status = self.hitung(tugas, uts, uas)
        if status.startswith("Error"):
            return status
        try:
            self.repo.simpan(nim, status)
        except sqlite3.Error:
            return "Error: Gagal menyimpan"
        return status
