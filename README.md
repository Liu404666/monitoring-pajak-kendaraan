# Monitoring Pajak Kendaraan Dinas

REST API dan halaman web untuk memantau pajak kendaraan dinas.
Tarif dan data hanya contoh. Data disimpan di memori (hilang saat restart).

## Identitas
- Nama      : Muhammad Rizky
- NPM       : 2371020020
- Kelas     : 7A
- Kelompok  : 17

## Tautan
- Repositori: https://github.com/Liu404666/monitoring-pajak-kendaraan.git
- Video     : https://drive.google.com/drive/folders/1grHQIrKCrjaOQv-gJawG3SZlDXpiIGr-?usp=sharing

## Teknologi
Python, Flask, Gunicorn, HTML, JavaScript, Docker, Postman

## Cara menjalankan
```bash
docker build -t pajak-api .
docker run --rm -p 5001:5001 pajak-api
```
Buka http://localhost:5001

## Endpoint
| Method | URL | Fungsi |
|---|---|---|
| GET | /api/kendaraan | Daftar kendaraan |
| GET | /api/kendaraan/{plat} | Detail kendaraan |
| POST | /api/kendaraan | Tambah kendaraan |
| DELETE | /api/kendaraan/{plat} | Hapus kendaraan |
| GET | /api/ringkasan | Ringkasan pajak |

## Penerapan OOP
- Encapsulation: property dan setter pada class Kendaraan
- Inheritance: RodaDua dan RodaEmpat mewarisi Kendaraan
- Polymorphism: hitung_pajak() pada RodaEmpat

## Penanganan error
Status 400, 404, 405, 409, 415, dan 500 dikembalikan dalam format JSON.