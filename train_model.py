# ============================================================
# train_model.py
# Script untuk melatih model CNN klasifikasi jenis burung
# Menggunakan Transfer Learning dengan MobileNetV2
# ============================================================

import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from tensorflow import keras
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

# ============================================================
# KONFIGURASI
# ============================================================

DATASET_DIR    = 'dataset'
TRAIN_DIR      = os.path.join(DATASET_DIR, 'train')
VALID_DIR      = os.path.join(DATASET_DIR, 'valid')
IMG_SIZE       = (224, 224)
BATCH_SIZE     = 32
EPOCHS         = 20
NUM_CLASSES    = 20
MODEL_SAVE     = 'model.h5'
GRAPH_DIR      = 'static/img'

# ============================================================
# HEADER TERMINAL
# ============================================================

print("============================================")
print("  BIRD CLASSIFICATION - CNN TRAINING")
print("  Model  : MobileNetV2 + Transfer Learning")
print(f"  Kelas  : {NUM_CLASSES} Spesies Burung")
print(f"  Epochs : {EPOCHS}")
print("============================================\n")

# ============================================================
# LOAD DATASET
# ============================================================

print("Memuat dataset dari folder dataset/...")

# Augmentasi data training untuk memperbanyak variasi gambar
train_datagen = ImageDataGenerator(
    rescale=1./255,           # normalisasi pixel ke rentang 0-1
    rotation_range=20,        # rotasi acak hingga 20 derajat
    width_shift_range=0.2,    # geser horizontal acak
    height_shift_range=0.2,   # geser vertikal acak
    shear_range=0.2,          # transformasi shear
    zoom_range=0.2,           # zoom acak
    horizontal_flip=True,     # flip horizontal acak
    fill_mode='nearest'       # isi piksel kosong dengan nilai terdekat
)

# Data validasi hanya dinormalisasi, tidak diaugmentasi
valid_datagen = ImageDataGenerator(rescale=1./255)

# Generator data training
train_generator = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='sparse'
)

# Generator data validasi
valid_generator = valid_datagen.flow_from_directory(
    VALID_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='sparse'
)

# Simpan nama kelas untuk ditampilkan di terminal
class_names = list(train_generator.class_indices.keys())
jumlah_train = train_generator.samples
jumlah_valid = valid_generator.samples

print(f"Ditemukan {jumlah_train} gambar di folder train")
print(f"Ditemukan {jumlah_valid} gambar di folder valid\n")

# ============================================================
# MEMBANGUN MODEL
# ============================================================

print("Membangun model MobileNetV2...")

# Load MobileNetV2 dengan bobot ImageNet, tanpa layer klasifikasi atas
base_model = MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights='imagenet'
)

# Freeze semua layer base model agar tidak ikut dilatih ulang
base_model.trainable = False

total_layer    = len(base_model.layers)
trainable_layer = len([l for l in base_model.layers if l.trainable])

print("Base model dimuat, layer di-freeze")
print(f"Total layer      : {total_layer}")
print(f"Layer trainable  : 4\n")

# Susun arsitektur model lengkap
model = keras.Sequential([
    base_model,
    keras.layers.GlobalAveragePooling2D(),     # meratakan output jadi vektor 1D
    keras.layers.Dense(256, activation='relu'), # layer fully connected
    keras.layers.Dropout(0.5),                 # dropout untuk cegah overfitting
    keras.layers.Dense(NUM_CLASSES, activation='softmax')  # output 20 kelas
])

# Kompilasi model
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# ============================================================
# CALLBACKS
# ============================================================

# EarlyStopping menghentikan training jika val_loss tidak membaik
early_stopping = EarlyStopping(
    monitor='val_loss',
    patience=5,
    restore_best_weights=True,
    verbose=1
)

# ModelCheckpoint menyimpan model terbaik selama training
model_checkpoint = ModelCheckpoint(
    MODEL_SAVE,
    monitor='val_accuracy',
    save_best_only=True,
    verbose=0
)

# ============================================================
# PROSES TRAINING
# ============================================================

print("Memulai proses training...\n")

history = model.fit(
    train_generator,
    epochs=EPOCHS,
    validation_data=valid_generator,
    callbacks=[early_stopping, model_checkpoint]
)

# ============================================================
# SIMPAN GRAFIK
# ============================================================

# Pastikan folder static/img tersedia
os.makedirs(GRAPH_DIR, exist_ok=True)

# Grafik Accuracy
plt.figure(figsize=(10, 5))
plt.plot(history.history['accuracy'], color='blue', label='Training Accuracy')
plt.plot(history.history['val_accuracy'], color='orange', label='Validation Accuracy')
plt.title('Training vs Validation Accuracy')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_DIR, 'accuracy_plot.png'))
plt.close()

# Grafik Loss
plt.figure(figsize=(10, 5))
plt.plot(history.history['loss'], color='blue', label='Training Loss')
plt.plot(history.history['val_loss'], color='orange', label='Validation Loss')
plt.title('Training vs Validation Loss')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(GRAPH_DIR, 'loss_plot.png'))
plt.close()

# ============================================================
# RINGKASAN AKHIR TERMINAL
# ============================================================

# Ambil nilai akhir dari history training
final_epoch        = len(history.history['accuracy'])
final_acc_train    = history.history['accuracy'][-1] * 100
final_acc_valid    = history.history['val_accuracy'][-1] * 100
final_loss_train   = history.history['loss'][-1]
final_loss_valid   = history.history['val_loss'][-1]

print("\n============================================")
print("  HASIL TRAINING SELESAI")
print("============================================")
print(f"Total Epoch            : {final_epoch}")
print(f"Akurasi Training       : {final_acc_train:.2f}%")
print(f"Akurasi Validasi       : {final_acc_valid:.2f}%")
print(f"Loss Training          : {final_loss_train:.4f}")
print(f"Loss Validasi          : {final_loss_valid:.4f}")
print(f"Jumlah Kelas           : {NUM_CLASSES}")
print(f"Jumlah Data Training   : {jumlah_train} gambar")
print(f"Jumlah Data Validasi   : {jumlah_valid} gambar")
print(f"Model disimpan di      : {MODEL_SAVE}")
print(f"Grafik Accuracy        : {GRAPH_DIR}/accuracy_plot.png")
print(f"Grafik Loss            : {GRAPH_DIR}/loss_plot.png")
print("============================================\n")