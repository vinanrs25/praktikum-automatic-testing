# Recovery: sistem tetap merespons saat database gagal, lalu pulih
import sqlite3
from unittest.mock import Mock
from service import ServiceNilai

def test_pulih_setelah_database_gagal():
    repo = Mock()
    repo.simpan.side_effect = [sqlite3.OperationalError("db mati"), None]
    service = ServiceNilai(repo)

    assert service.proses("001", 80, 70, 90) == "Error: Gagal menyimpan"
    assert service.proses("001", 80, 70, 90) == "Lulus"
