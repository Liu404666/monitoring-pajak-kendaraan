"""Penanganan error terpusat: semua error keluar sebagai JSON."""
from flask import jsonify
from werkzeug.exceptions import HTTPException

from service import DataDuplikat, DataTidakDitemukan


def daftarkan_error_handler(app):
    def balas(pesan, kode):
        return jsonify(error=pesan, status=kode), kode

    @app.errorhandler(ValueError)
    def input_salah(e):
        return balas(str(e), 400)

    @app.errorhandler(DataTidakDitemukan)
    def tidak_ditemukan(e):
        return balas(str(e), 404)

    @app.errorhandler(DataDuplikat)
    def duplikat(e):
        return balas(str(e), 409)

    @app.errorhandler(HTTPException)
    def error_http(e):
        pesan = {
            400: "Format JSON tidak valid",
            404: "Alamat tidak ditemukan",
            405: "Method tidak diizinkan",
            415: "Content-Type harus application/json",
        }.get(e.code, e.description)
        return balas(pesan, e.code)

    @app.errorhandler(Exception)
    def error_server(e):
        app.logger.exception(e)   # detail dicatat di log, tidak dikirim ke user
        return balas("Terjadi kesalahan pada server", 500)