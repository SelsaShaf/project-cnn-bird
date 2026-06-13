# ============================================================
# Dockerfile
# Konfigurasi untuk membungkus aplikasi BirdNet Classifier
# agar bisa dijalankan di Railway menggunakan container Docker
# ============================================================

# Base image menggunakan Python 3.11 versi slim
# Versi slim lebih ringan karena tidak menyertakan package yang tidak perlu
FROM python:3.11-slim

# ============================================================
# SET WORKING DIRECTORY
# Semua perintah selanjutnya dijalankan dari folder /app
# ============================================================

WORKDIR /app

# ============================================================
# INSTALL DEPENDENCY SISTEM
# Beberapa library Python membutuhkan package sistem Linux
# ============================================================

RUN apt-get update && apt-get install -y \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# ============================================================
# COPY REQUIREMENTS TERLEBIH DAHULU
# Dilakukan sebelum copy semua file agar Docker bisa
# memanfaatkan cache layer jika requirements tidak berubah
# ============================================================

COPY requirements.txt .

# ============================================================
# INSTALL LIBRARY PYTHON
# Menginstall semua library dari requirements.txt
# Flag --no-cache-dir agar image lebih kecil
# ============================================================

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ============================================================
# COPY SEMUA FILE APLIKASI
# Menyalin seluruh isi folder project ke dalam container
# ============================================================

COPY . .

# ============================================================
# BUAT FOLDER YANG DIBUTUHKAN
# Memastikan folder uploads dan img tersedia di dalam container
# ============================================================

RUN mkdir -p static/uploads && \
    mkdir -p static/img

# ============================================================
# EXPOSE PORT
# Memberitahu Docker bahwa aplikasi berjalan di port 5000
# Railway akan memetakan port ini secara otomatis
# ============================================================

EXPOSE 5000

# ============================================================
# ENVIRONMENT VARIABLE
# Konfigurasi Flask agar berjalan dalam mode production
# ============================================================

ENV FLASK_APP=app.py
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

# ============================================================
# PERINTAH MENJALANKAN APLIKASI
# Menggunakan gunicorn sebagai web server production
# --workers 2 artinya 2 proses worker berjalan bersamaan
# --bind 0.0.0.0:5000 agar bisa diakses dari luar container
# --timeout 120 memberikan waktu lebih untuk proses prediksi
# ============================================================

CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "--timeout", "120", "app:app"]