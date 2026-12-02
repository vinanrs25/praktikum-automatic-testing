# Lab Pertemuan 14 - Automatic Testing

Aplikasi latihan: halaman login dan API nilai. Pipeline pengujian berjalan otomatis
di GitHub Actions setiap kali ada commit.

## Praktik di kelas (20 menit, cukup browser + akun GitHub)

1. Buka repository template dari dosen -> **Use this template** ->
   **Create a new repository**. Pilih **Public**.
2. Buka tab **Actions**. Jika belum ada proses berjalan: pilih
   **Pipeline Pengujian** -> **Run workflow**. Tunggu sampai hijau.
   (Pada cara ini job Deploy berwarna abu-abu/dilewati. Itu normal.)
3. Buka `unit/test_boundary.py` -> ikon pensil. Hitung manual nilai akhir untuk
   tugas 60, UTS 92, UAS 36, lalu tambahkan satu baris di dalam daftar:

       ((60, 92, 36),  "..."),     # isi hasil yang SEHARUSNYA menurut aturan

4. **Commit changes** ke branch `main`. Buka tab **Actions**.
   Job mana yang merah? Job mana yang tidak dijalankan? Baca log-nya.
5. Perbaiki `nilai.py`, lalu commit lagi sampai semua job hijau.
6. Kirim di chat: link repository dan satu kalimat penyebab bug.

Aturan: nilai akhir = 30% tugas + 30% UTS + 40% UAS; lulus jika nilai akhir >= 60;
setiap komponen harus 0 sampai 100.

## API nilai

| Method | Path | Kemungkinan status |
|---|---|---|
| POST | /api/nilai | 200, 400, 422, 503 |
| GET | /api/nilai/{nim} | 200, 404 |

Contoh isi POST: `{"nim": "001", "tugas": 80, "uts": 70, "uas": 90}`
Header `X-Simulasi: db-gagal` membuat database pura-pura gagal (hanya untuk latihan).

## Menjalankan di komputer sendiri (untuk tugas)

Butuh Python 3. Untuk Cypress juga butuh Google Chrome dan Node.js 22.x, 24.x, atau >=26.
Semua perintah dijalankan dari folder ini.

    pip install -r requirements.txt
    python -m pytest unit integration objectives -v
    python app_login.py                      (biarkan berjalan, buka terminal kedua)

Postman: aplikasi desktop Postman -> **Import** ->
`postman/lab14.postman_collection.json` -> **Run collection**.
Lewat terminal: `npm install -g postman-cli`, lalu
`postman collection run postman/lab14.postman_collection.json`

Cypress:

    npm install
    npx cypress install
    npx cypress open        (atau: npx cypress run --browser chrome)

## Isi folder

    nilai.py, service.py        modul yang diuji
    api_nilai.py, app_login.py  API dan halaman web
    unit/, integration/         pytest
    postman/                    koleksi API test
    cypress/                    system test
    objectives/, versi/         recovery, back-to-back, uji beban
    .github/workflows/          pipeline CI/CD
