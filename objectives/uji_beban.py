# Performance/stress sederhana. Jalankan dulu: python app_login.py
# Hanya untuk aplikasi latihan di komputer sendiri.
import time, urllib.request
from concurrent.futures import ThreadPoolExecutor

URL = "http://127.0.0.1:8000/"

def satu_request(_):
    mulai = time.perf_counter()
    try:
        with urllib.request.urlopen(URL, timeout=5) as r:
            ok = r.status == 200
    except OSError:
        ok = False
    return ok, (time.perf_counter() - mulai) * 1000

for pengguna in (1, 10, 50):
    with ThreadPoolExecutor(max_workers=pengguna) as pool:
        hasil = list(pool.map(satu_request, range(200)))
    waktu = sorted(ms for _, ms in hasil)
    gagal = sum(not ok for ok, _ in hasil)
    print(f"{pengguna:>3} pengguna | gagal {gagal:>3} | p95 {waktu[int(0.95 * len(waktu)) - 1]:7.1f} ms")
