r"""Generate professional 16:9 PowerPoint presentation (.pptx) for BroilerCare thesis defense."""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "report_assets"
DIAGRAMS = DOCS / "diagrams"
SCREENSHOTS = DOCS / "screenshots_cropped"
OUT_PPTX = DOCS / "Presentasi Skripsi BroilerCare.pptx"

# Brand Palette
NAVY = RGBColor(15, 23, 42)
BLUE = RGBColor(37, 99, 235)
BLUE_DARK = RGBColor(30, 64, 175)
BLUE_LIGHT = RGBColor(219, 234, 254)
BG_LIGHT = RGBColor(248, 250, 252)
WHITE = RGBColor(255, 255, 255)
SLATE = RGBColor(71, 85, 105)
BORDER = RGBColor(203, 213, 225)
GREEN = RGBColor(16, 185, 129)
GREEN_BG = RGBColor(236, 253, 245)
AMBER = RGBColor(245, 158, 11)
AMBER_BG = RGBColor(255, 251, 235)
RED = RGBColor(239, 68, 68)


def add_bg(slide, color=BG_LIGHT):
    rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    rect.fill.solid()
    rect.fill.fore_color.rgb = color
    rect.line.fill.background()
    return rect


def add_header(slide, section_tag: str, title: str, slide_num: int):
    # Top navy bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Accent blue stripe
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.02), Inches(13.333), Inches(0.05))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = BLUE
    stripe.line.fill.background()

    # Section tag & title
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.12), Inches(10.5), Inches(0.85))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = section_tag.upper()
    r0.font.name = "Segoe UI"
    r0.font.size = Pt(10)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(96, 165, 250)

    p1 = tf.add_paragraph()
    r1 = p1.add_run()
    r1.text = title
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(22)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    # Logo & slide number badge
    logo = ASSETS / "image1.png"
    if logo.exists():
        slide.shapes.add_picture(str(logo), Inches(12.25), Inches(0.16), height=Inches(0.72))

    # Footer
    ft = slide.shapes.add_textbox(Inches(0.6), Inches(7.08), Inches(12.1), Inches(0.35))
    ftf = ft.text_frame
    fp = ftf.paragraphs[0]
    fr = fp.add_run()
    fr.text = f"Sidang Skripsi D4 Teknik Informatika PSDKU Sidoarjo — Politeknik Negeri Jember   |   Mulyo Anjang Jaya Kusuma (E41241029)   |   Slide {slide_num}/15"
    fr.font.name = "Segoe UI"
    fr.font.size = Pt(9.5)
    fr.font.color.rgb = SLATE


def add_card(slide, x, y, w, h, title: str = "", bullets: list[str] | None = None,
             bg=WHITE, border_color=BORDER, title_color=NAVY, accent_top: RGBColor | None = None,
             font_size: int = 13):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    card.line.color.rgb = border_color
    card.line.width = Pt(1)

    if accent_top:
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.08))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = accent_top
        top_bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.16), Inches(w - 0.4), Inches(h - 0.28))
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    if title:
        p = tf.paragraphs[0]
        p.space_after = Pt(6)
        r = p.add_run()
        r.text = title
        r.font.name = "Segoe UI"
        r.font.size = Pt(font_size + 2)
        r.font.bold = True
        r.font.color.rgb = title_color
        first = False

    if bullets:
        for b in bullets:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.space_after = Pt(5)
            r = p.add_run()
            r.text = f"•  {b}" if not b.startswith(("1.", "2.", "3.", "4.", "5.", "6.", "7.", "CF", "→")) else b
            r.font.name = "Segoe UI"
            r.font.size = Pt(font_size)
            r.font.color.rgb = NAVY
    return card


