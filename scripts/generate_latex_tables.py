import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUT_DIR = DOCS / "latex"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def rows(name):
    with (DOCS / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def esc(value):
    value = str(value or "-")
    for old, new in [
        ("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"),
        ("$", r"\$"), ("#", r"\#"), ("_", r"\_"),
        ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]:
        value = value.replace(old, new)
    return value


def longtable(headers, aligns, data, caption, label, center_cols=None):
    center_cols = set(center_cols or [])
    cols = "|" + "|".join(aligns) + "|"
    lines = [
        r"{\small",
        r"\renewcommand{\arraystretch}{1.2}",
        r"\setlength{\tabcolsep}{4pt}",
        rf"\begin{{longtable}}{{{cols}}}",
        rf"\caption{{{caption}}}\label{{{label}}}\\",
        r"\hline " + " & ".join(rf"\multicolumn{{1}}{{|c|}}{{\textbf{{{esc(h)}}}}}" if i == 0 else rf"\multicolumn{{1}}{{c|}}{{\textbf{{{esc(h)}}}}}" for i, h in enumerate(headers)) + r" \\ \hline",
        r"\endfirsthead",
        r"\multicolumn{" + str(len(headers)) + r"}{c}{\textbf{\tablename\ \thetable} (Lanjutan)}\\[2pt]",
        r"\hline " + " & ".join(rf"\multicolumn{{1}}{{|c|}}{{\textbf{{{esc(h)}}}}}" if i == 0 else rf"\multicolumn{{1}}{{c|}}{{\textbf{{{esc(h)}}}}}" for i, h in enumerate(headers)) + r" \\ \hline",
        r"\endhead",
        r"\hline \multicolumn{" + str(len(headers)) + r"}{r}{\textit{Dilanjutkan pada halaman berikutnya}}\\",
        r"\endfoot",
        r"\hline",
        r"\endlastfoot",
    ]
    for row in data:
        formatted_cells = []
        for idx, v in enumerate(row):
            cell_txt = esc(v)
            if idx in center_cols:
                formatted_cells.append(rf"\centering\arraybackslash {cell_txt}")
            else:
                formatted_cells.append(cell_txt)
        lines.append(" & ".join(formatted_cells) + r" \\ \hline")
    lines.append(r"\end{longtable}")
    lines.append(r"}")
    return "\n".join(lines)


diseases = rows("penyakit.csv")
symptoms = rows("gejala.csv")
rules = rows("aturan_diagnosis.csv")
samples = rows("data_uji_10_sampel.csv")

# Parse src/data/knowledgeBase.ts for complete disease solutions and 59 rules
kb_text = (ROOT / "src" / "data" / "knowledgeBase.ts").read_text(encoding="utf-8")

disease_details = {}
for m in re.finditer(
    r"code:\s*'([^']+)',\s*name:\s*'([^']+)',\s*latinName:\s*'([^']+)',\s*riskLevel:\s*'([^']+)',\s*description:\s*'([^']+)',\s*causes:\s*'([^']+)',\s*prevention:\s*'([^']+)',\s*treatment:\s*'([^']+)'",
    kb_text,
):
    code, name, latin, risk, desc, causes, prev, treat = m.groups()
    disease_details[code] = {
        "code": code,
        "name": name,
        "latin": latin,
        "risk": risk,
        "desc": desc,
        "causes": causes,
        "prev": prev,
        "treat": treat,
    }

disease_data = []
for i, d in enumerate(diseases, 1):
    code = d["kode_penyakit"]
    det = disease_details.get(code, {})
    solusi = (
        f"{det.get('desc', '')} "
        f"Penanganan: {det.get('treat', '')} "
        f"Pencegahan: {det.get('prev', '')}"
    ).strip()
    disease_data.append((
        f"{i}.",
        code,
        f"{d['nama_penyakit_artikel']} ({d['nama_latin_artikel']})",
        solusi,
    ))

# Parse symptoms categories from knowledgeBase.ts
symptom_cat = {}
for m in re.finditer(
    r"code:\s*'([^']+)',\s*name:\s*'([^']+)',\s*category:\s*'([^']+)'",
    kb_text,
):
    c, n, cat = m.groups()
    symptom_cat[c] = cat

dup_cat_fallback = {
    "G13": "Fisik & Performa",
    "G23": "Pernapasan",
    "G34": "Pernapasan",
    "G36": "Fisik & Performa",
    "G37": "Kepala & Fasial",
}

symptom_data = []
for i, s in enumerate(symptoms, 1):
    code = s["kode_gejala"]
    cat = symptom_cat.get(code, dup_cat_fallback.get(code, "Umum"))
    note = s["catatan"] or "Valid sesuai transkripsi sumber primer"
    symptom_data.append((
        f"{i}.",
        code,
        s["nama_gejala_artikel"],
        cat,
        note,
    ))

rule_data = [
    (
        r["kode_aturan"],
        r["kode_penyakit"],
        r["kondisi_gejala_raw"],
        r["cf_aturan_artikel"],
        r["lokasi_sumber"],
    )
    for r in rules
]

# Parse 59 diagnostic rules from knowledgeBase.ts
kb_rules = []
for m in re.finditer(
    r"\{\s*id:\s*'([^']+)',\s*diseaseId:\s*'([^']+)',\s*symptomId:\s*'([^']+)',\s*mb:\s*([0-9.]+),\s*md:\s*([0-9.]+),\s*cfExpert:\s*([0-9.]+),\s*sourceReference:\s*'([^']+)',\s*validationStatus:\s*'([^']+)'\s*\}",
    kb_text,
):
    rid, did, sid, mb, md, cf, sref, vstat = m.groups()
    kb_rules.append((rid, did, sid, mb.replace(".", ","), md.replace(".", ","), cf.replace(".", ","), sref))

sample_data = [
    (
        f"{s['nomor_sampel']}.",
        s["gejala_raw_artikel"],
        s["hasil_cf_sistem_artikel"],
        s["hasil_pakar_artikel"],
        s["kesesuaian_artikel"],
    )
    for s in samples
]

parts = {
    "table_penyakit.tex": longtable(
        ["No", "Kode", "Penyakit (Nama Ilmiah)", "Deskripsi, Penanganan, dan Pencegahan"],
        ["p{0.6cm}", "p{1.0cm}", "p{3.3cm}", "p{7.1cm}"],
        disease_data,
        "Data Penyakit Ayam Broiler dan Solusi Penanganan",
        "tab:penyakit",
        center_cols=[0, 1],
    ),
    "table_gejala.tex": longtable(
        ["No", "Kode", "Gejala pada Sumber", "Kategori Klinis", "Catatan Audit Data"],
        ["p{0.6cm}", "p{1.0cm}", "p{4.0cm}", "p{2.5cm}", "p{3.7cm}"],
        symptom_data,
        "Daftar Gejala Penyakit Ayam Broiler dan Hasil Audit",
        "tab:gejala",
        center_cols=[0, 1],
    ),
    "table_aturan.tex": longtable(
        ["Aturan", "Penyakit", "Kondisi Gejala pada Artikel", "CF", "Sumber"],
        ["p{1.1cm}", "p{1.3cm}", "p{6.2cm}", "p{1.0cm}", "p{2.4cm}"],
        rule_data,
        "Aturan Diagnosis Eksplisit pada Sumber Primer",
        "tab:aturan",
        center_cols=[0, 1, 3],
    ),
    "table_relasi_kb.tex": longtable(
        ["Kode Relasi", "Penyakit", "Gejala", "MB", "MD", "CF Pakar", "Rujukan / Provenance"],
        ["p{1.6cm}", "p{1.3cm}", "p{1.2cm}", "p{1.0cm}", "p{1.0cm}", "p{1.4cm}", "p{3.4cm}"],
        kb_rules,
        "Relasi Gejala, Penyakit, dan Bobot Certainty Factor pada Basis Pengetahuan",
        "tab:relasi_kb",
        center_cols=[0, 1, 2, 3, 4, 5],
    ),
    "table_sampel.tex": longtable(
        ["No", "Gejala Teramati pada Sampel", "Hasil Sistem", "Hasil Pakar", "Kesesuaian"],
        ["p{0.6cm}", "p{5.2cm}", "p{2.3cm}", "p{2.1cm}", "p{1.8cm}"],
        sample_data,
        "Data Uji Sepuluh Sampel Kasus Ayam Broiler pada Penelitian Primer",
        "tab:sampel",
        center_cols=[0, 4],
    ),
}

for name, content in parts.items():
    (OUT_DIR / name).write_text(content, encoding="utf-8")
print("Generated LaTeX tables in", OUT_DIR)
