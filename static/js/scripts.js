// ============================================================
// scripts.js
// JavaScript Custom untuk BirdNet Classifier
// Menangani preview gambar, validasi, loading, dan animasi
// ============================================================


document.addEventListener('DOMContentLoaded', function () {

    // ============================================================
    // AMBIL ELEMEN DOM
    // Pengecekan null dilakukan sebelum setiap fungsi dijalankan
    // karena beberapa elemen hanya ada di index.html saja
    // ============================================================

    const fileInput        = document.getElementById('fileInput');
    const uploadArea       = document.getElementById('uploadArea');
    const previewContainer = document.getElementById('previewContainer');
    const previewImage     = document.getElementById('previewImage');
    const previewName      = document.getElementById('previewName');
    const uploadForm       = document.getElementById('uploadForm');
    const submitBtn        = document.getElementById('submitBtn');
    const btnText          = document.getElementById('btnText');
    const btnSpinner       = document.getElementById('btnSpinner');


    // ============================================================
    // FUNGSI PREVIEW GAMBAR
    // Menampilkan gambar yang dipilih sebelum dikirim ke server
    // ============================================================

    if (fileInput) {
        fileInput.addEventListener('change', function (e) {
            const file = e.target.files[0];

            if (!file) return;

            // Validasi format file
            const validTypes = ['image/jpeg', 'image/jpg', 'image/png'];
            if (!validTypes.includes(file.type)) {
                showAlert('Format file tidak didukung. Gunakan JPG atau PNG.');
                fileInput.value = '';
                resetUploadArea();
                return;
            }

            // Validasi ukuran file maksimal 10MB
            const maxSize = 10 * 1024 * 1024;
            if (file.size > maxSize) {
                showAlert('Ukuran file terlalu besar. Maksimal 10MB.');
                fileInput.value = '';
                resetUploadArea();
                return;
            }

            // Baca file dan tampilkan preview
            const reader = new FileReader();
            reader.onload = function (event) {
                previewImage.src = event.target.result;

                // Tampilkan container preview
                previewContainer.classList.remove('d-none');

                // Tampilkan nama dan ukuran file
                previewName.textContent = file.name + ' — ' + formatFileSize(file.size);

                // Ubah tampilan area upload menandakan file sudah dipilih
                uploadArea.style.borderColor     = '#2a9d8f';
                uploadArea.style.backgroundColor = 'rgba(42, 157, 143, 0.08)';

                // Ganti ikon dan teks area upload
                const uploadIcon = uploadArea.querySelector('.upload-icon');
                const uploadText = uploadArea.querySelector('.upload-text');
                if (uploadIcon) uploadIcon.style.color = '#2a9d8f';
                if (uploadText) uploadText.textContent  = 'Gambar berhasil dipilih';
            };
            reader.readAsDataURL(file);
        });
    }


    // ============================================================
    // FUNGSI DRAG AND DROP
    // Memungkinkan user menyeret gambar ke area upload
    // ============================================================

    if (uploadArea) {

        // Cegah browser membuka file secara langsung saat drag
        uploadArea.addEventListener('dragover', function (e) {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });

        uploadArea.addEventListener('dragleave', function () {
            uploadArea.classList.remove('dragover');
        });

        uploadArea.addEventListener('drop', function (e) {
            e.preventDefault();
            uploadArea.classList.remove('dragover');

            const files = e.dataTransfer.files;
            if (files.length > 0) {
                fileInput.files = files;
                fileInput.dispatchEvent(new Event('change'));
            }
        });
    }


    // ============================================================
    // FUNGSI LOADING SPINNER
    // Menampilkan animasi loading saat form dikirim ke server
    // ============================================================

    if (uploadForm) {
        uploadForm.addEventListener('submit', function (e) {

            // Pastikan file sudah dipilih
            if (!fileInput.files || fileInput.files.length === 0) {
                e.preventDefault();
                showAlert('Pilih gambar terlebih dahulu sebelum mengklasifikasikan.');
                return;
            }

            // Tampilkan spinner dan sembunyikan teks tombol
            if (btnText)    btnText.classList.add('d-none');
            if (btnSpinner) btnSpinner.classList.remove('d-none');
            if (submitBtn)  submitBtn.disabled = true;
        });
    }


    // ============================================================
    // FUNGSI ANIMASI BAR CHART TOP 5
    // Animasi bar fill di result.html menggunakan data-width
    // ============================================================

    const barFills = document.querySelectorAll('.bar-fill');
    if (barFills.length > 0) {
        barFills.forEach(function (bar, index) {
            const targetWidth = bar.getAttribute('data-width');
            bar.style.width   = '0%';

            // Setiap bar muncul dengan delay berbeda agar terasa berurutan
            setTimeout(function () {
                bar.style.width = targetWidth + '%';
            }, 200 + index * 120);
        });
    }


    // ============================================================
    // FUNGSI ANIMASI PROGRESS BAR PROBABILITAS SEMUA KELAS
    // Animasi progress bar di result.html menggunakan data-width
    // ============================================================

    const probBars = document.querySelectorAll('.prob-bar');
    if (probBars.length > 0) {
        probBars.forEach(function (bar, index) {
            const targetWidth = bar.getAttribute('data-width');
            bar.style.width   = '0%';

            setTimeout(function () {
                bar.style.width = targetWidth + '%';
            }, 300 + index * 40);
        });
    }


    // ============================================================
    // FUNGSI ANIMASI MASUK HALAMAN
    // Elemen card muncul dengan efek fade in saat halaman dibuka
    // ============================================================

    const fadeElements = document.querySelectorAll(
        '.result-card, .upload-card, .prob-card, .info-card, .step-card, ' +
        '.dataset-stat-card, .dataset-info-card, .spec-card, .tips-card, .model-info'
    );

    if (fadeElements.length > 0) {
        fadeElements.forEach(function (el, index) {
            el.style.opacity    = '0';
            el.style.transform  = 'translateY(24px)';
            el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';

            setTimeout(function () {
                el.style.opacity   = '1';
                el.style.transform = 'translateY(0)';
            }, 80 + index * 100);
        });
    }


    // ============================================================
    // FUNGSI INTERSECTION OBSERVER
    // Animasi elemen muncul saat di-scroll ke dalam viewport
    // ============================================================

    const observerOptions = {
        threshold : 0.15,
        rootMargin: '0px 0px -40px 0px'
    };

    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.style.opacity   = '1';
                entry.target.style.transform = 'translateY(0)';
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Terapkan observer ke semua card yang belum terlihat
    const observeTargets = document.querySelectorAll(
        '.info-card, .step-card, .dataset-stat-card, .spec-card'
    );

    observeTargets.forEach(function (el) {
        el.style.opacity    = '0';
        el.style.transform  = 'translateY(30px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });


    // ============================================================
    // FUNGSI NAVBAR SCROLL
    // Menambahkan efek pada navbar saat halaman di-scroll
    // ============================================================

    const navbar = document.querySelector('.navbar');
    if (navbar) {
        window.addEventListener('scroll', function () {
            if (window.scrollY > 60) {
                navbar.style.backgroundColor = 'rgba(21, 29, 43, 0.98)';
                navbar.style.backdropFilter  = 'blur(12px)';
                navbar.style.boxShadow       = '0 4px 24px rgba(0, 0, 0, 0.4)';
            } else {
                navbar.style.backgroundColor = '#151d2b';
                navbar.style.backdropFilter  = 'none';
                navbar.style.boxShadow       = 'none';
            }
        });
    }


    // ============================================================
    // FUNGSI SMOOTH SCROLL
    // Scroll halus saat klik anchor link di navbar
    // ============================================================

    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function (link) {
        link.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');

            if (targetId === '#') return;

            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                e.preventDefault();
                const offsetTop = targetElement.offsetTop - 75;
                window.scrollTo({
                    top      : offsetTop,
                    behavior : 'smooth'
                });
            }
        });
    });


    // ============================================================
    // FUNGSI ACTIVE NAV LINK
    // Menandai nav link yang aktif sesuai section yang sedang
    // terlihat di layar saat user scroll
    // ============================================================

    const sections  = document.querySelectorAll('section[id]');
    const navLinks  = document.querySelectorAll('.nav-link');

    if (sections.length > 0 && navLinks.length > 0) {
        window.addEventListener('scroll', function () {
            let currentSection = '';

            sections.forEach(function (section) {
                const sectionTop = section.offsetTop - 100;
                if (window.scrollY >= sectionTop) {
                    currentSection = section.getAttribute('id');
                }
            });

            navLinks.forEach(function (link) {
                link.classList.remove('active');
                const href = link.getAttribute('href');
                if (href && href.includes(currentSection) && currentSection !== '') {
                    link.classList.add('active');
                }
            });
        });
    }


    // ============================================================
    // FUNGSI COUNTER ANIMASI
    // Angka statistik di hero section dihitung dari 0 ke target
    // ============================================================

    const statNumbers = document.querySelectorAll('.stat-number, .dataset-stat-number');

    if (statNumbers.length > 0) {

        const countObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    const el         = entry.target;
                    const rawText    = el.textContent.trim();

                    // Ambil angka dari teks, abaikan karakter non-angka
                    const targetNum  = parseInt(rawText.replace(/[^0-9]/g, ''));
                    const suffix     = rawText.replace(/[0-9]/g, '');

                    // Jika tidak ada angka yang bisa diparsing lewati
                    if (isNaN(targetNum)) return;

                    let current  = 0;
                    const step   = Math.ceil(targetNum / 40);
                    const timer  = setInterval(function () {
                        current += step;
                        if (current >= targetNum) {
                            current = targetNum;
                            clearInterval(timer);
                        }
                        el.textContent = current + suffix;
                    }, 30);

                    countObserver.unobserve(el);
                }
            });
        }, { threshold: 0.5 });

        statNumbers.forEach(function (el) {
            countObserver.observe(el);
        });
    }


    // ============================================================
    // FUNGSI BANTU: RESET UPLOAD AREA
    // Mengembalikan tampilan area upload ke kondisi awal
    // ============================================================

    function resetUploadArea() {
        if (!uploadArea) return;

        uploadArea.style.borderColor     = '';
        uploadArea.style.backgroundColor = '';

        const uploadIcon = uploadArea.querySelector('.upload-icon');
        const uploadText = uploadArea.querySelector('.upload-text');
        if (uploadIcon) uploadIcon.style.color  = '';
        if (uploadText) uploadText.textContent  = 'Klik atau seret gambar ke sini';

        if (previewContainer) previewContainer.classList.add('d-none');
        if (previewImage)     previewImage.src = '#';
        if (previewName)      previewName.textContent = '';
    }


    // ============================================================
    // FUNGSI BANTU: FORMAT UKURAN FILE
    // Mengubah bytes menjadi format yang mudah dibaca
    // ============================================================

    function formatFileSize(bytes) {
        if (bytes < 1024) {
            return bytes + ' B';
        } else if (bytes < 1024 * 1024) {
            return (bytes / 1024).toFixed(1) + ' KB';
        } else {
            return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
        }
    }


    // ============================================================
    // FUNGSI BANTU: TAMPILKAN ALERT
    // Menampilkan pesan error kepada user di atas form
    // ============================================================

    function showAlert(message) {

        // Hapus alert sebelumnya jika masih ada
        const existingAlert = document.querySelector('.custom-alert');
        if (existingAlert) existingAlert.remove();

        // Buat elemen alert baru
        const alert       = document.createElement('div');
        alert.className   = 'custom-alert alert alert-warning alert-dismissible fade show mt-3';
        alert.innerHTML   =
            '<i class="fa-solid fa-triangle-exclamation me-2"></i>' +
            message +
            '<button type="button" class="btn-close btn-close-white" data-bs-dismiss="alert"></button>';

        // Sisipkan di atas form
        if (uploadForm) {
            uploadForm.insertAdjacentElement('beforebegin', alert);
        }

        // Hapus otomatis setelah 4 detik
        setTimeout(function () {
            if (alert && alert.parentNode) {
                alert.classList.remove('show');
                setTimeout(function () {
                    if (alert.parentNode) alert.remove();
                }, 300);
            }
        }, 4000);
    }

});