def add_table_slide(slide, x, y, w, h, headers: list[str], rows: list[list[str]], col_widths: list[float] | None = None, font_size: int = 10):
    t_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    table = t_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            table.columns[i].width = Inches(cw)

    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = BLUE_DARK
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = h_text
        r.font.name = "Segoe UI"
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = WHITE

    for r_idx, row_data in enumerate(rows, 1):
        bg_row = WHITE if r_idx % 2 == 1 else RGBColor(241, 245, 249)
        for c_idx, val in enumerate(row_data):
            cell = table.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_row
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c_idx == 0 else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = str(val)
            r.font.name = "Segoe UI"
            r.font.size = Pt(font_size)
            r.font.color.rgb = NAVY
    return table


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==================== SLIDE 1: COVER ====================
    s1 = prs.slides.add_slide(blank)
    add_bg(s1, NAVY)

    # Decorative right panel
    panel = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.8), Inches(0), Inches(4.533), Inches(7.5))
    panel.fill.solid()
    panel.fill.fore_color.rgb = RGBColor(30, 41, 59)
    panel.line.fill.background()

    logo = ASSETS / "image1.png"
    if logo.exists():
        s1.shapes.add_picture(str(logo), Inches(0.8), Inches(0.65), height=Inches(1.15))

    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(7.7), Inches(4.8))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    r = p.add_run()
    r.text = "SIDANG SKRIPSI — SARJANA SAINS TERAPAN KOMPUTER (S.Tr.Kom.)"
    r.font.name = "Segoe UI"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(96, 165, 250)
    p.space_after = Pt(12)

    p = tf1.add_paragraph()
    r = p.add_run()
    r.text = "SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER MENGGUNAKAN METODE CERTAINTY FACTOR BERBASIS APLIKASI MOBILE"
    r.font.name = "Segoe UI"
    r.font.size = Pt(25)
    r.font.bold = True
    r.font.color.rgb = WHITE
    p.space_after = Pt(18)

    p = tf1.add_paragraph()
    r = p.add_run()
    r.text = "Disusun oleh:\nMulyo Anjang Jaya Kusuma  (NIM. E41241029)\n\nDosen Pembimbing:\nRani Purbaningtyas, S.Kom., M.T.\n\nProgram Studi D4 Teknik Informatika PSDKU Sidoarjo\nJurusan Teknologi Informasi — Politeknik Negeri Jember (2027)"
    r.font.name = "Segoe UI"
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(226, 232, 240)

    home_ss = SCREENSHOTS / "01-beranda-expo.png"
    if home_ss.exists():
        s1.shapes.add_picture(str(home_ss), Inches(9.35), Inches(0.75), height=Inches(6.0))

    # ==================== SLIDE 2: LATAR BELAKANG ====================
    s2 = prs.slides.add_slide(blank)
    add_bg(s2)
    add_header(s2, "BAB 1 • PENDAHULUAN", "Latar Belakang Masalah", 2)

    add_card(
        s2, 0.6, 1.35, 5.9, 2.65,
        "1. Kerentanan Tinggi pada Budidaya Ayam Broiler",
        [
            "Siklus panen singkat (28–35 hari) dengan kepadatan populasi tinggi membuat ayam broiler rentan terhadap stres lingkungan & infeksi patogen.",
            "Penyakit viral, bakterial, mikoplasma, dan protozoa dapat menyebar cepat ke seluruh kawanan (flok) dan memicu mortalitas tinggi.",
        ],
        accent_top=BLUE,
    )
    add_card(
        s2, 6.8, 1.35, 5.9, 2.65,
        "2. Kemiripan Gejala & Ketidakpastian Observasi",
        [
            "Banyak penyakit unggas memiliki gejala awal yang tumpang tindih (ngorok, sesak napas, nafsu makan turun, lesu, diare).",
            "Pengamatan peternak mengandung ketidakpastian mengenai intensitas gejala di lapangan, sementara akses langsung ke dokter hewan terbatas.",
        ],
        accent_top=AMBER,
    )
    add_card(
        s2, 0.6, 4.25, 5.9, 2.6,
        "3. Kendala Konektivitas di Lokasi Kandang",
        [
            "Kandang ayam broiler umumnya berlokasi di area pinggiran/pedesaan dengan sinyal internet tidak stabil.",
            "Sistem pakar berbasis web terdahulu sulit diakses saat kondisi darurat di kandang → dibutuhkan aplikasi mobile Offline-First (SQLite).",
        ],
        accent_top=RED,
    )
    add_card(
        s2, 6.8, 4.25, 5.9, 2.6,
        "4. Solusi: Aplikasi Sistem Pakar BroilerCare",
        [
            "Mengintegrasikan metode Certainty Factor (CF) Shortliffe & Buchanan dengan basis pengetahuan rujukan Agustin et al. (2024).",
            "Mendukung 13 penyakit, 35 gejala unik (hasil audit 40 kode gejala), 59 aturan relasi, korelasi umur flok, diagnosis banding, & ekspor PDF.",
        ],
        bg=GREEN_BG, border_color=GREEN, accent_top=GREEN,
    )

    # ==================== SLIDE 3: RUMUSAN, BATASAN, TUJUAN ====================
    s3 = prs.slides.add_slide(blank)
    add_bg(s3)
    add_header(s3, "BAB 1 • PENDAHULUAN", "Rumusan Masalah, Batasan, Tujuan & Manfaat", 3)

    add_card(
        s3, 0.6, 1.35, 4.0, 5.5,
        "Rumusan Masalah",
        [
            "Penerapan metode Certainty Factor untuk menangani ketidakpastian gejala klinis ayam broiler.",
            "Normalisasi 40 kode gejala sumber primer menjadi 35 gejala unik dalam 5 kategori klinis beserta bobot CFpakar & CFuser.",
            "Cakupan 13 penyakit ayam broiler beserta profil kerentanan umur flok & solusi penanganan.",
            "Implementasi aplikasi mobile React Native, TypeScript, Zustand, dan SQLite secara offline-first.",
        ],
        accent_top=BLUE, font_size=12,
    )
    add_card(
        s3, 4.8, 1.35, 3.8, 5.5,
        "Batasan Masalah",
        [
            "Objek diagnosis mencakup 13 penyakit & 35 gejala unik hasil audit basis pengetahuan.",
            "Menggunakan kombinasi sekuensial Certainty Factor (bukan machine learning / visi komputer).",
            "Berjalan 100% lokal di perangkat (offline-first) tanpa ketergantungan API/cloud eksternal.",
            "Berfungsi sebagai alat skrining awal (CDSS) dan tidak menggantikan diagnosis laboratorium dokter hewan.",
        ],
        accent_top=AMBER, font_size=12,
    )
    add_card(
        s3, 8.8, 1.35, 3.9, 5.5,
        "Tujuan & Manfaat",
        [
            "Tujuan: Membangun aplikasi mobile sistem pakar CF yang menyajikan diagnosis utama, diagnosis banding, rincian hitungan, korelasi umur flok, riwayat SQLite, dan laporan PDF.",
            "Manfaat Peternak: Deteksi dini penyakit langsung di kandang tanpa sinyal internet & panduan penanganan awal.",
            "Manfaat Akademis: Referensi arsitektur CF deterministik pada React Native + SQLite dengan audit provenance data.",
        ],
        accent_top=GREEN, font_size=12,
    )

    # ==================== SLIDE 4: LANDASAN TEORI & CF ====================
    s4 = prs.slides.add_slide(blank)
    add_bg(s4)
    add_header(s4, "BAB 2 • TINJAUAN PUSTAKA", "Metode Certainty Factor (Shortliffe & Buchanan)", 4)

    add_card(
        s4, 0.6, 1.35, 6.2, 5.5,
        "Formula Matematis Certainty Factor",
        [
            "1. Bobot Pakar Dasar:",
            "    CF(H, E) = MB(H, E) − MD(H, E)     ∈ [-1,0 s.d. 1,0]",
            "2. Bukti Gejala Tunggal (Single Evidence):",
            "    CF(H, Ei) = CFpakar(H, Ei) × CFuser(Ei)",
            "3. Kombinasi Sekuensial Dua Bukti Positif (CF1 > 0, CF2 > 0):",
            "    CFcombine(CF1, CF2) = CF1 + CF2 × (1 − CF1)",
            "4. Kombinasi Dua Bukti Negatif / Beda Tanda:",
            "    • Negatif: CF1 + CF2 × (1 + CF1)",
            "    • Beda Tanda: (CF1 + CF2) / (1 − min(|CF1|, |CF2|))",
            "5. Persentase Keyakinan Akhir:",
            "    Persentase CF = CFakhir × 100%",
        ],
        accent_top=BLUE, font_size=12,
    )

    add_card(
        s4, 7.0, 1.35, 5.7, 2.2,
        "Arsitektur Komponen Sistem Pakar BroilerCare",
        [
            "Knowledge Base: 13 penyakit, 35 gejala unik, 59 aturan relasi.",
            "Inference Engine: Forward chaining + Sequential CF Combination.",
            "Explanation Facility: Rincian langkah perhitungan & korelasi umur flok.",
        ],
        bg=BLUE_LIGHT, border_color=BLUE, font_size=12,
    )

    add_table_slide(
        s4, 7.0, 3.75, 5.7, 3.05,
        ["No", "Skala Pilihan Pengguna", "CFuser", "Interpretasi Observasi Kandang"],
        [
            ["1", "Ragu-ragu", "0,2", "Gejala samar / sesekali pada 1 ekor"],
            ["2", "Cukup Yakin", "0,5", "Gejala mulai tampak tapi belum konsisten"],
            ["3", "Yakin", "0,8", "Gejala jelas pada sejumlah ayam"],
            ["4", "Sangat Yakin", "1,0", "Gejala sangat jelas & khas pada flok"],
        ],
        col_widths=[0.5, 1.6, 0.8, 2.8],
        font_size=10,
    )

    # ==================== SLIDE 5: STATE OF THE ART ====================
    s5 = prs.slides.add_slide(blank)
    add_bg(s5)
    add_header(s5, "BAB 2 • TINJAUAN PUSTAKA", "Penelitian Terdahulu & State Of The Art", 5)

    add_table_slide(
        s5, 0.6, 1.35, 12.1, 5.45,
        ["No", "Peneliti & Tahun", "Metode / Platform", "Fokus Penelitian", "Kebaruan / Perbedaan pada BroilerCare"],
        [
            ["1", "Farida (2021)", "Certainty Factor", "Diagnosis penyakit unggas pedaging", "Aplikasi mobile offline-first, riwayat flok, & korelasi umur"],
            ["2", "Mulyani et al. (2023)", "CF, ESDLC (Web)", "Sistem pakar ayam pedaging berbasis web", "React Native + TypeScript + SQLite lokal & transparansi hitungan"],
            ["3", "Hidayat et al. (2023)", "CF (Web)", "Diagnosis penyakit ayam berbasis web", "Berjalan 100% tanpa internet di kandang & ekspor PDF"],
            ["4", "Permana & Rosyani (2023)", "CF (Web)", "Diagnosis penyakit ayam berdasarkan gejala", "Pengelompokan 5 kategori gejala klinis & 4 skala CFuser"],
            ["5", "Agustin et al. (2024) [Primer]", "CF, ADDIE", "13 penyakit, 40 gejala, 10 sampel (akurasi 80%)", "Audit normalisasi 35 gejala unik & 59 relasi berstatus provenance"],
            ["6", "Pellokila et al. (2024)", "Certainty Factor", "Diagnosis penyakit ayam & rekomendasi", "Identifikasi flok kandang, diagnosis banding, & panel uji jurnal"],
            ["7", "Kusuma (2027) — Penelitian Ini", "CF, Waterfall (Mobile)", "Sistem Pakar Ayam Broiler Mobile Offline-First", "React Native, Expo, SQLite, 13 penyakit, 35 gejala, 59 aturan, PDF"],
        ],
        col_widths=[0.6, 2.2, 2.0, 3.3, 4.0],
        font_size=10,
    )

    # ==================== SLIDE 6: METODOLOGI PENELITIAN ====================
    s6 = prs.slides.add_slide(blank)
    add_bg(s6)
    add_header(s6, "BAB 3 • METODOLOGI PENELITIAN", "Metode Waterfall & Flowchart Certainty Factor", 6)

    wf_img = DIAGRAMS / "model_waterfall.png"
    cf_img = DIAGRAMS / "flowchart_cf.png"
    if wf_img.exists():
        s6.shapes.add_picture(str(wf_img), Inches(0.6), Inches(1.4), width=Inches(6.8))
    add_card(
        s6, 0.6, 5.15, 6.8, 1.7,
        "Tempat, Waktu & Teknologi Pengembangan",
        [
            "Lokasi & Waktu: Politeknik Negeri Jember PSDKU Sidoarjo (Oktober 2026 – Januari 2027).",
            "Stack: React Native 0.88.1, Expo SDK 58, TypeScript 6.0, Zustand, expo-sqlite, expo-print.",
        ],
        accent_top=BLUE, font_size=11,
    )
    if cf_img.exists():
        s6.shapes.add_picture(str(cf_img), Inches(8.1), Inches(1.3), height=Inches(5.55))

    # ==================== SLIDE 7: BASIS PENGETAHUAN & AUDIT ====================
    s7 = prs.slides.add_slide(blank)
    add_bg(s7)
    add_header(s7, "BAB 4 • HASIL DAN PEMBAHASAN", "Basis Pengetahuan: 13 Penyakit, Audit 35 Gejala Unik & 59 Relasi", 7)

    add_table_slide(
        s7, 0.6, 1.35, 6.5, 5.45,
        ["Kode", "Nama Penyakit Ayam Broiler", "Patogen / Nama Ilmiah", "Risiko"],
        [
            ["P01", "Berak Kapur (Pullorum)", "Salmonella pullorum", "Tinggi"],
            ["P02", "Kolera Ayam (Fowl Cholera)", "Pasteurella multocida", "Kritis"],
            ["P03", "Flu Burung (Avian Influenza)", "HPAI H5N1", "Kritis"],
            ["P04", "Tetelo (Newcastle Disease)", "Avian Paramyxovirus 1", "Kritis"],
            ["P05", "Tipus Ayam (Fowl Typhoid)", "Salmonella gallinarum", "Tinggi"],
            ["P06", "Berak Darah (Koksidiosis)", "Eimeria tenella / necatrix", "Sedang"],
            ["P07", "Gumboro (IBD)", "Infectious Bursal Disease Virus", "Tinggi"],
            ["P08", "Salesma Ayam (Coryza)", "Avibacterium paragallinarum", "Sedang"],
            ["P09", "Batuk Ayam Menahun (IB)", "Infectious Bronchitis Virus", "Sedang"],
            ["P10", "Busung Ayam (Leukosis)", "Avian Leukosis Virus", "Sedang"],
            ["P11", "Batuk Darah (ILT)", "Gallid alphaherpesvirus 1", "Tinggi"],
            ["P12", "Mareks (Marek's Disease)", "Marek's Disease Virus", "Tinggi"],
            ["P13", "CRD (Ngorok Kronis)", "Mycoplasma gallisepticum", "Sedang"],
        ],
        col_widths=[0.7, 2.4, 2.4, 1.0],
        font_size=9,
    )

    add_card(
        s7, 7.35, 1.35, 5.35, 2.75,
        "Temuan Audit 40 Kode Gejala → 35 Gejala Unik",
        [
            "Ditemukan 5 pasang kode gejala duplikat pada Tabel 3 sumber primer:",
            "1. G06 & G13 : Bulu kusam",
            "2. G07 & G23 : Keluar cairan dari hidung",
            "3. G25 & G36 : Kaki pincang",
            "4. G29 & G37 : Pembengkakan daerah fasial & sekitar mata",
            "5. G31 & G34 : Batuk berdarah",
        ],
        accent_top=AMBER, font_size=11,
    )
    add_card(
        s7, 7.35, 4.3, 5.35, 2.5,
        "Klasifikasi 5 Kategori Klinis & 59 Relasi CF",
        [
            "35 gejala unik dikelompokkan ke 5 kategori: Pernapasan (7), Pencernaan (6), Saraf & Perilaku (5), Kepala & Fasial (8), Fisik & Performa (9).",
            "59 relasi aturan memetakan bobot MB, MD, dan CFpakar untuk seluruh 13 penyakit disertai status provenance (SOURCE_VERIFIED).",
        ],
        accent_top=GREEN, font_size=11,
    )

    # ==================== SLIDE 8: PERHITUNGAN MANUAL CF ====================
    s8 = prs.slides.add_slide(blank)
    add_bg(s8)
    add_header(s8, "BAB 4 • HASIL DAN PEMBAHASAN", "Verifikasi Perhitungan Manual Certainty Factor", 8)

    add_card(
        s8, 0.6, 1.35, 5.9, 5.45,
        "Kasus 1: Penyakit Tetelo / Newcastle Disease (P04)",
        [
            "Input 3 Gejala dengan Keyakinan Sangat Yakin (CFuser = 1,0):",
            "• G01 (Nafsu makan berkurang) : CFpakar = 0,2  →  CF1 = 0,2 × 1,0 = 0,2000",
            "• G17 (Lumpuh kaki/sayap)     : CFpakar = 0,6  →  CF2 = 0,6 × 1,0 = 0,6000",
            "• G11 (Kepala berputar)       : CFpakar = 0,4  →  CF3 = 0,4 × 1,0 = 0,4000",
            "Langkah Kombinasi Sekuensial:",
            "• Tahap 1 (CF1 & CF2):",
            "  CFcombine(1,2) = 0,2000 + 0,6000 × (1 − 0,2000) = 0,6800",
            "• Tahap 2 (CF12 & CF3):",
            "  CFcombine(1,2,3) = 0,6800 + 0,4000 × (1 − 0,6800) = 0,8080",
            "→ Hasil Akhir: CF = 0,8080 atau 80,8% (100% Sesuai Jurnal Hal. 340)",
        ],
        accent_top=BLUE, font_size=11,
    )

    add_card(
        s8, 6.8, 1.35, 5.9, 5.45,
        "Kasus 2: Penyakit CRD / Ngorok Kronis (P13 — 5 Gejala)",
        [
            "Input 5 Gejala Respiratori dengan Keyakinan Yakin (CFuser = 0,8):",
            "• G03 (0,90×0,8 = 0,72) | G07 (0,80×0,8 = 0,64) | G08 (0,75×0,8 = 0,60)",
            "• G09 (0,65×0,8 = 0,52) | G02 (0,75×0,8 = 0,60)",
            "Langkah Kombinasi Sekuensial:",
            "• CF12     = 0,7200 + 0,6400 × (1 − 0,7200) = 0,8992",
            "• CF123    = 0,8992 + 0,6000 × (1 − 0,8992) = 0,9597",
            "• CF1234   = 0,9597 + 0,5200 × (1 − 0,9597) = 0,9806",
            "• CF12345  = 0,9806 + 0,6000 × (1 − 0,9806) = 0,9923",
            "→ Hasil Akhir (CFuser = 0,8): CF = 0,9923 atau 99,2%",
            "→ Hasil Akhir (CFuser = 1,0): CF = 0,9994 atau 100% (Sesuai Sampel 1)",
        ],
        accent_top=GREEN, font_size=11,
    )

    # ==================== SLIDE 9: PERANCANGAN ARSITEKTUR & DFD ====================
    s9 = prs.slides.add_slide(blank)
    add_bg(s9)
    add_header(s9, "BAB 4 • PERANCANGAN SISTEM", "Arsitektur Offline-First & Data Flow Diagram (DFD)", 9)

    arch_img = DIAGRAMS / "arsitektur_offline_first.png"
    dfd0_img = DIAGRAMS / "dfd_context.png"
    dfd1_img = DIAGRAMS / "dfd_level_1.png"
    if arch_img.exists():
        s9.shapes.add_picture(str(arch_img), Inches(0.6), Inches(1.4), width=Inches(5.8))
    if dfd0_img.exists():
        s9.shapes.add_picture(str(dfd0_img), Inches(6.8), Inches(1.3), width=Inches(5.8))
    if dfd1_img.exists():
        s9.shapes.add_picture(str(dfd1_img), Inches(6.8), Inches(4.15), width=Inches(5.8))

    # ==================== SLIDE 10: ERD & SKEMA SQLITE ====================
    s10 = prs.slides.add_slide(blank)
    add_bg(s10)
    add_header(s10, "BAB 4 • PERANCANGAN BASIS DATA", "Entity Relationship Diagram (ERD) & Persistensi SQLite", 10)

    erd_img = DIAGRAMS / "erd_broilercare.png"
    if erd_img.exists():
        s10.shapes.add_picture(str(erd_img), Inches(0.6), Inches(1.35), width=Inches(7.7))

    add_card(
        s10, 8.55, 1.35, 4.15, 5.45,
        "Desain Penyimpanan Lokal",
        [
            "USERS: Menyimpan akun lokal peternak, nama peternakan, email, & avatar di SQLite.",
            "DIAGNOSIS_HISTORY: Mencatat hasil diagnosis utama, skor CF, nama kandang, umur ayam, populasi, & waktu konsultasi.",
            "NOTIFICATIONS: Menyimpan riwayat notifikasi hasil pemeriksaan.",
            "KNOWLEDGE BASE (DISEASES, SYMPTOMS, DIAGNOSTIC_RULES): Memuat 13 penyakit, 35 gejala unik, 59 aturan CF, & profil rentang umur flok.",
        ],
        accent_top=BLUE, font_size=11,
    )

    # ==================== SLIDE 11: IMPLEMENTASI ONBOARDING & AUTH ====================
    s11 = prs.slides.add_slide(blank)
    add_bg(s11)
    add_header(s11, "BAB 4 • IMPLEMENTASI ANTARMUKA", "Onboarding Edukasi, Login Lokal & Dashboard Beranda", 11)

    imgs_11 = [
        ("13-onboarding-1-expo.png", "1. Onboarding Sistem Pakar"),
        ("15-onboarding-3-expo.png", "2. Kapabilitas 100% Offline"),
        ("08-login-expo.png", "3. Login & Mode Tamu SQLite"),
        ("01-beranda-expo.png", "4. Dashboard Beranda"),
    ]
    for idx, (fn, cap) in enumerate(imgs_11):
        x_pos = 0.65 + idx * 3.08
        p_img = SCREENSHOTS / fn
        if p_img.exists():
            s11.shapes.add_picture(str(p_img), Inches(x_pos), Inches(1.35), width=Inches(2.75))
        tb = s11.shapes.add_textbox(Inches(x_pos), Inches(6.5), Inches(2.75), Inches(0.45))
        p = tb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = cap
        r.font.name = "Segoe UI"
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = NAVY

    # ==================== SLIDE 12: IMPLEMENTASI ALUR KONSULTASI 3 LANGKAH ====================
    s12 = prs.slides.add_slide(blank)
    add_bg(s12)
    add_header(s12, "BAB 4 • IMPLEMENTASI ANTARMUKA", "Alur Konsultasi 3 Langkah & Hasil Diagnosis Certainty Factor", 12)

    imgs_12 = [
        ("02-identifikasi-flok-expo.png", "Langkah 1: Identifikasi Flok"),
        ("03-pilih-gejala-expo.png", "Langkah 2: Pilih Gejala (≥2)"),
        ("04-skala-keyakinan-expo.png", "Langkah 3: Skala Keyakinan"),
        ("05-hasil-diagnosis-expo.png", "Hasil Diagnosis & Korelasi Umur"),
    ]
    for idx, (fn, cap) in enumerate(imgs_12):
        x_pos = 0.65 + idx * 3.08
        p_img = SCREENSHOTS / fn
        if p_img.exists():
            s12.shapes.add_picture(str(p_img), Inches(x_pos), Inches(1.35), width=Inches(2.75))
        tb = s12.shapes.add_textbox(Inches(x_pos), Inches(6.5), Inches(2.75), Inches(0.45))
        p = tb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = cap
        r.font.name = "Segoe UI"
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = NAVY

    # ==================== SLIDE 13: IMPLEMENTASI KATALOG, RIWAYAT, UJI JURNAL ====================
    s13 = prs.slides.add_slide(blank)
    add_bg(s13)
    add_header(s13, "BAB 4 • IMPLEMENTASI ANTARMUKA", "Katalog Penyakit, Detail Solusi, Riwayat SQLite & Panel Uji Jurnal", 13)

    imgs_13 = [
        ("10-katalog-penyakit-expo.png", "Katalog 13 Penyakit Broiler"),
        ("11-detail-penyakit-expo.png", "Modal Detail & Ekspor PDF"),
        ("12-riwayat-expo.png", "Riwayat Diagnosis SQLite"),
        ("16-uji-jurnal-expo.png", "Panel Simulasi 10 Kasus Jurnal"),
    ]
    for idx, (fn, cap) in enumerate(imgs_13):
        x_pos = 0.65 + idx * 3.08
        p_img = SCREENSHOTS / fn
        if p_img.exists():
            s13.shapes.add_picture(str(p_img), Inches(x_pos), Inches(1.35), width=Inches(2.75))
        tb = s13.shapes.add_textbox(Inches(x_pos), Inches(6.5), Inches(2.75), Inches(0.45))
        p = tb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = cap
        r.font.name = "Segoe UI"
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = NAVY

    # ==================== SLIDE 14: INTEGRASI & PENGUJIAN ====================
    s14 = prs.slides.add_slide(blank)
    add_bg(s14)
    add_header(s14, "BAB 4 • INTEGRASI DAN PENGUJIAN", "Hasil Pengujian Matematis, Black-Box & Evaluasi 10 Sampel", 14)

    # 4 metric cards at top
    metrics = [
        ("80,0%", "ACCURACY (8/10 Sampel)", BLUE),
        ("80,0%", "PRECISION (TP / TP+FP)", BLUE_DARK),
        ("100%", "RECALL (Sensitivitas)", GREEN),
        ("88,9%", "F1-SCORE (Harmonik)", AMBER),
    ]
    for idx, (val, lbl, col) in enumerate(metrics):
        add_card(s14, 0.6 + idx * 3.08, 1.35, 2.85, 1.35, val, [lbl], accent_top=col, title_color=col, font_size=11)

    add_table_slide(
        s14, 0.6, 2.9, 7.3, 3.9,
        ["No", "Sampel Kasus (Tabel 6 Jurnal)", "Hasil Sistem (CF)", "Diagnosis Pakar", "Status"],
        [
            ["1", "Ngorok, cairan hidung, bintik kuning, pucat, sesak", "CRD (100%)", "CRD", "Sesuai"],
            ["2", "Cairan mata/hidung, kotoran hijau, batuk darah, kusam", "Salesma Ayam (80%)", "Salesma Ayam", "Sesuai"],
            ["3", "Nafsu makan turun, cairan hidung, lemas, sesak, berputar", "Gumboro (54%)", "Gumboro", "Sesuai"],
            ["4", "Perut membesar, bulu kusam", "Tipus Ayam (36%)", "Tipus Ayam", "Sesuai"],
            ["5", "Nafsu makan turun, cairan hidung, lemas, sesak, bengkak", "Tetelo (48%)", "Tetelo", "Sesuai"],
            ["6", "Kotoran putih di anus, kotoran berdarah", "Berak Darah (80%)", "Berak Darah", "Sesuai"],
            ["7", "Kepala bengkak, mati mendadak", "Flu Burung (60%)", "Berak Kapur", "Tidak Sesuai"],
            ["8", "Mencret putih, paruh di dasar, lemas, bulu kusam", "Busung Ayam (64%)", "Gumboro", "Tidak Sesuai"],
            ["9", "Kotoran putih di anus, nafas sesak", "Berak Kapur (36%)", "Berak Kapur", "Sesuai"],
            ["10", "Bersin, mati mendadak, lendir mulut, paruh di lantai", "Batuk Darah (60%)", "Batuk Darah", "Sesuai"],
        ],
        col_widths=[0.45, 3.25, 1.3, 1.2, 1.1],
        font_size=8.5,
    )

    add_card(
        s14, 8.15, 2.9, 4.55, 3.9,
        "Ringkasan Verifikasi Sistem",
        [
            "Uji Matematis (tests/test_cf.js): Reproduksi kasus Tetelo = 0,8080 (80,8%) dan CRD = 99,2% → LULUS 100%.",
            "Static Type Check (npx tsc --noEmit): 0 error kompilasi TypeScript.",
            "Black-Box Testing: 14 skenario fungsional (Onboarding, Auth, Flok, Gejala, CF, Hasil, Katalog, Riwayat, PDF) → LULUS 100%.",
            "Mitigasi Diskrepansi Sampel 7 & 8: Fitur Diagnosis Banding & Korelasi Umur Flok tetap menampilkan penyakit kandidat kedua secara berdampingan.",
        ],
        accent_top=GREEN, font_size=10.5,
    )

    # ==================== SLIDE 15: KESIMPULAN & SARAN ====================
    s15 = prs.slides.add_slide(blank)
    add_bg(s15)
    add_header(s15, "BAB 5 • PENUTUP", "Kesimpulan dan Saran Pengembangan", 15)

    add_card(
        s15, 0.6, 1.35, 6.8, 5.45,
        "Kesimpulan Penelitian",
        [
            "1. Aplikasi mobile BroilerCare berhasil dibangun dengan metode Waterfall menggunakan React Native, Expo, TypeScript, Zustand, dan SQLite secara offline-first untuk penggunaan langsung di lokasi kandang tanpa sinyal internet.",
            "2. Audit basis pengetahuan berhasil menormalisasi 40 kode gejala sumber primer menjadi 35 indikator gejala unik dalam 5 kategori klinis, mencakup 13 penyakit ayam broiler dan 59 relasi aturan beserta profil fase umur flok.",
            "3. Mesin inferensi Certainty Factor berhasil mereproduksi perhitungan manual penyakit Tetelo sebesar 0,8080 (80,8%) dan penyakit CRD sebesar 99,2% secara presisi.",
            "4. Pengujian Black-Box pada 14 skenario utama berhasil 100%, dan evaluasi terhadap 10 sampel referensi menghasilkan Accuracy 80%, Precision 80%, Recall 100%, serta F1-Score 88,9%.",
        ],
        accent_top=BLUE, font_size=11.5,
    )

    add_card(
        s15, 7.65, 1.35, 5.05, 3.55,
        "Saran Pengembangan Lanjutan",
        [
            "1. Kalibrasi & validasi klinis matriks MB dan MD secara menyeluruh bersama dokter hewan spesialis unggas dengan sampel lapangan ≥ 100 kasus.",
            "2. Penambahan fitur sinkronisasi cloud opsional (tele-veterinary) saat perangkat kembali mendapatkan sinyal internet.",
            "3. Integrasi dokumentasi foto lesi klinis pada riwayat pemeriksaan kandang.",
        ],
        accent_top=AMBER, font_size=11.5,
    )

    add_card(
        s15, 7.65, 5.1, 5.05, 1.7,
        "Terima Kasih",
        [
            "Mohon Arahan, Masukan, dan Evaluasi dari Dewan Penguji.",
            "File APK Android & Laporan Lengkap Tersedia di Folder docs/.",
        ],
        bg=NAVY, border_color=BLUE, title_color=RGBColor(96, 165, 250), font_size=11.5,
    )
    # Fix text color inside dark thank-you card
    for shape in s15.shapes:
        if shape.has_text_frame and "Terima Kasih" in shape.text_frame.text:
            for p in shape.text_frame.paragraphs[1:]:
                for r in p.runs:
                    r.font.color.rgb = WHITE

    prs.save(OUT_PPTX)
    print(f"Saved presentation to {OUT_PPTX}")


if __name__ == "__main__":
    build_presentation()
