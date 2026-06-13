# BirdNet Classifier
Aplikasi web klasifikasi jenis burung menggunakan Convolutional Neural Network (CNN)
berbasis Transfer Learning MobileNetV2 yang dibangun dengan Flask.

---

## Deskripsi Proyek

BirdNet Classifier adalah aplikasi kecerdasan buatan berbasis web yang mampu
mengidentifikasi 20 spesies burung dari gambar yang diunggah oleh pengguna.
Model dibangun menggunakan arsitektur MobileNetV2 dengan pendekatan Transfer
Learning dari bobot ImageNet, kemudian di-deploy menggunakan Flask dan Railway.

Proyek ini dibuat sebagai pemenuhan Tugas 10 mata kuliah Kecerdasan Buatan
Program Studi Teknik Informatika Universitas Bale Bandung.

---

## Spesies Burung yang Dapat Diklasifikasikan

| No | Nama Burung               | Nama Ilmiah                  |
|----|---------------------------|------------------------------|
| 1  | Sikatan Babbler Abbott    | Malacocincla abbotti         |
| 2  | Booby Abbott              | Papasula abbotti             |
| 3  | Enggang Tanduk Habesh     | Bucorvus abyssinicus         |
| 4  | Jenjang Mahkota Afrika    | Balearica regulorum          |
| 5  | Kedasi Zamrud Afrika      | Chrysococcyx cupreus         |
| 6  | Bondol Api Afrika         | Lagonosticta senegala        |
| 7  | Penangkap Tiram Afrika    | Haematopus moquini           |
| 8  | Kangkareng Afrika         | Tockus fasciatus             |
| 9  | Angsa Cerek Afrika        | Nettapus auritus             |
| 10 | Albatros                  | Diomedea exulans             |
| 11 | Towhee Albert             | Melozone aberti              |
| 12 | Betet Alexandrine         | Psittacula eupatria          |
| 13 | Gagak Alpine              | Pyrrhocorax graculus         |
| 14 | Altamira Yellowthroat     | Geothlypis flavovelata       |
| 15 | Gagang Bayam Amerika      | Recurvirostra americana      |
| 16 | Kuntul Kecil Amerika      | Botaurus lentiginosus        |
| 17 | Mandar Amerika            | Fulica americana             |
| 18 | Flamingo Amerika          | Phoenicopterus ruber         |
| 19 | Kenari Emas Amerika       | Spinus tristis               |
| 20 | Alap-alap Amerika         | Falco sparverius             |

---

## Arsitektur Model

- Base Model   : MobileNetV2 dengan bobot pretrained ImageNet
- Tambahan     : GlobalAveragePooling2D, Dense 256 ReLU, Dropout 0.5, Dense 20 Softmax
- Input Shape  : 224 x 224 x 3
- Optimizer    : Adam
- Loss         : sparse_categorical_crossentropy
- Epochs       : 20 dengan EarlyStopping patience 5

---

## Struktur Folder
project-cnn-bird/

├── venv/

├── dataset/

│   ├── train/

│   ├── valid/

│   └── test/

├── static/

│   ├── css/

│   │   └── style.css

│   ├── js/

│   │   └── scripts.js

│   ├── img/

│   │   ├── accuracy_plot.png

│   │   └── loss_plot.png

│   └── uploads/

├── templates/

│   ├── index.html

│   └── result.html

├── train_model.py

├── app.py

├── model.h5

├── requirements.txt

└── Dockerfile

---

## Cara Menjalankan Secara Lokal

### 1. Clone atau Download Proyek

Download seluruh folder proyek dan buka menggunakan Visual Studio Code.

### 2. Buat Virtual Environment
python -m venv venv

### 3. Aktifkan Virtual Environment

Windows:
venv\Scripts\activate

Mac atau Linux:
source venv/bin/activate

### 4. Install Semua Library
pip install -r requirements.txt

### 5. Download Dataset

Download dataset dari Kaggle:
https://www.kaggle.com/datasets/umairshahpirzada/birds-20-species-image-classification

Ekstrak dan letakkan di dalam folder dataset dengan struktur:
dataset/

├── train/

├── valid/

└── test/

### 6. Jalankan Training Model
python train_model.py

Proses training akan menghasilkan file model.h5 dan dua grafik yang
disimpan di static/img/. Tunggu hingga terminal menampilkan pesan
TRAINING SELESAI DENGAN SUKSES.

### 7. Jalankan Aplikasi Flask
python app.py

### 8. Buka di Browser
http://127.0.0.1:5000

---

## Cara Deploy ke Railway

### 1. Buat Akun Railway

Daftar di https://railway.app menggunakan akun GitHub.

### 2. Upload Proyek ke GitHub

Pastikan seluruh file proyek sudah ada di repository GitHub kecuali
folder venv, folder dataset, dan file model.h5 karena ukurannya terlalu besar.

Buat file .gitignore dengan isi berikut:
venv/

dataset/

model.h5

static/uploads/

pycache/

*.pyc

### 3. Hubungkan Railway dengan GitHub

Buka Railway, klik New Project, pilih Deploy from GitHub Repo,
lalu pilih repository proyek ini.

### 4. Railway Otomatis Membaca Dockerfile

Railway akan otomatis mendeteksi Dockerfile dan menjalankan build.
Tunggu proses build selesai.

### 5. Dapatkan URL Aplikasi

Setelah deploy berhasil, Railway memberikan URL publik yang bisa
diakses oleh siapa saja.

---

## Catatan Penting

Model.h5 harus sudah ada sebelum aplikasi dijalankan baik secara
lokal maupun di Railway. Jika deploy ke Railway, model.h5 harus
diupload langsung ke repository GitHub karena Railway tidak bisa
menjalankan train_model.py secara otomatis. Namun karena ukuran
model.h5 bisa cukup besar, disarankan menggunakan Git LFS atau
menyimpan model di Google Drive lalu mengunduhnya saat startup.

---

## Teknologi yang Digunakan

- Python 3.11
- Flask 3.0.3
- TensorFlow 2.16.1
- MobileNetV2 Transfer Learning
- Bootstrap 5
- Google Fonts Poppins
- Font Awesome 6
- Docker
- Railway

---

## Dataset

Dataset berasal dari Kaggle dengan nama BIRDS 20 Species Image Classification
yang dibuat oleh umairshahpirzada. Dataset berisi 20 spesies burung dengan
total sekitar 3143 gambar training dan 100 gambar validasi.

Link dataset: https://www.kaggle.com/datasets/umairshahpirzada/birds-20-species-image-classification

---

## Pembuat

Nama         : Selsa Shafana Alfiyani
NIM          : 301240041
Program Studi: Teknik Informatika
Universitas  : Universitas Bale Bandung
Mata Kuliah  : Kecerdasan Buatan
Tugas        : Tugas 10 - Penerapan CNN pada Aplikasi Web Flask