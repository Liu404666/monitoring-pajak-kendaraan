"""Logika bisnis: mengelola kumpulan kendaraan di memori."""
from models import RodaDua, RodaEmpat


class DataTidakDitemukan(Exception):
    pass


class DataDuplikat(Exception):
    pass


class KendaraanService:
    JENIS_VALID = {"roda2": RodaDua, "roda4": RodaEmpat}   # Dictionary
    FIELD_WAJIB = ["plat", "merek", "jenis", "nilai_jual", "jatuh_tempo"]  # List

    def __init__(self):
        self._data = {}   # key: nomor plat, value: object Kendaraan

    def tambah(self, masukan):
        # Perulangan: kumpulkan semua field yang kosong
        kosong = []
        for field in self.FIELD_WAJIB:
            if masukan.get(field) in (None, ""):
                kosong.append(field)
        if kosong:
            raise ValueError(f"Field wajib diisi: {', '.join(kosong)}")

        jenis = masukan["jenis"]
        if not isinstance(jenis, str) or jenis not in self.JENIS_VALID:
            raise ValueError("jenis harus 'roda2' atau 'roda4'")

        kelas = self.JENIS_VALID[jenis]
        kendaraan = kelas(
            masukan["plat"], masukan["merek"],
            masukan["nilai_jual"], masukan["jatuh_tempo"],
        )
        if kendaraan.plat in self._data:
            raise DataDuplikat(f"Plat {kendaraan.plat} sudah terdaftar")
        self._data[kendaraan.plat] = kendaraan
        return kendaraan.ke_dict()

    def semua(self):
        return [k.ke_dict() for k in self._data.values()]

    def cari(self, plat):
        kendaraan = self._data.get(plat.strip().upper())
        if kendaraan is None:
            raise DataTidakDitemukan(f"Kendaraan {plat} tidak ditemukan")
        return kendaraan.ke_dict()

    def hapus(self, plat):
        data = self.cari(plat)
        del self._data[data["plat"]]

    def ringkasan(self):
        total_pajak = 0
        per_status = {}
        for item in self.semua():
            total_pajak += item["pajak"]
            per_status[item["status"]] = per_status.get(item["status"], 0) + 1
        return {"jumlah": len(self._data), "total_pajak": total_pajak,
                "per_status": per_status}