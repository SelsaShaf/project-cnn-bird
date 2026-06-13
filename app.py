# ============================================================
# app.py
# File utama Flask sebagai backend aplikasi web
# Menangani routing, upload gambar, dan prediksi model CNN
# ============================================================

import os
import numpy as np
from flask import Flask, render_template, request, redirect, url_for
from tensorflow import keras
from PIL import Image
from werkzeug.utils import secure_filename

# ============================================================
# KONFIGURASI APLIKASI
# ============================================================

app = Flask(__name__)

UPLOAD_FOLDER   = 'static/uploads'
MODEL_PATH      = 'model.h5'
IMG_SIZE        = (224, 224)
ALLOWED_EXT     = {'jpg', 'jpeg', 'png'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ============================================================
# LOAD MODEL
# ============================================================

print("Memuat model CNN...")
model = keras.models.load_model(MODEL_PATH)
print("Model berhasil dimuat.\n")

# ============================================================
# DATA KELAS BURUNG
# ============================================================

CLASS_NAMES = [
    'ABBOTTS BABBLER',
    'ABBOTTS BOOBY',
    'ABYSSINIAN GROUND HORNBILL',
    'AFRICAN CROWNED CRANE',
    'AFRICAN EMERALD CUCKOO',
    'AFRICAN FIREFINCH',
    'AFRICAN OYSTER CATCHER',
    'AFRICAN PIED HORNBILL',
    'AFRICAN PYGMY GOOSE',
    'ALBATROSS',
    'ALBERTS TOWHEE',
    'ALEXANDRINE PARAKEET',
    'ALPINE CHOUGH',
    'ALTAMIRA YELLOWTHROAT',
    'AMERICAN AVOCET',
    'AMERICAN BITTERN',
    'AMERICAN COOT',
    'AMERICAN FLAMINGO',
    'AMERICAN GOLDFINCH',
    'AMERICAN KESTREL'
]

CLASS_NAMES_ID = [
    'Sikatan Babbler Abbott',
    'Booby Abbott',
    'Enggang Tanduk Habesh',
    'Jenjang Mahkota Afrika',
    'Kedasi Zamrud Afrika',
    'Bondol Api Afrika',
    'Penangkap Tiram Afrika',
    'Kangkareng Afrika',
    'Angsa Cerek Afrika',
    'Albatros',
    'Towhee Albert',
    'Betet Alexandrine',
    'Gagak Alpine',
    'Altamira Yellowthroat',
    'Gagang Bayam Amerika',
    'Kuntul Kecil Amerika',
    'Mandar Amerika',
    'Flamingo Amerika',
    'Kenari Emas Amerika',
    'Alap-alap Amerika'
]

CLASS_NAMES_LATIN = [
    'Malacocincla abbotti',
    'Papasula abbotti',
    'Bucorvus abyssinicus',
    'Balearica regulorum',
    'Chrysococcyx cupreus',
    'Lagonosticta senegala',
    'Haematopus moquini',
    'Tockus fasciatus',
    'Nettapus auritus',
    'Diomedea exulans',
    'Melozone aberti',
    'Psittacula eupatria',
    'Pyrrhocorax graculus',
    'Geothlypis flavovelata',
    'Recurvirostra americana',
    'Botaurus lentiginosus',
    'Fulica americana',
    'Phoenicopterus ruber',
    'Spinus tristis',
    'Falco sparverius'
]

CLASS_DESCRIPTION = [
    'Burung kecil pemakan serangga yang hidup di hutan lebat Asia Tenggara. Dikenal dengan suaranya yang khas dan kemampuan bersembunyi di semak belukar.',
    'Burung laut langka yang bersarang di pulau terpencil di Samudra Pasifik. Termasuk spesies yang terancam punah akibat hilangnya habitat.',
    'Rangkong terbesar di Afrika dengan tanduk besar di atas paruhnya. Hidup di padang savana dan memakan berbagai jenis hewan kecil.',
    'Burung jenjang elegan dengan mahkota bulu putih dan merah di kepalanya. Hidup di rawa dan padang rumput Afrika sub-Sahara.',
    'Burung parasit kecil dengan bulu hijau mengkilap seperti zamrud. Meletakkan telurnya di sarang burung lain untuk dierami.',
    'Burung pipit kecil berwarna merah cerah yang hidup di padang sabana Afrika. Sering terlihat berkelompok mencari biji-bijian.',
    'Burung pantai hitam putih dengan paruh oranye yang digunakan untuk membuka tiram. Hidup di sepanjang pantai berbatu Afrika.',
    'Rangkong berukuran sedang dengan paruh besar hitam putih. Hidup di hutan tropis Afrika dan memakan buah serta serangga.',
    'Bebek kecil berwarna cerah yang hidup di danau dan rawa Afrika. Termasuk bebek terkecil di benua Afrika.',
    'Burung laut berukuran besar dengan rentang sayap terlebar di dunia. Mampu terbang ribuan kilometer di atas lautan tanpa henti.',
    'Burung pipit kecoklatan yang hidup di semak kering Amerika Barat Daya. Memiliki kebiasaan mencari makan di tanah.',
    'Betet berukuran besar dengan bulu hijau dan lingkaran merah di lehernya. Berasal dari Asia Selatan dan sering dipelihara sebagai hewan peliharaan.',
    'Burung hitam mirip gagak yang hidup di pegunungan Eropa dan Asia. Dikenal kemampuannya bertahan di cuaca ekstrem pegunungan.',
    'Burung kecil berwarna kuning kehijauan yang hidup di semak tropis Meksiko. Termasuk burung yang sulit ditemukan di alam liar.',
    'Burung pantai anggun dengan paruh melengkung ke atas berwarna biru keabuan. Hidup di danau dangkal dan rawa Amerika Utara.',
    'Burung air pemalu yang hidup di rawa dan padang alang-alang Amerika Utara. Dikenal dengan kemampuan kamuflase yang luar biasa.',
    'Burung air hitam keabuan yang hidup di danau dan kolam Amerika Utara. Memiliki perisai frontal putih yang khas di dahinya.',
    'Burung flamingo berwarna merah muda cerah yang hidup di danau asin Amerika. Warna merahnya berasal dari pigmen dalam makanan yang dikonsumsinya.',
    'Burung pipit kecil berwarna kuning cerah yang hidup di ladang dan taman Amerika Utara. Jantan memiliki warna lebih cerah dibanding betina.',
    'Burung pemangsa kecil dengan kemampuan melayang di udara sambil mencari mangsa. Merupakan elang terkecil di Amerika Utara.'
]

# ============================================================
# DATA TAMBAHAN BURUNG
# Habitat, wilayah persebaran, dan status konservasi
# ============================================================

CLASS_HABITAT = [
    'Hutan hujan tropis dan hutan sekunder Asia Tenggara',
    'Pulau terpencil dan lautan Samudra Pasifik',
    'Padang savana, hutan terbuka, dan lahan pertanian Afrika',
    'Rawa, padang rumput basah, dan tepi danau Afrika',
    'Hutan tropis dan hutan sekunder Afrika sub-Sahara',
    'Padang savana kering dan semak belukar Afrika',
    'Pantai berbatu, muara sungai, dan tepi laut Afrika',
    'Hutan tropis dataran rendah dan hutan mangrove Afrika',
    'Danau, rawa, dan sungai bervegetasi lebat Afrika',
    'Lautan terbuka, tebing pantai, dan pulau terpencil',
    'Semak kering, padang pasir berbatu Amerika Barat Daya',
    'Hutan tropis, perkebunan, dan taman kota Asia Selatan',
    'Pegunungan berbatu, tebing curam, dan padang alpine Eropa',
    'Semak tropis lebat dan tepi hutan Meksiko dan Amerika Tengah',
    'Danau dangkal, rawa asin, dan padang rumput basah Amerika',
    'Rawa, padang alang-alang, dan tepi danau Amerika Utara',
    'Danau, kolam, sungai, dan lahan basah Amerika Utara',
    'Danau asin, laguna pantai, dan rawa Amerika Tengah dan Selatan',
    'Padang rumput, ladang pertanian, dan taman Amerika Utara',
    'Padang terbuka, tepi hutan, dan lahan pertanian Amerika Utara'
]

CLASS_WILAYAH = [
    'Asia Tenggara termasuk Indonesia, Malaysia, dan Thailand',
    'Pulau Christmas di Samudra Hindia dan Samudra Pasifik',
    'Afrika sub-Sahara dari Senegal hingga Ethiopia dan Kenya',
    'Afrika sub-Sahara dari Sudan hingga Afrika Selatan',
    'Afrika sub-Sahara dari Guinea hingga Tanzania',
    'Afrika sub-Sahara dari Senegal hingga Sudan',
    'Pesisir selatan Afrika dari Namibia hingga Afrika Selatan',
    'Afrika Barat dan Tengah dari Gambia hingga Gabon',
    'Afrika sub-Sahara dari Senegal hingga Tanzania',
    'Samudra Selatan, Samudra Hindia, dan Samudra Pasifik bagian selatan',
    'Amerika Serikat bagian barat daya khususnya Arizona dan Texas',
    'Asia Selatan dan Asia Tenggara dari Pakistan hingga Singapura',
    'Pegunungan Eropa dan Asia Tengah dari Spanyol hingga China',
    'Meksiko bagian timur laut dan Amerika Tengah bagian utara',
    'Amerika Utara dari Kanada hingga Meksiko bagian barat',
    'Amerika Utara dari Kanada hingga Amerika Serikat bagian tengah',
    'Amerika Utara dan Amerika Tengah dari Kanada hingga Panama',
    'Amerika Tengah, Karibia, dan Amerika Selatan bagian utara',
    'Amerika Utara dari Kanada hingga Meksiko bagian utara',
    'Amerika Utara dari Kanada hingga Amerika Tengah'
]

CLASS_KONSERVASI = [
    'Rentan',
    'Kritis',
    'Hampir Terancam',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah',
    'Berisiko Rendah'
]

# Warna badge status konservasi
KONSERVASI_BADGE = {
    'Kritis'           : 'danger',
    'Terancam'         : 'danger',
    'Rentan'           : 'warning',
    'Hampir Terancam'  : 'warning',
    'Berisiko Rendah'  : 'success'
}

CLASS_TRAIN_COUNT = [
    166, 180, 179, 137, 154, 137, 155, 188, 179, 133,
    161, 165, 166, 150, 179, 170, 158, 164, 133, 155
]

# ============================================================
# FUNGSI BANTU
# ============================================================

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXT

def preprocess_image(image_path):
    img = Image.open(image_path).convert('RGB')
    img = img.resize(IMG_SIZE)
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# ============================================================
# ROUTING
# ============================================================

@app.route('/')
def index():
    table_data = []
    for i in range(len(CLASS_NAMES)):
        table_data.append({
            'no'         : i + 1,
            'nama_id'    : CLASS_NAMES_ID[i],
            'nama_latin' : CLASS_NAMES_LATIN[i],
            'jumlah'     : CLASS_TRAIN_COUNT[i]
        })
    return render_template('index.html', table_data=table_data)


@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return redirect(url_for('index'))

    file = request.files['file']

    if file.filename == '' or not allowed_file(file.filename):
        return redirect(url_for('index'))

    filename    = secure_filename(file.filename)
    file_path   = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)

    img_array   = preprocess_image(file_path)
    predictions = model.predict(img_array)[0]

    predicted_index     = int(np.argmax(predictions))
    confidence          = float(predictions[predicted_index]) * 100

    # Tentukan badge warna berdasarkan confidence
    if confidence >= 80:
        confidence_badge  = 'success'
        confidence_label  = 'Sangat Yakin'
    elif confidence >= 50:
        confidence_badge  = 'warning'
        confidence_label  = 'Cukup Yakin'
    else:
        confidence_badge  = 'danger'
        confidence_label  = 'Kurang Yakin'

    # Ambil status konservasi dan warna badge
    status_konservasi   = CLASS_KONSERVASI[predicted_index]
    konservasi_badge    = KONSERVASI_BADGE.get(status_konservasi, 'secondary')

    # Siapkan data top 5 probabilitas untuk grafik
    all_probs_raw = []
    for i in range(len(CLASS_NAMES)):
        all_probs_raw.append({
            'nama'  : CLASS_NAMES_ID[i],
            'prob'  : round(float(predictions[i]) * 100, 2)
        })

    all_probs_sorted = sorted(all_probs_raw, key=lambda x: x['prob'], reverse=True)

    # Top 5 untuk grafik bar chart
    top5_probs  = all_probs_sorted[:5]

    image_url = file_path.replace('\\', '/')

    return render_template(
        'result.html',
        image_url           = image_url,
        nama_id             = CLASS_NAMES_ID[predicted_index],
        nama_latin          = CLASS_NAMES_LATIN[predicted_index],
        nama_en             = CLASS_NAMES[predicted_index],
        confidence          = round(confidence, 2),
        confidence_badge    = confidence_badge,
        confidence_label    = confidence_label,
        deskripsi           = CLASS_DESCRIPTION[predicted_index],
        habitat             = CLASS_HABITAT[predicted_index],
        wilayah             = CLASS_WILAYAH[predicted_index],
        konservasi          = status_konservasi,
        konservasi_badge    = konservasi_badge,
        all_probs           = all_probs_sorted,
        top5_probs          = top5_probs
    )


# ============================================================
# JALANKAN APLIKASI
# ============================================================

if __name__ == '__main__':
    app.run(debug=True)