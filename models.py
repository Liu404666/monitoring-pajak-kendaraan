"""Class domain. Tarif pajak di sini hanya CONTOH, bukan tarif resmi."""
from datetime import date


class Kendaraan:
    """Class induk (parent) untuk semua kendaraan dinas."""

    TARIF = 0.0          # diisi oleh class turunan
    JENIS = "umum"

    def __init__(self, plat, merek, nilai_jual, jatuh_tempo):
        # Atribut diawali "_" agar diakses lewat property (encapsulation)
        self.plat = plat
        self.merek = merek
        self.nilai_jual = nilai_jual
        self.jatuh_tempo = jatuh_tempo

    @property
    def plat(self):
        return self._plat

    @plat.setter
    def plat(self, nilai):
        self._plat = self._wajib_teks(nilai, "plat").upper()

    @property
    def merek(self):
        return self._merek

    @merek.setter
    def merek(self, nilai):
        self._merek = self._wajib_teks(nilai, "merek")

    @property
    def nilai_jual(self):
        return self._nilai_jual

    @nilai_jual.setter
    def nilai_jual(self, nilai):
        # bool adalah turunan int di Python, jadi harus ditolak secara khusus
        if isinstance(nilai, bool) or not isinstance(nilai, int):
            raise ValueError("nilai_jual harus berupa angka bulat")
        if nilai <= 0:
            raise ValueError("nilai_jual harus lebih dari 0")
        self._nilai_jual = nilai

    @property
    def jatuh_tempo(self):
        return self._jatuh_tempo

    @jatuh_tempo.setter
    def jatuh_tempo(self, nilai):
        teks = self._wajib_teks(nilai, "jatuh_tempo")
        try:
            self._jatuh_tempo = date.fromisoformat(teks)
        except ValueError:
            raise ValueError("jatuh_tempo harus tanggal valid berformat YYYY-MM-DD")

    @staticmethod
    def _wajib_teks(nilai, nama):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError(f"{nama} wajib diisi dengan teks")
        return nilai.strip()

    def hitung_pajak(self):
        return round(self.nilai_jual * self.TARIF)

    def status(self, hari_ini=None):
        sisa_hari = (self.jatuh_tempo - (hari_ini or date.today())).days
        if sisa_hari < 0:
            return "TERLAMBAT"
        elif sisa_hari <= 30:
            return "SEGERA JATUH TEMPO"
        return "AMAN"

    def ke_dict(self):
        return {
            "plat": self.plat,
            "merek": self.merek,
            "jenis": self.JENIS,
            "nilai_jual": self.nilai_jual,
            "jatuh_tempo": self.jatuh_tempo.isoformat(),
            "pajak": self.hitung_pajak(),
            "status": self.status(),
        }


class RodaDua(Kendaraan):
    TARIF = 0.01
    JENIS = "roda2"


class RodaEmpat(Kendaraan):
    TARIF = 0.015
    JENIS = "roda4"
    BIAYA_TAMBAHAN = 50_000

    def hitung_pajak(self):
        # Polymorphism: method sama, perilaku berbeda
        return super().hitung_pajak() + self.BIAYA_TAMBAHAN
