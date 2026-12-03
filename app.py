"""Lapisan API: menerima request HTTP dan mengembalikan JSON."""
from flask import Flask, jsonify, request
from errors import daftarkan_error_handler
from service import KendaraanService

app = Flask(__name__)
daftarkan_error_handler(app)
service = KendaraanService()

# Data contoh (fiktif) agar aplikasi tidak kosong saat demo
for contoh in [
    {"plat": "BE 1001 XX", "merek": "Contoh Motor", "jenis": "roda2",
     "nilai_jual": 15000000, "jatuh_tempo": "2026-08-15"},
    {"plat": "BE 2002 XX", "merek": "Contoh Mobil", "jenis": "roda4",
     "nilai_jual": 200000000, "jatuh_tempo": "2027-06-30"},
]:
    service.tambah(contoh)


@app.get("/")
def halaman_utama():
    return app.send_static_file("index.html")


@app.get("/api/kendaraan")
def daftar():
    return jsonify(data=service.semua())


@app.get("/api/kendaraan/<plat>")
def detail(plat):
    return jsonify(data=service.cari(plat))


@app.post("/api/kendaraan")
def tambah():
    masukan = request.get_json()
    if not isinstance(masukan, dict):
        raise ValueError("Body harus berupa objek JSON")
    return jsonify(data=service.tambah(masukan)), 201


@app.delete("/api/kendaraan/<plat>")
def hapus(plat):
    service.hapus(plat)
    return jsonify(pesan="Data berhasil dihapus")


@app.get("/api/ringkasan")
def ringkasan():
    return jsonify(data=service.ringkasan())

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)