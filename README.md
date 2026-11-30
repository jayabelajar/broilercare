# BroilerCare — Sistem Pakar Diagnosis Penyakit Ayam Broiler (Certainty Factor)

Aplikasi **Mobile Sistem Pakar** berbasis **React Native (Expo) + TypeScript + SQLite (Offline-First)** yang terintegrasi dengan **Server Backend Next.js & Database Cloud Supabase PostgreSQL** untuk membantu peternak ayam broiler melakukan deteksi dini penyakit berdasarkan gejala klinis menggunakan metode **Certainty Factor (CF)**.

> **Arsitektur 2 Repository:**
> - 📱 **Mobile App & Dokumentasi Skripsi (Repo Ini):** [https://github.com/jayabelajar/ohmychick](https://github.com/jayabelajar/ohmychick)
> - ☁️ **Backend REST API & Admin Panel (Next.js + Supabase):** [https://github.com/jayabelajar/backendbroiler](https://github.com/jayabelajar/backendbroiler)

---

## 📚 Landasan Ilmiah & Basis Pengetahuan
Basis pengetahuan utama mengacu pada penelitian primer yang telah diaudit dan dinormalisasi:
- **Rujukan Primer:** Yoga Handoko Agustin, Asri Mulyani, & Pendi Sopandi (2024). *"Implementasi Metode Certainty Faktor Pada Sistem Diagnosa Penyakit Ayam Pedaging (Broiler)"*, **Jurnal Algoritma**, Vol. 21 No. 2, hlm. 332–342. DOI: [10.33364/algoritma/v.21-2.1526](https://doi.org/10.33364/algoritma/v.21-2.1526).
- **Cakupan Basis Pengetahuan:**
  - **13 Penyakit Ayam Broiler (`P01` – `P13`)** lengkap dengan patogen penyebab, tingkat risiko, solusi penanganan medis, pencegahan biosekuriti, dan profil kerentanan umur flok.
  - **35 Indikator Gejala Klinis Unik** (hasil audit dan normalisasi 5 pasang gejala duplikat dari 40 kode gejala `G01` – `G40`) dalam 5 kategori biologis: *Pernapasan*, *Pencernaan*, *Saraf & Perilaku*, *Kepala & Fasial*, serta *Fisik & Performa*.
  - **59 Aturan Relasi & Bobot Certainty Factor ($MB$, $MD$, $CF_{pakar}$)** beserta status keterlacakan (*provenance*).
  - **10 Sampel Kasus Pengujian Empiris** (*Accuracy* 80%, *Precision* 80%, *Recall* 100%, *F1-Score* 88,9%).

---

## ✨ Fitur Utama Aplikasi Mobile (`BroilerCare`)

1. **Alur Onboarding & Persistensi Sesi Login Cerdas:**
   - Saat aplikasi dijalankan ulang (*fresh start*), aplikasi selalu menampilkan **3 layar Onboarding** edukasi terlebih dahulu, **kecuali** pengguna sudah login dan mencentang **"Simpan Sesi Login di Perangkat Ini"** (disimpan di tabel `app_metadata` SQLite).
2. **Arsitektur Offline-First (SQLite) + Sinkronisasi Dua Arah ke Server Backend (Next.js & Supabase):**
   - **100% Bekerja Tanpa Internet di Kandang:** Seluruh perhitungan Certainty Factor, katalog penyakit, autentikasi lokal, dan riwayat konsultasi berjalan di SQLite lokal (`expo-sqlite`).
   - **Antrian Sinkronisasi (`sync_queue`):** Setiap sesi diagnosis atau perubahan profil yang dilakukan saat offline disimpan dengan status `PENDING_SYNC`.
   - **Auto-Sync & Pull Basis Pengetahuan:** Begitu perangkat terhubung ke internet (atau menekan tombol **"Sinkron"** di Beranda / Profil), aplikasi otomatis mengirim antrian diagnosis ke Server Backend Next.js (`/api/v1/sync`) & Supabase Cloud (`https://cmysyjubtdosxapychqc.supabase.co`), sekaligus menarik (*pull*) pembaruan daftar gejala, penyakit, dan bobot CF terbaru dari Panel Admin.
3. **Alur Konsultasi 3 Langkah & Transparansi Hitungan:**
   - **Langkah 1 (Identifikasi Flok):** Nama kandang, umur ayam (hari), jumlah populasi, jumlah bergejala, dan catatan lapangan.
   - **Langkah 2 (Pemilihan Gejala):** Pencarian & filter 35 gejala unik dalam 5 kategori klinis (validasi minimal 2 gejala).
   - **Langkah 3 (Skala Keyakinan Pengguna):** 4 pilihan skala $CF_{user}$ (*Ragu-ragu* `0.2`, *Cukup Yakin* `0.5`, *Yakin* `0.8`, *Sangat Yakin* `1.0`).
   - **Hasil Diagnosis Komprehensif:** Menampilkan penyakit utama, persentase CF, **Evaluasi Relevansi Fase Umur Flok**, akordeon **Rincian Hitungan Matematis**, **Diagnosis Banding**, solusi penanganan, pencegahan, serta **Ekspor Laporan PDF**.
4. **Panel Simulasi Uji 10 Kasus Jurnal:**
   - Memungkinkan pengujian reproduktifitas 10 sampel kasus dari Tabel 6 jurnal rujukan secara interaktif langsung di dalam aplikasi.

---

## 🗂️ Struktur Direktori Repository Mobile

```text
broilercare/
├── App.tsx                         # Entry point utama React Native / Expo & Auto-Sync Listener
├── app.json                        # Konfigurasi metadata aplikasi Expo (com.broilercare.app)
├── package.json                    # Dependensi React Native, Expo, SQLite, Zustand
├── tsconfig.json                   # Konfigurasi TypeScript
├── .env.example                    # Contoh konfigurasi URL Supabase & Backend API
├── src/
│   ├── components/                 # Komponen UI (Header, Navbar, Modal, NotificationBanner)
│   ├── constants/theme.ts          # Palet warna Medical Royal Blue & tipografi Plus Jakarta Sans
│   ├── core/certainty-factor/      # Mesin inferensi murni Certainty Factor
│   │   ├── calculateCF.ts          # Kalkulasi CF single evidence & ranking penyakit
│   │   ├── combineCF.ts            # Kombinasi sekuensial CF Shortliffe (positif, negatif, campuran)
│   │   └── types.ts                # Definisi tipe data domain CF
│   ├── data/knowledgeBase.ts       # Basis pengetahuan lokal (13 penyakit, 35 gejala, 59 aturan)
│   ├── database/db.ts              # Operasi SQLite lokal, persistensi sesi login, & tabel sync_queue
│   ├── screens/                    # Layar Onboarding, Auth, Beranda, Diagnosa, Katalog, Riwayat, Profil
│   ├── store/diagnosisStore.ts     # Manajemen state Zustand & orkestrasi sinkronisasi cloud
│   └── utils/
│       ├── pdfService.ts           # Pembuatan & pembagian laporan diagnosis PDF
│       └── syncService.ts          # Layanan sinkronisasi dua arah dengan Next.js & Supabase REST API
├── tests/
│   ├── test_cf.js                  # Uji verifikasi matematis rumus Certainty Factor (Tetelo & CRD)
│   └── test_sync_api.js            # Uji integrasi & sinkronisasi API App <-> Backend <-> Supabase
├── scripts/                        # Script generator LaTeX, DOCX, PPTX, diagram, & seed Supabase
└── docs/
    ├── Laporan Lengkap BroilerCare.pdf      # Laporan Skripsi Lengkap (82 Halaman, LaTeX PDF)
    ├── Laporan Lengkap BroilerCare.docx     # Laporan Skripsi Lengkap (Format Word DOCX)
    ├── Presentasi Skripsi BroilerCare.pptx  # Slide Presentasi Sidang Skripsi (15 Slide, 16:9)
    ├── latex/                               # Source code LaTeX skripsi & tabel
    ├── diagrams/                            # Flowchart CF, Waterfall, DFD, ERD, Arsitektur
    └── screenshots_cropped/                 # Tampilan layar aplikasi mobile Expo
```

---

## 🚀 Cara Menjalankan Aplikasi Mobile & Integrasi Backend

### 1. Menjalankan Aplikasi Mobile (Expo)
```bash
npm install
npx expo start
```
- Tekan `w` untuk membuka di **Expo Web** (`http://localhost:8081`), atau pindai QR code dengan aplikasi **Expo Go** / jalankan di perangkat Android (`npx expo run:android`).

### 2. Menjalankan Backend & Panel Admin Next.js + Supabase
Repository backend terpisah berada di [https://github.com/jayabelajar/backendbroiler](https://github.com/jayabelajar/backendbroiler) (atau folder lokal `backend/`):
```bash
cd backend
npm install
npm run dev
```
- Panel Admin & REST API berjalan di **`http://localhost:3000`**.
- Endpoint sinkronisasi mobile: **`http://localhost:3000/api/v1/sync`**.
- Database Cloud Supabase: **`https://cmysyjubtdosxapychqc.supabase.co`**.

---

## 🧪 Pengujian & Verifikasi Sistem

Jalankan rangkaian pengujian otomatis dari terminal:
```bash
# 1. Uji verifikasi matematis algoritma Certainty Factor (Tetelo 80.8% & CRD 99.2%)
node tests/test_cf.js

# 2. Uji integrasi sinkronisasi API Mobile <-> Next.js Backend <-> Supabase Cloud
node tests/test_sync_api.js

# 3. Pemeriksaan tipe statis TypeScript
npx tsc --noEmit
```
