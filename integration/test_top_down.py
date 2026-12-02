# Top-down: modul atas diuji dulu, modul bawah diganti STUB
from unittest.mock import Mock
from service import ServiceNilai

def test_status_diteruskan_ke_repo():
    repo = Mock()                           # stub database
    hitung = Mock(return_value="Lulus")     # stub perhitungan
    service = ServiceNilai(repo, hitung)

    assert service.proses("001", 80, 70, 90) == "Lulus"
    repo.simpan.assert_called_once_with("001", "Lulus")

def test_nilai_tidak_valid_tidak_disimpan():
    repo = Mock()
    hitung = Mock(return_value="Error: Nilai tidak valid")

    ServiceNilai(repo, hitung).proses("001", -5, 70, 80)
    repo.simpan.assert_not_called()
