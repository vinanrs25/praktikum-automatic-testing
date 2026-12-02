"""Aplikasi latihan: halaman login + API nilai. Jalankan: python app_login.py"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs
from api_nilai import get_nilai, post_nilai

AKUN = {"student01": "123456"}
CSS = "<style>body{font-family:sans-serif;max-width:360px;margin:60px auto}input,button{display:block;width:100%;margin:8px 0;padding:8px;box-sizing:border-box}</style>"

def halaman(isi):
    return "<!doctype html><meta charset='utf-8'><title>Latihan Login</title>" + CSS + isi

def form(pesan=""):
    return halaman(
        "<h1>Login</h1><form method='post' action='/login'>"
        "<input id='username' name='username' placeholder='Username'>"
        "<input id='password' name='password' type='password' placeholder='Password'>"
        "<button id='btn-login'>Login</button></form>"
        f"<p id='pesan'>{pesan}</p>")

class Handler(BaseHTTPRequestHandler):
    def kirim(self, html):
        data = html.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def kirim_json(self, kode, isi):
        data = json.dumps(isi).encode()
        self.send_response(kode)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def alihkan(self, tujuan, cookie=None):
        self.send_response(303)
        self.send_header("Location", tujuan)
        if cookie is not None:
            self.send_header("Set-Cookie", cookie)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def masuk(self):
        # Sesi disederhanakan untuk latihan, JANGAN dipakai di aplikasi nyata
        return "sesi=student01" in self.headers.get("Cookie", "")

    def do_GET(self):
        if self.path.startswith("/api/nilai/"):
            self.kirim_json(*get_nilai(self.path.removeprefix("/api/nilai/")))
        elif self.path == "/dashboard" and self.masuk():
            self.kirim(halaman("<h1 id='judul'>Dashboard</h1><a id='btn-logout' href='/logout'>Logout</a>"))
        elif self.path == "/logout" and self.masuk():
            self.kirim(halaman("<h1>Yakin ingin keluar?</h1><form method='post' action='/logout'><button id='btn-konfirmasi'>Ya, keluar</button></form>"))
        elif self.path == "/":
            self.kirim(form())
        else:
            self.alihkan("/")

    def do_POST(self):
        panjang = int(self.headers.get("Content-Length", 0))
        isi = self.rfile.read(panjang)
        if self.path == "/api/nilai":
            simulasi = self.headers.get("X-Simulasi", "")
            return self.kirim_json(*post_nilai(isi, simulasi))
        data = parse_qs(isi.decode())
        if self.path == "/logout":
            return self.alihkan("/", "sesi=; Max-Age=0; Path=/")
        user = data.get("username", [""])[0]
        sandi = data.get("password", [""])[0]
        if not user or not sandi:
            self.kirim(form("Field tidak boleh kosong"))
        elif user not in AKUN:
            self.kirim(form("Username tidak ditemukan"))
        elif AKUN[user] != sandi:
            self.kirim(form("Password salah"))
        else:
            self.alihkan("/dashboard", f"sesi={user}; Path=/; HttpOnly")

    def log_message(self, *args):
        pass

if __name__ == "__main__":
    print("Buka http://127.0.0.1:8000  (Ctrl+C untuk berhenti)")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
