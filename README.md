# BroilerCare Mobile — Sistem Pakar Diagnosis Penyakit Ayam Broiler (React Native + Expo SQLite)

![Expo SDK](https://img.shields.io/badge/Expo_SDK-54.0-0284c7?style=for-the-badge&logo=expo)
![React Native](https://img.shields.io/badge/React_Native-0.81.5-61dafb?style=for-the-badge&logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-2563eb?style=for-the-badge&logo=typescript)
![SQLite](https://img.shields.io/badge/Expo_SQLite-Offline_First-059669?style=for-the-badge&logo=sqlite)
![Supabase Sync](https://img.shields.io/badge/Cloud_Sync-Next.js_%2B_Supabase-10b981?style=for-the-badge&logo=supabase)

**BroilerCare Mobile** adalah aplikasi sistem pakar (*expert system*) berbasis **React Native (Expo)** yang dirancang untuk membantu peternak ayam pedaging (*broiler*) dan petugas kesehatan hewan mendiagnosis **13 penyakit ayam broiler** berdasarkan **35 gejala klinis** dan **59 aturan pakar** menggunakan metode **Certainty Factor (CF)**.

Aplikasi ini menerapkan arsitektur **Offline-First** menggunakan **Expo SQLite** sehingga seluruh fitur diagnosis tetap dapat berjalan **100% tanpa internet di area kandang**, serta dilengkapi **Two-Way Cloud Synchronization** untuk menyinkronkan riwayat diagnosis, akun pengguna, dan pembaruan basis pengetahuan (gejala & bobot pakar CF) ke server **[BroilerCare Backend (`backendbroiler`)](https://github.com/jayabelajar/backendbroiler)** dan **Supabase PostgreSQL** ketika perangkat kembali terhubung ke internet.

---

## Daftar Isi
1. [Fitur Utama](#-fitur-utama)
2. [Metode Certainty Factor (CF) & Basis Pengetahuan](#-metode-certainty-factor-cf--basis-pengetahuan)
3. [Struktur Direktori Proyek](#-struktur-direktori-proyek)
4. [Prasyarat & Cara Instalasi](#-prasyarat--cara-instalasi)
5. [Konfigurasi Environment & Sinkronisasi Server](#-konfigurasi-environment--sinkronisasi-server)
6. [Cara Menjalankan Aplikasi](#-cara-menjalankan-aplikasi)
7. [Cara Build File APK Android](#-cara-build-file-apk-android)
8. [Pengujian (Automated Testing)](#-pengujian-automated-testing)
9. [Dokumen Skripsi & Presentasi](#-dokumen-skripsi--presentasi)

---

## Fitur Utama

1. **Onboarding & Manajemen Sesi Cerdas (`Remember Session`)**
   - Setiap kali aplikasi dijalankan ulang, pengguna akan diarahkan ke layar **Onboarding** terlebih dahulu, **kecuali** jika pengguna sebelumnya sudah login dan mengaktifkan opsi **"Simpan Sesi Login di Perangkat Ini"** yang disimpan secara persisten di tabel SQLite `app_metadata`.
2. **Alur Diagnosis Pakar 4 Langkah (4-Step Wizard)**
   - **Langkah 1 (Data Flok):** Input umur ayam broiler (1–60 hari) untuk analisis korelasi kerentanan fase pertumbuhan (*Brooding / Grower / Finisher*).
   - **Langkah 2 (Pilih Gejala Klinis):** Pencarian dan pemfilteran 35 gejala klinis (`G01`–`G40`) ke dalam 5 kategori anatomis (*Pernapasan, Pencernaan, Saraf & Gerak, Fisik & Jengger, Perilaku & Mortalitas*).
   - **Langkah 3 (Bobot Keyakinan Peternak / $CF_{user}$):** Pemilihan tingkat keyakinan pengamatan lapangan (*Ragu-ragu = 0.2, Cukup Yakin = 0.5, Yakin = 0.8, Sangat Yakin = 1.0*).
   - **Langkah 4 (Hasil & Rincian Matematis CF):** Peringkat hasil diagnosis, lencana tingkat risiko (*KRITIS, TINGGI, SEDANG*), peringatan wajib lapor zoonosis (khusus Flu Burung H5N1), rincian perhitungan matematis $CF(H,E)$ dan $CF_{combine}$, rekomendasi pencegahan & pengobatan, serta **Ekspor Laporan PDF Resmi**.
3. **Database Lokal SQLite & Antrean Sinkronisasi (`sync_queue`)**
   - Seluruh registrasi akun dan riwayat diagnosis disimpan secara lokal di SQLite dengan status `PENDING` atau `SYNCED`.
   - Saat koneksi internet tersedia, layanan `syncService.ts` otomatis mengirim antrean `sync_queue` ke server backend / Supabase dan menarik pembaruan data penyakit, gejala, serta bobot pakar CF terbaru dari Admin Panel.
4. **Katalog 13 Penyakit & 10 Kasus Uji Referensi**
   - Kamus lengkap 13 penyakit ayam broiler beserta nama Latin, penyebab, pencegahan, dan pengobatan.
   - Pintasan *1-Click Load* untuk menguji langsung 10 sampel kasus penelitian referensi.

---

## Metode Certainty Factor (CF) & Basis Pengetahuan

Basis pengetahuan merujuk pada penelitian pakar oleh **Agustin, Mulyani, & Sopandi (2024)** (*Jurnal Algoritma, Vol. 21, No. 2, hal. 332–342*):
- **13 Penyakit (`P01`–`P13`):** Berak Kapur (*Pullorum*), Kolera Ayam (*Fowl Cholera*), Flu Burung (*Avian Influenza* H5N1), Tetelo (*Newcastle Disease*), Tipus Ayam (*Fowl Typhoid*), Berak Darah (*Koksidiosis*), Gumboro (*IBD*), Salesma Ayam (*Infectious Coryza*), Batuk Ayam Menahun (*Infectious Bronchitis*), Busung Ayam (*Lymphoid Leukosis*), Batuk Darah (*ILT*), Marek's Disease, dan Ngorok (*CRD*).
- **35 Gejala Klinis Unik (`G01`–`G40`)** dan **59 Aturan Pakar (`R01-1`–`R13-5`)**.

### Rumus Inferensi Certainty Factor:
1. **Nilai CF Pakar per Aturan:**
   $$CF_{pakar} = MB - MD$$
2. **Nilai CF Gejala Tunggal (Premis Tunggal):**
   $$CF(H, E_i) = CF_{pakar, i} \times CF_{user, i}$$
3. **Kombinasi Sekuensial Dua Bukti Positif ($CF_1 > 0, CF_2 > 0$):**
   $$CF_{combine}(CF_1, CF_2) = CF_1 + CF_2 \times (1 - CF_1)$$
4. **Persentase Keyakinan Diagnosis:**
   $$\text{Persentase} = CF_{combine} \times 100\%$$

---

## Struktur Direktori Proyek

```text
app/
├── App.tsx                         # Entry point utama & root navigasi layar
├── app.json                        # Konfigurasi aplikasi Expo (nama, package ID, icon, plugin SQLite)
├── index.ts                        # Registrasi root komponen Expo
├── metro.config.js                 # Konfigurasi Metro Bundler (dukungan aset .wasm & .db SQLite)
├── package.json                    # Daftar dependensi & script npm
├── tsconfig.json                   # Konfigurasi TypeScript
├── .env.example                    # Template variabel environment (Backend API & Supabase)
├── assets/                         # Ikon aplikasi, splash screen, dan aset gambar
├── src/
│   ├── components/
│   │   └── BottomNav.tsx           # Navigasi bawah (Beranda, Diagnosis, Katalog, Riwayat, Profil)
│   ├── core/
│   │   └── certainty-factor/
│   │       ├── cfEngine.ts         # Mesin inferensi matematis Certainty Factor (CF)
│   │       └── types.ts            # Definisi tipe data Disease, Symptom, DiagnosticRule, DiagnosisResult
│   ├── data/
│   │   └── knowledgeBase.ts        # Basis pengetahuan default (13 penyakit, 35 gejala, 59 aturan CF)
│   ├── database/
│   │   └── db.ts                   # Modul SQLite (users, diagnosis_history, app_metadata, sync_queue)
│   ├── screens/
│   │   ├── OnboardingScreen.tsx    # Layar pengenalan aplikasi 3 slide
│   │   ├── AuthScreen.tsx          # Layar Login & Registrasi + toggle "Simpan Sesi Login"
│   │   ├── HomeScreen.tsx          # Dashboard utama, indikator status sinkronisasi, & 10 sampel uji
│   │   ├── SymptomPickerScreen.tsx # Wizard Langkah 1 & 2: Input umur flok & pemilihan gejala
│   │   ├── ConfidencePickerScreen.tsx # Wizard Langkah 3: Input bobot keyakinan CF user
│   │   ├── ResultScreen.tsx        # Wizard Langkah 4: Hasil diagnosis, rincian rumus CF, & ekspor PDF
│   │   ├── DiseaseCatalogScreen.tsx# Ensiklopedia 13 penyakit ayam broiler
│   │   ├── HistoryScreen.tsx       # Riwayat diagnosis SQLite, badge status Sync, & tombol Sync
│   │   └── ProfileScreen.tsx       # Profil peternak, konfigurasi URL Backend/Supabase, & Sinkronisasi
│   ├── store/
│   │   └── diagnosisStore.ts       # Global state management menggunakan Zustand
│   ├── theme/
│   │   └── colors.ts               # Palet warna & tipografi desain aplikasi
│   └── utils/
│       ├── syncService.ts          # Layanan sinkronisasi 2 arah (Offline Queue -> Next.js API & Supabase)
│       └── pdfReport.ts            # Generator laporan hasil diagnosis PDF resmi (expo-print)
├── tests/
│   ├── test_cf.js                  # Pengujian verifikasi matematis algoritma Certainty Factor
│   └── test_sync_api.js            # Pengujian integrasi basis pengetahuan, sinkronisasi API, & Supabase
├── scripts/
│   ├── generate_supabase_seed.py   # Generator schema.sql & seed.json untuk Supabase dari knowledgeBase.ts
│   ├── generate_pptx.py            # Generator slide presentasi sidang skripsi (.pptx)
│   ├── write_latex_thesis.py       # Generator naskah laporan skripsi LaTeX
│   └── finalize_docx.py            # Generator laporan skripsi format Microsoft Word (.docx)
└── docs/
    ├── Laporan Lengkap BroilerCare.pdf   # Naskah Skripsi Lengkap (82 Halaman, XeLaTeX PDF)
    ├── Laporan Lengkap BroilerCare.docx  # Naskah Skripsi Lengkap (Format Word DOCX)
    ├── Presentasi Skripsi BroilerCare.pptx # Slide Presentasi Sidang Skripsi (15 Slide)
    ├── CF_ALGORITHM.md             # Dokumentasi matematis algoritma Certainty Factor
    ├── DATA_DICTIONARY.md          # Kamus data lengkap penyakit, gejala, dan aturan CF
    └── VALIDATION.md               # Hasil validasi 10 kasus uji terhadap jurnal referensi
```

---

## Prasyarat & Cara Instalasi

### 1. Prasyarat Sistem
- **Node.js** versi `18.18+` atau `20.x LTS`
- **npm** versi `9+`
- **Git**
- Aplikasi **Expo Go** di smartphone Android/iOS, atau **Android Studio** (Android Emulator)

### 2. Clone Repositori & Instal Dependensi
```bash
git clone https://github.com/jayabelajar/broilercare.git
cd broilercare
npm install
```
*(Jika Anda membuka dari dalam workspace utama `d:\SKRIPSI\broilercare`, cukup jalankan `cd app && npm install`).*

---

## Konfigurasi Environment & Sinkronisasi Server

1. Salin file `.env.example` menjadi `.env`:
   ```bash
   cp .env.example .env
   ```
2. Sesuaikan nilai variabel di dalam `.env`:
   ```env
   # Endpoint Sinkronisasi Next.js Backend (repo: https://github.com/jayabelajar/backendbroiler)
   EXPO_PUBLIC_API_BASE_URL=http://localhost:3000/api/v1/sync

   # Konfigurasi Supabase Cloud
   EXPO_PUBLIC_SUPABASE_URL=https://cmysyjubtdosxapychqc.supabase.co
   EXPO_PUBLIC_SUPABASE_PUBLISHABLE_KEY=sb_publishable_7mbXpTI_TFXr7gFYzlVlkQ_xpYcSq2q
   ```
3. **Catatan Penting Koneksi Jaringan Mobile:**
   - **Web Browser (`npx expo start --web`):** Gunakan `http://localhost:3000/api/v1/sync`.
   - **Android Emulator:** Gunakan `http://10.0.2.2:3000/api/v1/sync` (karena `localhost` di dalam emulator mengarah ke perangkat virtual Android itu sendiri).
   - **Perangkat Fisik (HP Android/iOS):** Gunakan alamat IP LAN komputer server Anda (contoh: `http://192.168.1.15:3000/api/v1/sync`) atau URL deployment Vercel. Anda juga dapat mengubah URL ini kapan saja langsung dari menu **Profil $\rightarrow$ Konfigurasi Sinkronisasi Server** di dalam aplikasi tanpa perlu melakukan build ulang.

---

## Cara Menjalankan Aplikasi

```bash
# Menjalankan development server Expo (Metro Bundler)
npx expo start

# Menjalankan langsung di Android Emulator / perangkat Android yang terhubung via USB Debugging
npx expo start --android

# Menjalankan di Web Browser
npx expo start --web
```

### Akun Demo Default (Offline & Online)
Aplikasi sudah menyediakan akun demo bawaan di SQLite lokal sehingga Anda bisa langsung masuk atau mendaftar akun baru:
- **Username:** `peternak`
- **Password:** `broiler123`

---

## Cara Build File APK Android

### Opsi A — Menggunakan EAS Build (Cloud Build Expo)
```bash
npm install -g eas-cli
eas login
eas build -p android --profile preview
```

### Opsi B — Build Lokal Menggunakan Gradle (Android SDK)
```bash
npx expo prebuild --platform android
cd android
./gradlew assembleRelease
```
File APK hasil build akan tersedia di `android/app/build/outputs/apk/release/app-release.apk`.

---

## Pengujian (Automated Testing)

Proyek ini dilengkapi dengan skrip pengujian otomatis di folder `tests/` untuk memverifikasi keakuratan mesin Certainty Factor, keutuhan basis pengetahuan, kontrak sinkronisasi, serta konektivitas Supabase:

```bash
# 1. Uji akurasi perhitungan matematis Certainty Factor (Tetelo 80.8% & CRD 99.2%)
node tests/test_cf.js

# 2. Uji integrasi End-to-End (15 assertion: Seed, CF Engine, Supabase Cloud Health, & Kontrak Sync)
node tests/test_sync_api.js

# 3. Verifikasi tipe statis TypeScript
npx tsc --noEmit
```

Contoh output `node tests/test_sync_api.js`:
```text
==============================================================
  BROILERCARE END-TO-END INTEGRATION & SYNC TEST SUITE
==============================================================
1. Testing Backend Seed & Schema Integrity...
  [PASS] backend/data/seed.json exists
  [PASS] backend/supabase/schema.sql exists
  [PASS] Seed contains 13 diseases (found 13)
  [PASS] Seed contains 35 unique symptoms (found 35)
  [PASS] Seed contains 59 CF rules (found 59)
  [PASS] Seed contains default users (found 2)
  [PASS] All 59 diagnostic rules reference valid disease_id, symptom_id, and valid MB/MD ranges
2. Testing Certainty Factor (CF) Engine against Seed Rules...
  [PASS] Case 1 (Tetelo P04: G01=1.0, G17=1.0, G11=1.0) -> P04 Tetelo CF = 0.808 (80.8%)
  [PASS] Case 2 (CRD P13: G03,G07,G08,G09,G02 @ 0.8) -> Top rank P13 CRD with 99.2%
3. Testing Supabase Cloud Endpoint Connectivity...
  [PASS] Supabase Auth Health (https://cmysyjubtdosxapychqc.supabase.co/auth/v1/health) returned HTTP 200
  [PASS] Supabase REST API reachable & authenticated
4. Testing Mobile App <-> Backend Two-Way Sync Contract...
  [PASS] Mobile syncService.ts is configured with the target Supabase URL & publishable key
  [PASS] Mobile syncService.ts supports two-way /api/v1/sync and knowledgeBase updates
  [PASS] Mobile SQLite db.ts includes app_metadata (onboarding/session persistence) and sync_queue tables
  [PASS] Mobile diagnosisStore.ts starts at Onboarding unless remember_session is persisted
==============================================================
  TEST SUMMARY: 15 passed, 0 failed
==============================================================
```

---

## Dokumen Skripsi & Presentasi

Seluruh dokumen akademik yang berkaitan dengan proyek ini tersimpan rapi di direktori [`docs/`](./docs):
- **`docs/Laporan Lengkap BroilerCare.pdf`** — Laporan Skripsi Lengkap (82 halaman, disusun menggunakan XeLaTeX).
- **`docs/Laporan Lengkap BroilerCare.docx`** — Laporan Skripsi Lengkap dalam format Microsoft Word (`.docx`).
- **`docs/Presentasi Skripsi BroilerCare.pptx`** — Slide Presentasi Sidang Skripsi (15 slide profesional).

---

## Repositori Terkait
- **Backend & Web Admin Panel (Next.js + Supabase):** [`https://github.com/jayabelajar/backendbroiler`](https://github.com/jayabelajar/backendbroiler)
