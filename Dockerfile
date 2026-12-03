FROM python:3.12-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1

# Dependency disalin lebih dulu agar layer ini di-cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Jalankan sebagai user biasa, bukan root
RUN useradd --create-home appuser
USER appuser

EXPOSE 5001

# 1 worker: data disimpan di memori, tiap worker punya salinan sendiri
CMD ["gunicorn", "--bind", "0.0.0.0:5001", "--workers", "1", "app:app"]