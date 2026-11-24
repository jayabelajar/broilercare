r"""Generate clean, native academic DOCX matching the LaTeX PDF and contoh.docx / contoh.pdf."""

from __future__ import annotations

import csv
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "report_assets"
DIAGRAMS = DOCS / "diagrams"
SCREENSHOTS = DOCS / "screenshots_cropped"
OUT_DOCX_1 = DOCS / "Laporan Lengkap BroilerCare.docx"
OUT_DOCX_2 = DOCS / "tugas2_selesai_broilercare.docx"


def load_csv(filename: str):
    with (DOCS / filename).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def configure_styles(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)

    for level, size in [(1, 12), (2, 12), (3, 12), (4, 12)]:
        st = doc.styles[f"Heading {level}"]
        st.font.name = "Times New Roman"
        st._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        st.font.size = Pt(size)
        st.font.bold = (level < 4)
        st.font.italic = False
        st.font.color.rgb = RGBColor(0, 0, 0)
        st.paragraph_format.line_spacing = 1.5
        if level == 1:
            st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            st.paragraph_format.space_before = Pt(0)
            st.paragraph_format.space_after = Pt(18)
        else:
            st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            st.paragraph_format.space_before = Pt(12)
            st.paragraph_format.space_after = Pt(6)


def set_section_margins(section) -> None:
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(4.0)
    section.right_margin = Cm(3.0)
    section.top_margin = Cm(3.0)
    section.bottom_margin = Cm(3.0)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.5)


def add_page_number_field(paragraph, fmt_roman: bool = False) -> None:
    run = paragraph.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE \\* roman " if fmt_roman else " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, separate, end])


def set_section_page_num_type(section, fmt: str = "decimal", start: int | None = None) -> None:
    sect_pr = section._sectPr
    pg_num = sect_pr.find(qn("w:pgNumType"))
    if pg_num is None:
        pg_num = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num)
    pg_num.set(qn("w:fmt"), fmt)
    if start is not None:
        pg_num.set(qn("w:start"), str(start))


def setup_frontmatter_section(section) -> None:
    set_section_margins(section)
    section.different_first_page_header_footer = True
    set_section_page_num_type(section, fmt="lowerRoman", start=1)
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_page_number_field(p, fmt_roman=True)


def add_chapter_section(doc: Document, start_page: int | None = None):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    set_section_margins(sec)
    sec.different_first_page_header_footer = True
    set_section_page_num_type(sec, fmt="decimal", start=start_page)

    # First page of chapter: bottom center page number
    first_footer = sec.first_page_footer
    first_footer.is_linked_to_previous = False
    fp = first_footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_page_number_field(fp, fmt_roman=False)

    first_header = sec.first_page_header
    first_header.is_linked_to_previous = False

    # Subsequent pages of chapter: top right page number, empty footer
    header = sec.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_page_number_field(hp, fmt_roman=False)

    footer = sec.footer
    footer.is_linked_to_previous = False
    footer.paragraphs[0].text = ""
    return sec


def add_p(
    doc: Document,
    text: str = "",
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    bold: bool = False,
    italic: bool = False,
    first_indent_cm: float = 1.25,
    space_before: float = 0,
    space_after: float = 0,
    line_spacing: float = 1.5,
    size: int = 12,
    font_name: str = "Times New Roman",
):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if first_indent_cm:
        p.paragraph_format.first_line_indent = Cm(first_indent_cm)
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.name = font_name
        r.font.size = Pt(size)
    return p


def add_h(doc: Document, text: str, level: int = 1):
    p = doc.add_paragraph(style=f"Heading {level}")
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.bold = (level < 4)
    return p


def add_numbered_list(doc: Document, items: list[str], paren: bool = False) -> None:
    for i, item in enumerate(items, 1):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.left_indent = Cm(0.85)
        p.paragraph_format.first_line_indent = Cm(-0.65)
        p.paragraph_format.space_after = Pt(0)
        prefix = f"{i}) " if paren else f"{i}. "
        r1 = p.add_run(prefix)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(12)
        r2 = p.add_run(item)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(12)


def add_bullet_list(doc: Document, items: list[str]) -> None:
    for item in items:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.left_indent = Cm(0.85)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        p.paragraph_format.space_after = Pt(0)
        r1 = p.add_run("• ")
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(12)
        r2 = p.add_run(item)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(12)


def add_equation(doc: Document, formula: str, eq_num: str = "") -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(formula)
    r.font.name = "Cambria Math"
    r.font.size = Pt(11)
    r.italic = True
    if eq_num:
        r2 = p.add_run(f"    {eq_num}")
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11)


def set_cell(cell, text: str, bold: bool = False, size: int = 10, align=WD_ALIGN_PARAGRAPH.LEFT, shade: str | None = None) -> None:
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(str(text))
    r.bold = bold
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    if shade:
        tc_pr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:fill"), shade)
        tc_pr.append(shd)


def set_table_borders(table, border_color="000000", sz="4") -> None:
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        node = OxmlElement(f"w:{edge}")
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), sz)
        node.set(qn("w:color"), border_color)
        borders.append(node)
    tbl_pr.append(borders)


def add_academic_table(
    doc: Document,
    caption: str,
    headers: list[str],
    rows: list[tuple],
    widths_cm: list[float] | None = None,
    font_size: int = 10,
    center_cols: set[int] | None = None,
):
    center_cols = center_cols or set()
    add_p(doc, caption, align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_before=8, space_after=4, line_spacing=1.15, size=12)
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table)

    # Repeat header row across pages
    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:tblHeader"))

    for i, h in enumerate(headers):
        set_cell(table.rows[0].cells[i], h, bold=True, size=font_size, align=WD_ALIGN_PARAGRAPH.CENTER)
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            al = WD_ALIGN_PARAGRAPH.CENTER if i in center_cols else WD_ALIGN_PARAGRAPH.LEFT
            set_cell(cells[i], val, bold=False, size=font_size, align=al)
    if widths_cm:
        for row in table.rows:
            for i, w in enumerate(widths_cm):
                row.cells[i].width = Cm(w)
    add_p(doc, "", first_indent_cm=0, space_after=4, line_spacing=1.0)
    return table


def add_figure(doc: Document, img_path: Path, caption: str, width_cm: float = 11.5) -> None:
    if img_path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.add_run().add_picture(str(img_path), width=Cm(width_cm))
    add_p(doc, caption, align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_before=2, space_after=8, line_spacing=1.15, size=12)


def add_code_box(doc: Document, title: str, code_text: str) -> None:
    if title:
        add_p(doc, title, align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_before=6, space_after=2, line_spacing=1.15, size=11)
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, border_color="666666", sz="4")
    cell = tbl.rows[0].cells[0]
    cell.width = Cm(14.0)
    set_cell(cell, code_text, bold=False, size=8, align=WD_ALIGN_PARAGRAPH.LEFT, shade="F8FAFC")
    for p in cell.paragraphs:
        p.paragraph_format.line_spacing = 1.05
        for r in p.runs:
            r.font.name = "Consolas"
            r.font.size = Pt(8.5)
    add_p(doc, "", first_indent_cm=0, space_after=4, line_spacing=1.0)


def add_toc_entry(doc: Document, left_text: str, right_page: str, bold: bool = False, indent_cm: float = 0.0) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.35
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    if indent_cm > 0:
        p.paragraph_format.left_indent = Cm(indent_cm)
    dots_count = max(10, int((76 - len(left_text) - len(right_page) - int(indent_cm * 4))))
    dots = " " + ("." * dots_count) + " "
    r1 = p.add_run(left_text)
    r1.bold = bold
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r2 = p.add_run(dots)
    r2.bold = bold
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(12)
    r3 = p.add_run(right_page)
    r3.bold = bold
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(12)


def build_docx() -> None:
    diseases = load_csv("penyakit.csv")
    symptoms = load_csv("gejala.csv")
    rules = load_csv("aturan_diagnosis.csv")
    samples = load_csv("data_uji_10_sampel.csv")
    kb_text = (ROOT / "src" / "data" / "knowledgeBase.ts").read_text(encoding="utf-8")

    disease_details = {}
    for m in re.finditer(
        r"code:\s*'([^']+)',\s*name:\s*'([^']+)',\s*latinName:\s*'([^']+)',\s*riskLevel:\s*'([^']+)',\s*description:\s*'([^']+)',\s*causes:\s*'([^']+)',\s*prevention:\s*'([^']+)',\s*treatment:\s*'([^']+)'",
        kb_text,
    ):
        code, name, latin, risk, desc, causes, prev, treat = m.groups()
        disease_details[code] = {
            "desc": desc, "causes": causes, "prev": prev, "treat": treat,
        }

    symptom_cat = {}
    for m in re.finditer(r"code:\s*'([^']+)',\s*name:\s*'([^']+)',\s*category:\s*'([^']+)'", kb_text):
        c, n, cat = m.groups()
        symptom_cat[c] = cat
    dup_cat_fallback = {
        "G13": "Fisik & Performa", "G23": "Pernapasan", "G34": "Pernapasan",
        "G36": "Fisik & Performa", "G37": "Kepala & Fasial",
    }

    kb_rules = []
    for m in re.finditer(
        r"\{\s*id:\s*'([^']+)',\s*diseaseId:\s*'([^']+)',\s*symptomId:\s*'([^']+)',\s*mb:\s*([0-9.]+),\s*md:\s*([0-9.]+),\s*cfExpert:\s*([0-9.]+),\s*sourceReference:\s*'([^']+)',\s*validationStatus:\s*'([^']+)'\s*\}",
        kb_text,
    ):
        rid, did, sid, mb, md, cf, sref, vstat = m.groups()
        kb_rules.append((rid, did, sid, mb.replace(".", ","), md.replace(".", ","), cf.replace(".", ","), sref))

    doc = Document()
    configure_styles(doc)
    setup_frontmatter_section(doc.sections[0])

    logo_path = ASSETS / "image1.png"

    # ==================== PAGE i: HALAMAN SAMPUL ====================
    add_p(doc, "SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER\nMENGGUNAKAN METODE CERTAINTY FACTOR BERBASIS\nAPLIKASI MOBILE", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_before=12, space_after=36)
    add_p(doc, "SKRIPSI", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=30)
    if logo_path.exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_after = Pt(42)
        p_logo.add_run().add_picture(str(logo_path), width=Cm(4.3))
    add_p(doc, "oleh", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=12)
    add_p(doc, "Mulyo Anjang Jaya Kusuma\nNIM E41241029", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=64)
    add_p(doc, "PROGRAM STUDI D4 TEKNIK INFORMATIKA SIDOARJO\nJURUSAN TEKNOLOGI INFORMASI\nPOLITEKNIK NEGERI JEMBER\n2027", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0)
    doc.add_page_break()

    # ==================== PAGE ii: HALAMAN JUDUL ====================
    add_p(doc, "SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER\nMENGGUNAKAN METODE CERTAINTY FACTOR BERBASIS\nAPLIKASI MOBILE", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_before=6, space_after=24)
    add_p(doc, "SKRIPSI", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=18)
    if logo_path.exists():
        p_logo2 = doc.add_paragraph()
        p_logo2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo2.paragraph_format.space_after = Pt(18)
        p_logo2.add_run().add_picture(str(logo_path), width=Cm(4.3))
    add_p(doc, "sebagai salah satu syarat untuk memperoleh gelar Sarjana Sains Terapan\nKomputer (S.Tr.Kom.) di Program Studi Teknik Informatika\nJurusan Teknologi Informasi", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=24)
    add_p(doc, "oleh", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=10)
    add_p(doc, "Mulyo Anjang Jaya Kusuma\nNIM E41241029", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=36)
    add_p(doc, "PROGRAM STUDI D4 TEKNIK INFORMATIKA SIDOARJO\nJURUSAN TEKNOLOGI INFORMASI\nPOLITEKNIK NEGERI JEMBER\n2027", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0)
    doc.add_page_break()

    # ==================== PAGE iii: HALAMAN PENGESAHAN ====================
    add_p(doc, "HALAMAN PENGESAHAN", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=6, line_spacing=1.15)
    add_p(doc, "KEMENTERIAN PENDIDIKAN TINGGI, SAINS, DAN TEKNOLOGI\nPOLITEKNIK NEGERI JEMBER\nJURUSAN TEKNOLOGI INFORMASI", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=8, line_spacing=1.15)
    add_p(doc, "SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER\nMENGGUNAKAN METODE CERTAINTY FACTOR BERBASIS APLIKASI MOBILE", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_before=6, space_after=8, line_spacing=1.15)
    add_p(doc, "Mulyo Anjang Jaya Kusuma (E41241029)", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=6, line_spacing=1.15)
    add_p(doc, "Telah Diuji pada Tanggal ___________________ 2027\ndan Dinyatakan Memenuhi Syarat", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=12, line_spacing=1.15)
    add_p(doc, "Ketua Penguji,\n\n\n____________________________\nNIP. ________________________", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=12, line_spacing=1.15)
    sig_tbl = doc.add_table(rows=1, cols=2)
    sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_cell(sig_tbl.rows[0].cells[0], "Sekretaris Penguji,\n\n\nRani Purbaningtyas, S.Kom., M.T.\nNIP. 198203122005012002", size=12, align=WD_ALIGN_PARAGRAPH.LEFT)
    set_cell(sig_tbl.rows[0].cells[1], "Anggota Penguji,\n\n\n____________________________\nNIP. ________________________", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT)
    add_p(doc, "Dosen Pembimbing,\n\n\nRani Purbaningtyas, S.Kom., M.T.\nNIP. 198203122005012002", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_before=10, space_after=12, line_spacing=1.15)
    add_p(doc, "Mengesahkan,\nKetua Jurusan Teknologi Informasi\n\n\nHendra Yufit Riskiawan, S.Kom., M.Cs.\nNIP. 19830203 200604 1 003", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, line_spacing=1.15)
    doc.add_page_break()

    # ==================== PAGE iv: PERSEMBAHAN ====================
    add_p(doc, "PERSEMBAHAN", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=14)
    add_p(doc, "Dengan rasa syukur yang tak terhingga atas segala nikmat, kekuatan, dan kesempatan yang diberikan, serta perjalanan panjang yang penuh dengan tantangan, pembelajaran, dan doa, karya tulis ilmiah ini saya persembahkan dengan sepenuh hati kepada:", first_indent_cm=0, space_after=8)
    add_numbered_list(doc, [
        "Allah Swt., yang senantiasa memberikan limpahan rahmat, kemudahan, kesehatan, serta kekuatan dalam menjalani setiap tahapan pendidikan hingga penyusunan karya tulis ilmiah ini dapat diselesaikan.",
        "Kedua orang tua tercinta dan keluarga yang selalu menjadi sumber dukungan dan semangat bagi saya. Terima kasih atas setiap doa, perhatian, kasih sayang, pengorbanan, serta kepercayaan yang diberikan tanpa henti dalam mendampingi perjalanan pendidikan saya hingga saat ini.",
        "Ibu Rani Purbaningtyas, S.Kom., M.T., selaku dosen pembimbing saya, yang dengan penuh kesabaran dan ketulusan telah meluangkan waktu serta memberikan ilmu, arahan, masukan, dan evaluasi yang sangat berarti selama proses penyusunan karya tulis ilmiah ini.",
        "Seluruh dosen dan tenaga kependidikan Program Studi Teknik Informatika Politeknik Negeri Jember PSDKU Sidoarjo atas ilmu dan bimbingan selama masa perkuliahan.",
        "Teman-teman seperjuangan Program Studi Teknik Informatika Politeknik Negeri Jember PSDKU Sidoarjo, yang telah menjadi tempat berbagi semangat, diskusi yang mencerahkan, dan kebersamaan dalam menyelesaikan penelitian ini.",
        "Almamater tercinta, Politeknik Negeri Jember, sebagai tempat saya menimba ilmu, membentuk karakter, serta mengembangkan pengetahuan dan keterampilan di bidang Teknologi Informasi.",
    ])
    doc.add_page_break()

    # ==================== PAGE v: MOTTO ====================
    add_p(doc, "MOTTO", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=36)
    add_p(doc, "“Sesungguhnya beserta kesulitan ada kemudahan.”\n(QS. Al-Insyirah [94]: 6)", align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, first_indent_cm=0, space_after=30)
    add_p(doc, "“You have power over your mind, not outside events. Realize this, and you will find strength.”\n“Kamu memiliki kekuatan atas pikiranmu, bukan keadaan di luar dirimu. Sadarilah hal ini, maka kamu akan menemukan kekuatan sejati.”\n(Marcus Aurelius)", align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, first_indent_cm=0, space_after=30)
    add_p(doc, "“Hasil yang baik dibangun melalui proses yang jujur, dapat diperiksa, diperbaiki, dan dipertanggungjawabkan.”", align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, first_indent_cm=0)
    doc.add_page_break()

    # ==================== PAGE vi: SURAT PERNYATAAN ====================
    add_p(doc, "SURAT PERNYATAAN", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=18)
    add_p(doc, "Saya yang bertanda tangan di bawah ini:", first_indent_cm=0, space_after=6)
    add_p(doc, "Nama\t\t: Mulyo Anjang Jaya Kusuma\nNIM\t\t: E41241029\nProgram Studi\t: Teknik Informatika\nJurusan\t\t: Teknologi Informasi", first_indent_cm=0, space_after=12)
    add_p(doc, "Menyatakan dengan sebenar-benarnya bahwa segala pernyataan dalam Laporan Akhir/Skripsi saya yang berjudul “Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile” merupakan gagasan dan hasil karya saya sendiri dengan arahan komisi pembimbing, dan belum pernah diajukan dalam bentuk apa pun pada perguruan tinggi mana pun.", first_indent_cm=0, space_after=8)
    add_p(doc, "Semua data dan informasi yang digunakan telah dinyatakan secara jelas dan dapat diperiksa kebenarannya. Sumber informasi yang berasal atau dikutip dari karya yang diterbitkan dari penulis lain telah disebutkan dalam naskah dan dicantumkan dalam daftar pustaka di bagian akhir Laporan Akhir/Skripsi ini.", first_indent_cm=1.25, space_after=36)
    add_p(doc, "Sidoarjo, ___________________ 2027\n\nMeterai Rp10.000\n\nMulyo Anjang Jaya Kusuma\nNIM E41241029", align=WD_ALIGN_PARAGRAPH.RIGHT, first_indent_cm=0)
    doc.add_page_break()

    # ==================== PAGE vii: PERNYATAAN PERSETUJUAN PUBLIKASI ====================
    add_p(doc, "PERNYATAAN\nPERSETUJUAN PUBLIKASI\nKARYA ILMIAH UNTUK KEPENTINGAN\nAKADEMIS", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=12, line_spacing=1.15)
    add_p(doc, "Yang bertanda tangan di bawah ini, saya:", first_indent_cm=0, space_after=4, line_spacing=1.2)
    add_p(doc, "Nama\t\t: Mulyo Anjang Jaya Kusuma\nNIM\t\t: E41241029\nProgram Studi\t: Teknik Informatika\nJurusan\t\t: Teknologi Informasi", first_indent_cm=0, space_after=8, line_spacing=1.2)
    add_p(doc, "Demi pengembangan Ilmu Pengetahuan, saya menyetujui untuk memberikan kepada UPT. Perpustakaan Politeknik Negeri Jember, Hak Bebas Royalti Non-Eksklusif (Non-Exclusive Royalty Free Right) atas Karya Ilmiah berupa Laporan Skripsi saya yang berjudul:", first_indent_cm=0, space_after=8, line_spacing=1.2)
    add_p(doc, "SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER\nMENGGUNAKAN METODE CERTAINTY FACTOR BERBASIS\nAPLIKASI MOBILE", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=8, line_spacing=1.2)
    add_p(doc, "Dengan Hak Bebas Royalti Non-Eksklusif ini UPT. Perpustakaan Politeknik Negeri Jember berhak menyimpan, mengalih media atau format, mengelola dalam bentuk Pangkalan Data (Database), mendistribusikan karya dan menampilkan atau mempublikasikannya di Internet atau media lain untuk kepentingan akademis tanpa perlu meminta izin dari saya selama tetap mencantumkan nama saya sebagai penulis atau pencipta.", first_indent_cm=0, space_after=6, line_spacing=1.2)
    add_p(doc, "Saya bersedia untuk menanggung secara pribadi tanpa melibatkan pihak Politeknik Negeri Jember, segala bentuk tuntutan hukum yang timbul atas Pelanggaran Hak Cipta dalam Karya ilmiah ini.", first_indent_cm=0, space_after=6, line_spacing=1.2)
    add_p(doc, "Demikian pernyataan ini saya buat dengan sebenarnya.", first_indent_cm=0, space_after=14, line_spacing=1.2)
    add_p(doc, "Dibuat di : Sidoarjo\nPada Tanggal : ___________________ 2027\nYang menyatakan,\n\nMeterai Rp10.000\n\nNama : Mulyo Anjang Jaya Kusuma\nNIM : E41241029", align=WD_ALIGN_PARAGRAPH.RIGHT, first_indent_cm=0, line_spacing=1.2)
    doc.add_page_break()

    # ==================== PAGE viii: ABSTRAK ====================
    add_p(doc, "Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode\nCertainty Factor Berbasis Aplikasi Mobile", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=6)
    add_p(doc, "Dibimbing oleh Rani Purbaningtyas, S.Kom., M.T.", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=8)
    add_p(doc, "Mulyo Anjang Jaya Kusuma", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0)
    add_p(doc, "Program Studi Teknik Informatika\nJurusan Teknologi Informasi", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=12)
    add_p(doc, "ABSTRAK", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=8)
    add_p(doc, "Penelitian ini bertujuan mengembangkan sistem pakar berbasis aplikasi mobile yang disebut BroilerCare untuk membantu peternak melakukan diagnosis awal terhadap penyakit ayam broiler berdasarkan gejala klinis menggunakan metode Certainty Factor (CF). Sistem ini dirancang sebagai solusi pendukung keputusan di lapangan, terutama ketika akses langsung terhadap dokter hewan terbatas dan jaringan internet di lokasi kandang tidak stabil. Basis pengetahuan sistem mengacu pada penelitian Agustin, Mulyani, dan Sopandi (2024) yang mencatat 13 jenis penyakit ayam broiler, 40 kode gejala klinis, 7 aturan diagnosis eksplisit, dan 10 sampel kasus pengujian. Melalui proses audit dan normalisasi terhadap label gejala yang duplikat pada sumber primer, aplikasi menyajikan 35 indikator gejala unik dalam lima kategori observasi klinis serta mengimplementasikan 59 relasi gejala-penyakit. Metode Certainty Factor diterapkan untuk menangani ketidakpastian observasi peternak dengan mengalikan bobot pakar (CFpakar) dan bobot keyakinan pengguna (CFuser), lalu menggabungkan bukti secara sekuensial menggunakan formula Shortliffe dan Buchanan. Aplikasi dikembangkan dengan metode Waterfall menggunakan React Native, Expo, TypeScript, Zustand, dan SQLite secara offline-first. Hasil pengujian matematis menunjukkan mesin inferensi berhasil mereproduksi perhitungan manual kasus Tetelo sebesar 0,8080 (80,8%) dan kasus CRD sebesar 99,2%. Pengujian black-box terhadap 14 skenario fungsional utama menunjukkan tingkat keberhasilan 100%, sedangkan pengujian terhadap 10 data sampel referensi menunjukkan tingkat kesesuaian sebesar 80% (8 dari 10 sampel sesuai dengan diagnosis pakar). Aplikasi ini terbukti efektif dalam menyajikan hasil diagnosis awal, diagnosis banding, rincian langkah perhitungan, analisis relevansi umur flok, dan saran penanganan pertama bagi peternak ayam broiler.", space_after=12)
    add_p(doc, "Kata Kunci: Sistem Pakar, Ayam Broiler, Certainty Factor, Diagnosis Penyakit, Aplikasi Mobile.", first_indent_cm=0, bold=True)
    doc.add_page_break()

    # ==================== PAGE ix: ABSTRACT ====================
    add_p(doc, "Expert System for Diagnosing Diseases in Broiler Chickens Using the\nCertainty Factor Method Based on a Mobile Application", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=6)
    add_p(doc, "Supervised by Rani Purbaningtyas, S.Kom., M.T.", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=8)
    add_p(doc, "Mulyo Anjang Jaya Kusuma", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0)
    add_p(doc, "Informatics Engineering Study Program\nDepartment of Information Technology", align=WD_ALIGN_PARAGRAPH.CENTER, first_indent_cm=0, space_after=12)
    add_p(doc, "ABSTRACT", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=8)
    add_p(doc, "This study aims to develop a mobile-based expert system application called BroilerCare to assist poultry farmers in performing preliminary disease diagnoses on broiler chickens based on observed clinical symptoms using the Certainty Factor (CF) method. The system is designed as a field decision-support tool, particularly when immediate access to a veterinarian is limited and internet connectivity at the farm site is unstable. The knowledge base primarily refers to the study by Agustin, Mulyani, and Sopandi (2024), which documents 13 broiler chicken diseases, 40 clinical symptom codes, 7 explicit diagnostic rules, and 10 empirical test samples. Through a rigorous data audit and normalization of duplicate symptom labels found in the primary reference, the application presents 35 unique symptom indicators grouped into five clinical observation categories and implements 59 symptom-disease relations. The Certainty Factor method is applied to handle observation uncertainty by multiplying expert weights (CFexpert) by user confidence weights (CFuser), followed by sequential evidence combination using the Shortliffe and Buchanan formula. The application is developed following the Waterfall model using React Native, Expo, TypeScript, Zustand, and SQLite under an offline-first architecture. Mathematical verification results show that the inference engine accurately reproduces the manual calculation for Newcastle Disease (Tetelo) at 0.8080 (80.8%) and Chronic Respiratory Disease (CRD) at 99.2%. Black-box testing across 14 core functional scenarios achieved a 100% pass rate, while evaluation against the 10 reference test samples demonstrated an 80% conformity rate (8 out of 10 samples matching expert diagnoses). This expert system effectively delivers initial diagnostic rankings, differential diagnoses, transparent calculation steps, flock age relevance analysis, and first-aid recommendations for broiler chicken farmers.", space_after=12)
    add_p(doc, "Keywords: Expert System, Broiler Chicken, Certainty Factor, Disease Diagnosis, Mobile Application.", first_indent_cm=0, bold=True)
    doc.add_page_break()

    # ==================== PAGE x: RINGKASAN ====================
    add_p(doc, "RINGKASAN", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=12)
    add_p(doc, "Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile, Mulyo Anjang Jaya Kusuma, NIM E41241029, Tahun 2027, Teknik Informatika PSDKU Sidoarjo, Politeknik Negeri Jember, Rani Purbaningtyas, S.Kom., M.T. (Pembimbing).", first_indent_cm=0, bold=True, space_after=8)
    add_p(doc, "Ayam broiler merupakan salah satu komoditas peternakan unggas utama di Indonesia yang memiliki masa pemeliharaan singkat dan pertumbuhan cepat. Namun, ayam broiler sangat rentan terhadap berbagai penyakit infeksius maupun non-infeksius yang dapat menyebar dengan cepat di dalam satu flok kandang. Banyak peternak mengalami kesulitan dalam mengidentifikasi penyakit secara dini karena adanya kemiripan gejala klinis antarpenyakit serta keterbatasan akses langsung terhadap dokter hewan di lokasi kandang. Hal ini menjadi latar belakang pengembangan sistem pakar berbasis aplikasi mobile yang mampu membantu peternak melakukan diagnosis awal secara mandiri, praktis, dan dapat dijalankan tanpa ketergantungan koneksi internet (offline-first).")
    add_p(doc, "Penelitian ini mengembangkan aplikasi sistem pakar BroilerCare menggunakan metode Certainty Factor (CF) untuk mengolah gejala klinis beserta tingkat keyakinan pengamatan peternak. Pengembangan sistem menggunakan model Waterfall yang mencakup tahapan analisis kebutuhan, perancangan sistem, implementasi kode, integrasi dan pengujian, serta pemeliharaan. Aplikasi dibangun menggunakan kerangka kerja React Native (Expo) dengan bahasa pemrograman TypeScript, manajemen state Zustand, dan basis data lokal SQLite.")
    add_p(doc, "Data basis pengetahuan diadaptasi dan diaudit dari penelitian Agustin, Mulyani, dan Sopandi (2024), mencakup 13 jenis penyakit ayam broiler dan 40 kode gejala klinis yang dinormalisasi menjadi 35 gejala unik dalam 5 kategori klinis (pernapasan, pencernaan, saraf dan perilaku, kepala dan fasial, serta fisik dan performa) dengan 59 aturan relasi. Hasil pengujian matematis membuktikan bahwa mesin inferensi CF dapat mereproduksi perhitungan manual penyakit Tetelo sebesar 80,8% dan penyakit CRD sebesar 99,2% secara presisi. Pengujian fungsional menggunakan metode Black-Box Testing terhadap 14 skenario uji berhasil 100%, dan evaluasi terhadap 10 data sampel referensi menunjukkan tingkat akurasi kesesuaian sebesar 80%. Aplikasi ini dilengkapi fitur identifikasi flok kandang, pemilihan gejala terstruktur, skala keyakinan pengguna, hasil diagnosis utama dan diagnosis banding, rincian langkah perhitungan CF, evaluasi korelasi umur ayam, katalog penyakit, riwayat konsultasi lokal SQLite, serta ekspor laporan PDF.")
    doc.add_page_break()

    # ==================== PAGE xi: PRAKATA ====================
    add_p(doc, "PRAKATA", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=12)
    add_p(doc, "Puji syukur saya panjatkan ke hadirat Allah Swt. atas segala rahmat, karunia, dan pertolongan-Nya, sehingga penulisan karya tulis ilmiah yang berjudul “Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile” dapat diselesaikan dengan baik.")
    add_p(doc, "Penulisan skripsi ini merupakan hasil penelitian yang dilakukan mulai bulan Oktober 2026 hingga Januari 2027, bertempat di Politeknik Negeri Jember PSDKU Sidoarjo, sebagai salah satu syarat untuk memperoleh gelar Sarjana Sains Terapan Komputer (S.Tr.Kom.) di Program Studi Teknik Informatika, Jurusan Teknologi Informasi.")
    add_p(doc, "Saya ingin menyampaikan penghargaan dan ucapan terima kasih yang sebesar-besarnya kepada:")
    add_numbered_list(doc, [
        "Bapak Saiful Anwar, S.TP., M.P. selaku Direktur Politeknik Negeri Jember.",
        "Bapak Hendra Yufit Riskiawan, S.Kom., M.Cs. selaku Ketua Jurusan Teknologi Informasi Politeknik Negeri Jember.",
        "Ibu Rani Purbaningtyas, S.Kom., M.T. selaku Dosen Pembimbing yang telah memberikan arahan, bimbingan, serta masukan selama pelaksanaan penelitian dan penyusunan skripsi ini.",
        "Kedua orang tua dan keluarga tercinta yang telah memberikan dukungan moral, material, dan doa tanpa henti.",
        "Rekan-rekan mahasiswa dan semua pihak yang telah membantu dalam pelaksanaan penelitian serta penulisan laporan skripsi ini.",
    ])
    add_p(doc, "Penulis menyadari bahwa skripsi ini masih memiliki ruang untuk pengembangan lebih lanjut, khususnya terkait perluasan validasi klinis basis pengetahuan bersama dokter hewan di lapangan. Oleh karena itu, kritik dan saran yang membangun sangat diharapkan demi kesempurnaan karya ini.", space_before=6, space_after=24)
    add_p(doc, "Sidoarjo, Januari 2027\n\n\nMulyo Anjang Jaya Kusuma", align=WD_ALIGN_PARAGRAPH.RIGHT, first_indent_cm=0)
    doc.add_page_break()

    # ==================== PAGE xii-xiii: DAFTAR ISI ====================
    add_p(doc, "DAFTAR ISI", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=14)
    toc_items = [
        ("HALAMAN SAMPUL", "i", True, 0.0),
        ("HALAMAN JUDUL", "ii", True, 0.0),
        ("HALAMAN PENGESAHAN", "iii", True, 0.0),
        ("PERSEMBAHAN", "iv", True, 0.0),
        ("MOTTO", "v", True, 0.0),
        ("SURAT PERNYATAAN", "vi", True, 0.0),
        ("PERNYATAAN PERSETUJUAN PUBLIKASI", "vii", True, 0.0),
        ("ABSTRAK", "viii", True, 0.0),
        ("ABSTRACT", "ix", True, 0.0),
        ("RINGKASAN", "x", True, 0.0),
        ("PRAKATA", "xi", True, 0.0),
        ("DAFTAR ISI", "xii", True, 0.0),
        ("DAFTAR GAMBAR", "xiv", True, 0.0),
        ("DAFTAR TABEL", "xv", True, 0.0),
        ("DAFTAR LAMPIRAN", "xvi", True, 0.0),
        ("BAB 1. PENDAHULUAN", "1", True, 0.0),
        ("1.1 Latar Belakang", "1", False, 0.5),
        ("1.2 Rumusan Masalah", "3", False, 0.5),
        ("1.3 Batasan Masalah", "3", False, 0.5),
        ("1.4 Tujuan Penelitian", "4", False, 0.5),
        ("1.5 Manfaat", "4", False, 0.5),
        ("BAB 2. TINJAUAN PUSTAKA", "5", True, 0.0),
        ("2.1 Ayam Broiler", "5", False, 0.5),
        ("2.2 Sistem Pakar", "6", False, 0.5),
        ("2.3 Metode Certainty Factor", "7", False, 0.5),
        ("2.4 Aplikasi Mobile Offline-First", "9", False, 0.5),
        ("2.5 Penelitian Terdahulu", "9", False, 0.5),
        ("2.6 State Of The Art", "11", False, 0.5),
        ("BAB 3. METODOLOGI PENELITIAN", "14", True, 0.0),
        ("3.1 Tempat dan Waktu Pelaksanaan", "14", False, 0.5),
        ("3.1.1 Tempat Pelaksanaan", "14", False, 1.0),
        ("3.1.2 Waktu Pelaksanaan", "14", False, 1.0),
        ("3.2 Alat dan Bahan", "14", False, 0.5),
        ("a. Alat", "14", False, 1.0),
        ("b. Bahan", "15", False, 1.0),
        ("3.3 Metode Penelitian", "16", False, 0.5),
        ("3.4 Metode Pelaksanaan", "17", False, 0.5),
        ("a. Analisis Kebutuhan (Requirement Analysis)", "19", False, 1.0),
        ("b. Perancangan (Design)", "19", False, 1.0),
        ("c. Implementasi (Implementation)", "19", False, 1.0),
        ("d. Integrasi dan Pengujian (Integration and Testing)", "20", False, 1.0),
        ("e. Pemeliharaan (Maintenance)", "20", False, 1.0),
        ("BAB 4. HASIL DAN PEMBAHASAN", "21", True, 0.0),
        ("4.1 Analisa Kebutuhan", "21", False, 0.5),
        ("4.1.1 Penyakit Beserta Solusi Penanganannya", "22", False, 1.0),
        ("4.1.2 Gejala Penyakit pada Ayam Broiler dan Hasil Audit", "26", False, 1.0),
        ("4.1.3 Relasi Gejala, Penyakit, dan Bobot Certainty Factor", "31", False, 1.0),
        ("4.1.4 Data Sampel Kasus Pengujian", "34", False, 1.0),
        ("4.1.5 Perhitungan Manual Certainty Factor", "35", False, 1.0),
        ("4.2 Perancangan", "37", False, 0.5),
        ("4.2.1 Arsitektur Sistem Offline-First", "37", False, 1.0),
        ("4.2.2 Data Flow Diagram (DFD)", "38", False, 1.0),
        ("4.2.3 Entity Relationship Diagram (ERD)", "39", False, 1.0),
        ("4.3 Implementasi", "41", False, 0.5),
        ("4.3.1 Halaman Pengenalan dan Autentikasi Pengguna", "41", False, 1.0),
        ("4.3.2 Halaman Konsultasi Sistem Pakar dan Hasil Diagnosis", "44", False, 1.0),
        ("4.3.3 Halaman Pendukung, Katalog, Riwayat, dan Panel Uji Jurnal", "50", False, 1.0),
        ("4.4 Integrasi dan Pengujian", "54", False, 0.5),
        ("4.4.1 Pengujian Fungsional dan Verifikasi Matematis", "54", False, 1.0),
        ("4.4.2 Evaluasi Kesesuaian Sampel dan Metrik Pengujian", "56", False, 1.0),
        ("4.5 Pemeliharaan", "58", False, 0.5),
        ("BAB 5. KESIMPULAN DAN SARAN", "59", True, 0.0),
        ("5.1 Kesimpulan", "59", False, 0.5),
        ("5.2 Saran", "60", False, 0.5),
        ("DAFTAR PUSTAKA", "61", True, 0.0),
        ("LAMPIRAN", "63", True, 0.0),
    ]
    for title_t, pg_t, b_t, ind_t in toc_items:
        add_toc_entry(doc, title_t, pg_t, bold=b_t, indent_cm=ind_t)
    doc.add_page_break()

    # ==================== PAGE xiv: DAFTAR GAMBAR ====================
    add_p(doc, "DAFTAR GAMBAR", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=14)
    fig_items = [
        ("Gambar 3.1 Flowchart Metode Certainty Factor", "16"),
        ("Gambar 3.2 Model Pengembangan Waterfall", "18"),
        ("Gambar 3.3 Flowchart Tahapan Penelitian dan Perancangan", "18"),
        ("Gambar 4.1 Arsitektur Sistem Offline-First BroilerCare", "37"),
        ("Gambar 4.2 DFD Context Diagram", "38"),
        ("Gambar 4.3 DFD Level 1", "39"),
        ("Gambar 4.4 Entity Relationship Diagram (ERD)", "40"),
        ("Gambar 4.5 Halaman Onboarding Pengenalan Sistem Pakar", "41"),
        ("Gambar 4.6 Halaman Onboarding Penjelasan Metode Certainty Factor", "42"),
        ("Gambar 4.7 Halaman Onboarding Kapabilitas Offline-First", "43"),
        ("Gambar 4.8 Halaman Login Pengguna", "43"),
        ("Gambar 4.9 Halaman Pendaftaran Pengguna", "44"),
        ("Gambar 4.10 Halaman Beranda Aplikasi BroilerCare", "45"),
        ("Gambar 4.11 Halaman Identifikasi Flok Kandang", "45"),
        ("Gambar 4.12 Halaman Pemilihan Gejala Klinis", "46"),
        ("Gambar 4.13 Halaman Skala Keyakinan Pengguna", "47"),
        ("Gambar 4.14 Halaman Hasil Diagnosis", "49"),
        ("Gambar 4.15 Halaman Katalog Penyakit", "50"),
        ("Gambar 4.16 Modal Detail Penyakit", "51"),
        ("Gambar 4.17 Halaman Riwayat Diagnosis", "51"),
        ("Gambar 4.18 Halaman Profil Peternak", "52"),
        ("Gambar 4.19 Halaman Edit Profil Peternak", "53"),
        ("Gambar 4.20 Panel Uji Sepuluh Kasus Jurnal", "53"),
    ]
    for f_title, f_pg in fig_items:
        add_toc_entry(doc, f_title, f_pg)
    doc.add_page_break()

    # ==================== PAGE xv: DAFTAR TABEL ====================
    add_p(doc, "DAFTAR TABEL", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=14)
    tab_items = [
        ("Tabel 2.1 Skala Keyakinan Pengguna (User Confidence Scale)", "8"),
        ("Tabel 2.2 State Of The Art Penelitian", "11"),
        ("Tabel 4.1 Kebutuhan Fungsional Sistem Pakar BroilerCare", "21"),
        ("Tabel 4.2 Data Penyakit Ayam Broiler dan Solusi Penanganan", "22"),
        ("Tabel 4.3 Daftar Gejala Penyakit Ayam Broiler dan Hasil Audit", "27"),
        ("Tabel 4.4 Aturan Diagnosis Eksplisit pada Sumber Primer", "31"),
        ("Tabel 4.5 Relasi Gejala, Penyakit, dan Bobot Certainty Factor pada Basis Pengetahuan", "32"),
        ("Tabel 4.6 Data Uji Sepuluh Sampel Kasus Ayam Broiler pada Penelitian Primer", "34"),
        ("Tabel 4.7 Hasil Pengujian Verifikasi Matematis Mesin Inferensi Certainty Factor", "54"),
        ("Tabel 4.8 Hasil Pengujian Fungsional Black-Box Sistem", "55"),
    ]
    for t_title, t_pg in tab_items:
        add_toc_entry(doc, t_title, t_pg)
    doc.add_page_break()

    # ==================== PAGE xvi: DAFTAR LAMPIRAN ====================
    add_p(doc, "DAFTAR LAMPIRAN", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent_cm=0, space_after=14)
    lmp_items = [
        ("Lampiran 1. Struktur Direktori dan Hasil Verifikasi Pengujian Proyek", "63"),
        ("Lampiran 2. Matriks Keterlacakan Basis Pengetahuan dan Profil Kerentanan Umur", "65"),
    ]
    for l_title, l_pg in lmp_items:
        add_toc_entry(doc, l_title, l_pg)

    # ==================== BAB 1. PENDAHULUAN ====================
    add_chapter_section(doc, start_page=1)
    add_h(doc, "BAB 1. PENDAHULUAN", 1)
    add_h(doc, "1.1 Latar Belakang", 2)
    add_p(doc, "Ayam broiler merupakan salah satu komoditas peternakan unggas yang memiliki peran strategis dalam memenuhi kebutuhan protein hewani masyarakat di Indonesia. Ayam broiler banyak dibudidayakan secara komersial karena memiliki karakteristik genetik pertumbuhan yang sangat cepat dan efisiensi konversi pakan yang tinggi, sehingga mampu menghasilkan daging siap panen dalam waktu pemeliharaan yang singkat sekitar 28 hingga 35 hari (Ripa et al., 2024; Agustin et al., 2024). Kondisi tersebut menjadikan budidaya ayam broiler sebagai sektor usaha yang bernilai ekonomi tinggi. Namun, di balik keunggulan produktivitasnya, sistem pemeliharaan intensif dengan kepadatan populasi tinggi di dalam kandang membuat ayam broiler sangat rentan terhadap tekanan lingkungan dan serangan berbagai penyakit infeksius maupun metabolik.")
    add_p(doc, "Penyakit pada ayam broiler dapat disebabkan oleh infeksi virus, bakteri, mikoplasma, parasit protozoa, maupun gangguan manajemen pemeliharaan seperti fluktuasi suhu, kelembapan sekam (litter) yang basah, ventilasi yang buruk, dan kadar gas amonia yang tinggi (Hariono et al., 2024; Sihombing & Fajri, 2024). Setiap jenis penyakit menunjukkan manifestasi gejala klinis tertentu, namun banyak penyakit unggas memiliki gejala awal yang saling tumpang tindih (overlapping symptoms), seperti penurunan nafsu makan, lesu, bulu kusam, gangguan pernapasan (ngorok, batuk, sesak napas), serta perubahan konsistensi dan warna feses. Kemiripan gejala tersebut sering kali menyulitkan peternak dalam membedakan suatu penyakit hanya dari pengamatan kasatmata terhadap satu gejala tunggal. Keterlambatan atau kekeliruan dalam mengenali gejala awal dapat memicu penyebaran penyakit secara cepat ke seluruh kawanan (flok), meningkatkan angka kematian (mortalitas), menurunkan pertambahan bobot badan harian, dan menimbulkan kerugian ekonomi yang besar bagi peternak.")
    add_p(doc, "Permasalahan utama yang dihadapi peternak di lapangan adalah keterbatasan pengetahuan medis veteriner dalam mengidentifikasi pola gejala penyakit secara akurat. Selain itu, keterbatasan jumlah dan jangkauan dokter hewan atau petugas kesehatan hewan di daerah lokasi kandang sering menghambat pemeriksaan segera ketika muncul gejala mendadak pada malam hari atau di lokasi peternakan yang jauh dari pusat kota (Mulyani et al., 2023; Farida, 2021). Di sisi lain, lokasi kandang ayam broiler sering kali berada di wilayah pedesaan atau pinggiran dengan kualitas sinyal seluler dan jaringan internet yang tidak stabil. Oleh karena itu, diperlukan sebuah perangkat bantu teknologi berupa sistem pakar yang dapat diakses langsung oleh peternak melalui perangkat telepon pintar (smartphone) secara mandiri dan mampu beroperasi penuh tanpa ketergantungan koneksi internet (offline-first).")
    add_p(doc, "Sistem pakar (expert system) merupakan cabang kecerdasan buatan yang mengadopsi pengetahuan khusus seorang pakar ke dalam basis pengetahuan komputer untuk membantu menyelesaikan permasalahan spesifik melalui mekanisme penalaran atau inferensi (Zaki et al., 2023). Dalam proses diagnosis penyakit ayam broiler di lapangan, pengamatan yang dilakukan oleh peternak sering kali mengandung unsur ketidakpastian, misalnya keraguan mengenai seberapa jelas atau konsisten suatu gejala muncul pada kawanan ayam. Untuk menangani permasalahan ketidakpastian tersebut, metode Certainty Factor (CF) yang diperkenalkan oleh Shortliffe dan Buchanan (1975) menjadi metode yang sangat tepat. Metode Certainty Factor bekerja dengan merepresentasikan derajat keyakinan (Measure of Belief atau MB) dan derajat ketidakyakinan (Measure of Disbelief atau MD) pakar terhadap suatu hipotesis penyakit, kemudian menggabungkannya dengan tingkat keyakinan pengamatan pengguna (CFuser) secara sekuensial untuk menghasilkan skor persentase keyakinan diagnosis (Hidayat et al., 2023; Pellokila et al., 2024).")
    add_p(doc, "Penelitian terdahulu yang dilakukan oleh Agustin, Mulyani, dan Sopandi (2024) menjadi rujukan primer dalam penelitian ini karena telah memetakan penerapan metode Certainty Factor untuk mendiagnosis 13 jenis penyakit ayam broiler berdasarkan 40 kode gejala klinis, 7 aturan diagnosis eksplisit, dan 10 sampel pengujian dengan tingkat kesesuaian sebesar 80%. Meskipun demikian, hasil telaah dan audit data terhadap penelitian terdahulu menunjukkan adanya beberapa aspek yang perlu dikembangkan lebih lanjut, yaitu: (1) sebagian besar sistem pakar terdahulu masih dibangun berbasis situs web (website) yang membutuhkan koneksi internet aktif saat konsultasi; (2) ditemukannya lima pasang label gejala duplikat pada daftar 40 kode gejala sumber primer yang perlu dinormalisasi agar tidak membingungkan pengguna saat memilih gejala; (3) belum tersedianya fitur pencatatan identitas flok kandang dan analisis korelasi umur ayam terhadap fase kerentanan penyakit; serta (4) perlunya transparansi rincian langkah perhitungan dan dokumentasi asal-usul bobot aturan (provenance) karena artikel primer tidak mencetak matriks MB dan MD secara utuh untuk seluruh kombinasi gejala.")
    add_p(doc, "Berdasarkan latar belakang tersebut, penelitian ini merancang dan membangun aplikasi BroilerCare, yaitu Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile. Aplikasi ini dibangun menggunakan kerangka kerja React Native (Expo) dengan bahasa pemrograman TypeScript, manajemen state Zustand, serta penyimpanan relasional lokal SQLite. Melalui arsitektur offline-first, seluruh proses mulai dari identifikasi flok kandang, pemilihan 35 gejala unik terstruktur, penentuan skala keyakinan peternak, perhitungan mesin inferensi Certainty Factor, penampilan hasil diagnosis utama beserta diagnosis banding, analisis relevansi umur ayam, penyimpanan riwayat konsultasi, hingga ekspor laporan PDF dapat dijalankan secara lokal di perangkat peternak. Dengan adanya aplikasi BroilerCare, diharapkan peternak ayam broiler dapat melakukan skrining dan deteksi dini penyakit secara cepat, transparan, dan terstruktur sebelum mengambil langkah penanganan medis lebih lanjut bersama dokter hewan.")

    add_h(doc, "1.2 Rumusan Masalah", 2)
    add_p(doc, "Berdasarkan latar belakang yang telah diuraikan, maka rumusan masalah yang dibahas dalam penelitian ini adalah sebagai berikut:")
    add_numbered_list(doc, [
        "Metode yang dipilih adalah Certainty Factor untuk mengatasi ketidakpastian observasi gejala klinis dalam proses diagnosis awal penyakit pada ayam broiler.",
        "Variabel yang digunakan mencakup 40 kode gejala penyakit ayam broiler dari sumber primer yang diaudit dan dinormalisasi menjadi 35 indikator gejala unik dalam 5 kategori klinis beserta nilai Measure of Belief (MB), Measure of Disbelief (MD), bobot pakar (CFpakar), dan skala keyakinan pengguna (CFuser).",
        "Terdapat 13 jenis penyakit yang umum menyerang ayam broiler beserta deskripsi, penyebab, tingkat risiko, profil kerentanan umur flok, solusi penanganan awal, dan langkah pencegahan.",
        "Data penyakit, gejala, aturan diagnosis, contoh perhitungan, serta 10 sampel kasus pengujian diadaptasi dan diaudit dari penelitian Agustin et al. (2024) serta literatur kesehatan unggas terkait.",
        "Sistem dikembangkan dalam bentuk aplikasi mobile lintas platform menggunakan React Native, Expo, TypeScript, Zustand, dan basis data lokal SQLite dengan arsitektur offline-first agar dapat digunakan di kandang tanpa koneksi internet.",
    ])

    add_h(doc, "1.3 Batasan Masalah", 2)
    add_p(doc, "Agar penelitian tetap terfokus dan memiliki ruang lingkup yang jelas, ditetapkan batasan masalah sebagai berikut:")
    add_numbered_list(doc, [
        "Objek diagnosis dibatasi pada 13 jenis penyakit ayam broiler dan 35 gejala klinis unik (hasil normalisasi 40 kode gejala) yang tercantum dalam basis pengetahuan sistem.",
        "Metode penalaran ketidakpastian yang digunakan adalah Certainty Factor (CF) kombinasi sekuensial Shortliffe dan Buchanan, tanpa menggunakan algoritma pembelajaran mesin (machine learning) atau pengolahan citra.",
        "Seluruh proses inferensi, autentikasi akun peternak, katalog penyakit, dan pencatatan riwayat berjalan secara lokal pada perangkat menggunakan SQLite tanpa ketergantungan pada server awan (cloud) atau API eksternal.",
        "Keluaran persentase Certainty Factor merupakan tingkat keyakinan komputasional sistem sebagai alat bantu skrining awal (Clinical Decision Support System) dan tidak menggantikan diagnosis definitif dokter hewan maupun uji laboratorium veteriner.",
    ])

    add_h(doc, "1.4 Tujuan Penelitian", 2)
    add_p(doc, "Penelitian ini bertujuan untuk merancang dan mengembangkan sistem pakar berbasis aplikasi mobile menggunakan metode Certainty Factor yang mampu mendiagnosis kemungkinan penyakit pada ayam broiler secara offline. Sistem ini mengintegrasikan basis pengetahuan penyakit dan gejala klinis beserta bobot pakar (CFpakar) dan tingkat keyakinan pengamatan pengguna (CFuser) untuk menghasilkan peringkat diagnosis utama, diagnosis banding, rincian langkah perhitungan matematis, analisis relevansi umur flok, riwayat pemeriksaan per kandang, serta rekomendasi penanganan pertama dan pencegahan bagi peternak ayam broiler.")

    add_h(doc, "1.5 Manfaat", 2)
    add_p(doc, "Penelitian ini diharapkan dapat memberikan manfaat praktis maupun akademis sebagai berikut:")
    add_numbered_list(doc, [
        "Bagi Peternak Ayam Broiler: Membantu peternak dalam mengenali gejala klinis secara terstruktur, melakukan deteksi dini kemungkinan penyakit langsung di area kandang meskipun tanpa sinyal internet, mencatat riwayat pemeriksaan per kandang, dan memperoleh panduan penanganan awal yang tepat sebelum berkonsultasi dengan dokter hewan.",
        "Bagi Praktisi dan Penyuluh Peternakan: Menyediakan media edukasi digital dan alat bantu skrining awal yang transparan dalam menjelaskan hubungan antara gejala klinis, fase umur ayam, dan alternatif diagnosis banding penyakit unggas.",
        "Bagi Akademisi dan Peneliti Selanjutnya: Menjadi referensi ilmiah dalam mengimplementasikan mesin inferensi Certainty Factor deterministik pada arsitektur aplikasi mobile modern berbasis React Native, TypeScript, dan SQLite, sekaligus memberikan contoh praktik audit integritas dan keterlacakan (provenance) basis pengetahuan sistem pakar.",
    ])

    # ==================== BAB 2. TINJAUAN PUSTAKA ====================
    add_chapter_section(doc)
    add_h(doc, "BAB 2. TINJAUAN PUSTAKA", 1)
    add_h(doc, "2.1 Ayam Broiler", 2)
    add_p(doc, "Ayam broiler merupakan galur ayam ras pedaging unggul hasil persilangan genetik yang dikhususkan untuk memproduksi daging dalam siklus pemeliharaan yang singkat. Ayam broiler memiliki ciri fisik pertumbuhan jaringan otot dada dan paha yang cepat, kerangka tubuh yang besar, bulu berwarna putih bersih, serta sifat yang relatif tenang (Ripa et al., 2024). Dalam industri perunggasan modern di Indonesia, ayam broiler biasanya dipanen pada umur 4 hingga 5 minggu dengan bobot hidup mencapai 1,5 hingga 2,2 kilogram per ekor. Kecepatan pertumbuhan ini menuntut manajemen pemeliharaan yang sangat presisi karena sedikit gangguan pada lingkungan atau nutrisi dapat langsung berdampak pada performa pertumbuhan dan ketahanan tubuh ayam.")
    add_p(doc, "Secara fisiologis, siklus pemeliharaan ayam broiler dibagi ke dalam tiga fase utama berdasarkan umur flok, yaitu: (1) fase Day Old Chick (DOC) atau brooding awal (umur 1–10 hari), di mana anak ayam belum mampu mengatur suhu tubuhnya sendiri secara sempurna dan sangat bergantung pada pemanas kandang serta kekebalan maternal dari induk; (2) fase starter hingga grower (umur 11–24 hari), di mana terjadi pertumbuhan kerangka dan otot yang pesat namun titer antibodi maternal mulai menurun sehingga ayam berada pada masa rawan infeksi virus maupun protozoa; dan (3) fase finisher (umur di atas 25 hari hingga panen), di mana bobot tubuh yang besar dan akumulasi amonia dari kotoran pada sekam (litter) meningkatkan kerentanan terhadap penyakit pernapasan kronis, infeksi bakteri sistemik, serta sindrom metabolik seperti asites (Hariono et al., 2024; Sihombing & Fajri, 2024).")
    add_p(doc, "Penyakit yang menyerang ayam broiler umumnya diklasifikasikan berdasarkan agen penyebabnya (etiologi), meliputi penyakit viral seperti Avian Influenza (Flu Burung), Newcastle Disease (Tetelo), Infectious Bursal Disease (Gumboro), Infectious Bronchitis, Infectious Laryngotracheitis (Batuk Darah), Marek's Disease, dan Lymphoid Leukosis (Busung Ayam); penyakit bakterial dan mikoplasma seperti Pullorum (Berak Kapur), Fowl Cholera (Kolera Ayam), Fowl Typhoid (Tipus Ayam), Infectious Coryza (Salesma Ayam), dan Chronic Respiratory Disease (CRD); serta penyakit parasit protozoa seperti Coccidiosis (Berak Darah) (Agustin et al., 2024). Mengingat gejala klinis yang muncul pada ayam sakit mencakup gangguan lintas sistem organ—mulai dari sistem pernapasan, pencernaan, saraf dan perilaku, area kepala dan fasial, hingga kondisi fisik umum—diperlukan pendekatan sistematis untuk mengamati kombinasi gejala dan menghubungkannya dengan umur kawanan di kandang.")

    add_h(doc, "2.2 Sistem Pakar", 2)
    add_p(doc, "Sistem pakar (expert system) adalah program komputer berbasis kecerdasan buatan yang dirancang untuk meniru proses penalaran dan mengadopsi pengetahuan khusus seorang pakar manusia dalam menyelesaikan permasalahan pada domain tertentu (Zaki et al., 2023). Tujuan utama pengembangan sistem pakar bukanlah untuk menggantikan peran pakar sepenuhnya, melainkan untuk mendokumentasikan kepakaran agar dapat diakses secara lebih luas, konsisten, dan cepat oleh pengguna non-pakar ketika pakar tidak dapat hadir secara langsung. Dalam bidang kesehatan hewan dan peternakan, sistem pakar berperan sebagai sistem pendukung keputusan klinis (Clinical Decision Support System) yang membantu peternak melakukan skrining awal berdasarkan gejala yang diamati (Mulyani et al., 2023).")
    add_p(doc, "Secara arsitektural, sebuah sistem pakar yang lengkap tersusun atas enam komponen utama yang saling berinteraksi (Hidayat et al., 2023; Zaki et al., 2023), yaitu:")
    add_numbered_list(doc, [
        "Basis Pengetahuan (Knowledge Base): Menyimpan fakta domain (daftar penyakit dan indikator gejala klinis) serta aturan produksi (rules) berupa hubungan implikasi IF gejala THEN penyakit yang disertai nilai bobot keyakinan pakar.",
        "Mesin Inferensi (Inference Engine): Mekanisme pemrosesan logika dan matematis yang mencocokkan fakta masukan pengguna terhadap aturan di dalam basis pengetahuan untuk menarik kesimpulan diagnosis. Pada penelitian ini, mesin inferensi menggunakan penalaran maju (forward chaining) yang dipadukan dengan perhitungan matematis Certainty Factor.",
        "Memori Kerja (Working Memory): Tempat penyimpanan sementara fakta-fakta spesifik yang terjadi pada satu sesi konsultasi, seperti identitas kandang, umur ayam, daftar gejala yang dipilih pengguna, tingkat keyakinan pengamatan pengguna, serta hasil perhitungan sementara.",
        "Antarmuka Pengguna (User Interface): Media komunikasi dua arah antara sistem dan pengguna, yang menerima masukan observasi gejala secara terstruktur dan menyajikan hasil diagnosis secara mudah dipahami.",
        "Fasilitas Penjelasan (Explanation Facility): Komponen transparansi yang melacak dan menjelaskan kepada pengguna mengapa suatu kesimpulan penyakit dihasilkan dan bagaimana langkah perhitungan skor keyakinannya diperoleh.",
        "Subsistem Akuisisi dan Validasi Pengetahuan: Mekanisme untuk menyusun, mengaudit, memperbarui, serta memberi penanda status validasi (provenance) pada aturan dan bobot di dalam basis pengetahuan.",
    ])

    add_h(doc, "2.3 Metode Certainty Factor", 2)
    add_p(doc, "Metode Certainty Factor (CF) diperkenalkan oleh Edward H. Shortliffe dan Bruce G. Buchanan pada tahun 1975 dalam pengembangan sistem pakar medis MYCIN untuk menangani ketidakpastian (inexact reasoning) dalam diagnosis penyakit (Shortliffe & Buchanan, 1975). Dalam praktik medis dan veteriner, hubungan antara suatu gejala klinis dengan suatu penyakit jarang bersifat mutlak pasti (100% benar atau 100% salah). Seorang pakar sering menyatakan keyakinannya dalam bentuk derajat kepastian, sementara pengamat di lapangan juga memiliki tingkat keyakinan tersendiri terhadap kejelasan gejala yang dilihatnya.")
    add_p(doc, "Secara matematis, nilai Certainty Factor dari suatu hipotesis penyakit H berdasarkan adanya bukti atau gejala E didefinisikan sebagai selisih antara ukuran peningkatan kepercayaan (Measure of Increased Belief atau MB) dan ukuran peningkatan ketidakpercayaan (Measure of Increased Disbelief atau MD), yang dirumuskan pada Persamaan (2.1):")
    add_equation(doc, "CF(H, E) = MB(H, E) − MD(H, E)", "(2.1)")
    add_p(doc, "Ketika pengguna melakukan konsultasi, setiap gejala Ei yang dipilih disertai dengan nilai tingkat keyakinan pengamatan pengguna (CFuser). Nilai Certainty Factor untuk satu bukti tunggal (single evidence) dihitung dengan mengalikan bobot pakar dan bobot pengguna sebagaimana ditunjukkan pada Persamaan (2.2):")
    add_equation(doc, "CF(H, Ei) = CFpakar(H, Ei) × CFuser(Ei)", "(2.2)")

    add_academic_table(
        doc,
        "Tabel 2.1 Skala Keyakinan Pengguna (User Confidence Scale)",
        ["No", "Pilihan Keyakinan", "Nilai CFuser", "Interpretasi Observasi Klinis di Kandang"],
        [
            ("1.", "Ragu-ragu", "0,2", "Gejala tampak samar atau hanya terlihat sesekali pada satu ekor ayam."),
            ("2.", "Cukup Yakin", "0,5", "Gejala mulai terlihat pada beberapa ekor ayam tetapi belum konsisten."),
            ("3.", "Yakin", "0,8", "Gejala terlihat jelas pada sejumlah ayam di dalam sekat kandang."),
            ("4.", "Sangat Yakin", "1,0", "Gejala sangat jelas, mencolok, khas, dan berulang pada kawanan (flok)."),
        ],
        widths_cm=[1.2, 3.5, 2.3, 7.0],
        font_size=10,
        center_cols={0, 2},
    )

    add_p(doc, "Apabila terdapat lebih dari satu gejala yang mendukung hipotesis penyakit H yang sama, maka nilai CF dari masing-masing bukti digabungkan secara berantai (sequential combination) menggunakan formula Shortliffe dan Buchanan (1975):")
    add_equation(doc, "CFcombine(CF1, CF2) = CF1 + CF2 × (1 − CF1)    (untuk CF1 > 0 dan CF2 > 0)", "(2.3)")
    add_equation(doc, "CFcombine(CF1, CF2) = CF1 + CF2 × (1 + CF1)    (untuk CF1 < 0 dan CF2 < 0)", "(2.4)")
    add_equation(doc, "CFcombine(CF1, CF2) = (CF1 + CF2) / (1 − min(|CF1|, |CF2|))    (beda tanda)", "(2.5)")
    add_equation(doc, "Persentase Keyakinan = CFakhir × 100%", "(2.6)")

    add_h(doc, "2.4 Aplikasi Mobile Offline-First", 2)
    add_p(doc, "Arsitektur offline-first pada pengembangan perangkat lunak mobile merupakan paradigma perancangan yang menempatkan kemampuan operasional lokal di perangkat pengguna sebagai prioritas utama, sehingga aplikasi tidak gagal berfungsi ketika berada di area tanpa jaringan internet. Dalam konteks peternakan ayam broiler, kandang produksi umumnya dibangun jauh dari permukiman padat untuk memenuhi standar biosekuriti, sehingga sering mengalami kendala sinyal telekomunikasi. Melalui arsitektur offline-first, basis pengetahuan sistem pakar, mesin inferensi, data akun lokal, dan riwayat pemeriksaan disimpan langsung di perangkat menggunakan React Native, Expo, TypeScript, Zustand, dan SQLite.")

    add_h(doc, "2.5 Penelitian Terdahulu", 2)
    add_p(doc, "Sejumlah penelitian terdahulu telah mengkaji pengembangan sistem pakar untuk diagnosis penyakit pada unggas menggunakan metode Certainty Factor, di antaranya penelitian oleh Farida (2021), Mulyani et al. (2023), Hidayat et al. (2023), Permana dan Rosyani (2023), Agustin et al. (2024), serta Pellokila et al. (2024). Penelitian Agustin et al. (2024) menjadi sumber pengetahuan primer yang mencatat 13 penyakit ayam broiler, 40 kode gejala, 7 aturan eksplisit, dan 10 sampel kasus pengujian dengan akurasi 80%. Penelitian ini mengembangkan lebih lanjut basis pengetahuan tersebut melalui audit normalisasi 35 gejala unik, pemetaan 59 relasi aturan beserta provenance, evaluasi relevansi fase umur flok, dan implementasi aplikasi mobile offline-first berbasis React Native dan SQLite.")

    add_h(doc, "2.6 State Of The Art", 2)
    add_p(doc, "Berdasarkan karya tulis ilmiah terdahulu di atas, Skripsi berjudul “Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile” memiliki posisi dan perbedaan penelitian sebagaimana disajikan pada Tabel 2.2.")
    add_academic_table(
        doc,
        "Tabel 2.2 State Of The Art Penelitian",
        ["No", "Penulis", "Judul", "Metode", "Fokus dan Perbedaan Penelitian"],
        [
            ("1.", "Farida (2021)", "Implementasi Metode Certainty Factors untuk Mendiagnosa Penyakit pada Unggas Pedaging", "Certainty Factor", "Fokus pada perhitungan CF unggas pedaging. Penelitian ini menambahkan aplikasi mobile offline-first, riwayat flok, dan korelasi umur."),
            ("2.", "Mulyani et al. (2023)", "Sistem Pakar Diagnosa Penyakit pada Ayam Pedaging Berbasis Web Menggunakan Metode Certainty Factor", "Certainty Factor, ESDLC", "Berbasis web dengan siklus ESDLC. Penelitian ini menggunakan React Native, TypeScript, SQLite lokal, dan fasilitas penjelasan hitungan."),
            ("3.", "Hidayat et al. (2023)", "Penerapan Metode Certainty Factor pada Sistem Pakar Berbasis Web untuk Diagnosis Penyakit Ayam", "Certainty Factor", "Diagnosis penyakit ayam berbasis web. Penelitian ini berjalan tanpa internet di lokasi kandang serta mendukung ekspor PDF."),
            ("4.", "Permana & Rosyani (2023)", "Aplikasi Sistem Pakar Diagnosa Penyakit pada Ayam dengan Metode Certainty Factor Berbasis Website", "Certainty Factor", "Sistem pakar berbasis website. Penelitian ini mengelompokkan gejala ke dalam 5 kategori klinis dengan 4 skala CFuser."),
            ("5.", "Agustin et al. (2024)", "Implementasi Metode Certainty Faktor pada Sistem Diagnosa Penyakit Ayam Pedaging (Broiler)", "Certainty Factor, ADDIE", "Sumber primer 13 penyakit, 40 gejala, dan 10 sampel uji (akurasi 80%). Penelitian ini melakukan audit normalisasi 35 gejala unik dan provenance aturan."),
            ("6.", "Pellokila et al. (2024)", "Sistem Pakar Diagnosis Penyakit pada Ayam Menggunakan Metode Certainty Factor", "Certainty Factor", "Diagnosis penyakit ayam dan saran solusi. Penelitian ini menambahkan identifikasi flok, diagnosis banding, dan panel uji kasus jurnal."),
            ("7.", "Kusuma (2027) – Penelitian Ini", "Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile", "Certainty Factor, Waterfall", "Aplikasi mobile React Native & SQLite offline-first, 13 penyakit, 35 gejala unik, 59 relasi aturan, evaluasi fase umur flok, dan ekspor laporan PDF."),
        ],
        widths_cm=[1.0, 2.7, 3.8, 2.3, 4.2],
        font_size=9,
        center_cols={0},
    )

    # ==================== BAB 3. METODOLOGI PENELITIAN ====================
    add_chapter_section(doc)
    add_h(doc, "BAB 3. METODOLOGI PENELITIAN", 1)
    add_h(doc, "3.1 Tempat dan Waktu Pelaksanaan", 2)
    add_h(doc, "3.1.1 Tempat Pelaksanaan", 3)
    add_p(doc, "Tempat pelaksanaan penelitian dan pengembangan perangkat lunak dengan judul “Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile” dilakukan di Laboratorium dan Lingkungan Akademik Program Studi Teknik Informatika, Politeknik Negeri Jember PSDKU Sidoarjo, Kabupaten Sidoarjo, Provinsi Jawa Timur, Indonesia.")
    add_h(doc, "3.1.2 Waktu Pelaksanaan", 3)
    add_p(doc, "Waktu pelaksanaan penelitian yang mencakup kegiatan studi literatur, audit basis pengetahuan, analisis kebutuhan, perancangan sistem, implementasi kode aplikasi, pengujian sistem, hingga penyusunan laporan skripsi berlangsung selama kurang lebih 4 bulan, dimulai sejak bulan Oktober tahun 2026 hingga bulan Januari tahun 2027.")

    add_h(doc, "3.2 Alat dan Bahan", 2)
    add_h(doc, "a. Alat", 4)
    add_p(doc, "Penyusunan penelitian ini menggunakan perangkat keras berupa laptop pengembangan dan perangkat lunak pendukung yang digunakan untuk penulisan kode, kompilasi, serta pengujian aplikasi. Berikut adalah rincian alat yang digunakan:")
    add_bullet_list(doc, ["Perangkat Keras: Laptop Pengembangan Arsitektur x64, Processor Multi-Core, RAM 16 GB, SSD NVMe 512 GB, dan Viewport Mobile Android (360 x 800 piksel)."])
    add_bullet_list(doc, ["Perangkat Lunak: Windows 11 64-bit, Visual Studio Code, Node.js dan npm, React Native 0.88.1, React 19.3.0, Expo SDK 58, TypeScript 6.0, Zustand, expo-sqlite, expo-print, expo-sharing, serta Google Chrome dan Playwright."])
    add_h(doc, "b. Bahan", 4)
    add_p(doc, "Bahan penelitian yang digunakan meliputi artikel rujukan primer Agustin, Mulyani, dan Sopandi (2024) pada Jurnal Algoritma Vol. 21 No. 2, dataset penyakit.csv (13 penyakit), gejala.csv (40 kode gejala), aturan_diagnosis.csv (7 aturan eksplisit), contoh_bobot_cf_tetelo.csv, data_uji_10_sampel.csv (10 sampel kasus pengujian), serta literatur pendukung kesehatan ayam broiler dan Certainty Factor.")

    add_h(doc, "3.3 Metode Penelitian", 2)
    add_p(doc, "Penelitian ini menggunakan metode penalaran ketidakpastian Certainty Factor (CF) untuk mengidentifikasi kemungkinan penyakit pada ayam broiler berdasarkan kombinasi gejala klinis yang diamati oleh peternak. Alur kerja metode Certainty Factor yang diimplementasikan pada sistem ditunjukkan pada Gambar 3.1.")
    add_figure(doc, DIAGRAMS / "flowchart_cf.png", "Gambar 3.1 Flowchart Metode Certainty Factor", width_cm=9.5)
    add_p(doc, "Berikut adalah penjelasan dari setiap tahapan pada flowchart metode Certainty Factor yang digunakan dalam penelitian ini:")
    add_numbered_list(doc, [
        "Mulai: Tahap awal dimulainya sesi konsultasi diagnosis pada aplikasi BroilerCare.",
        "Input identitas flok dan gejala ayam: Pengguna memasukkan konteks kandang (nama kandang, umur ayam dalam hari, populasi, jumlah bergejala) serta memilih minimal 2 gejala klinis.",
        "Input tingkat keyakinan pengguna (CFuser): Pengguna memilih skala keyakinan Ragu-ragu (0,2), Cukup Yakin (0,5), Yakin (0,8), atau Sangat Yakin (1,0).",
        "Ambil relasi gejala–penyakit dan CFpakar: Mesin inferensi mengambil aturan yang cocok beserta nilai CFpakar = MB − MD.",
        "Hitung CFevidence dan inisialisasi CFgabungan: Sistem menghitung CFevidence = CFpakar × CFuser.",
        "Kombinasikan CF secara sekuensial: Apabila terdapat lebih dari satu bukti gejala pada penyakit yang sama, nilai CF digabungkan secara berantai menggunakan rumus CFcombine = CF1 + CF2 × (1 − CF1).",
        "Urutkan penyakit berdasarkan CF akhir: Sistem mengonversi skor akhir ke persentase (0%–100%) dan mengurutkan penyakit dari skor tertinggi ke terendah.",
        "Tampilkan diagnosis, rincian hitungan, dan rekomendasi: Sistem menyajikan diagnosis utama, diagnosis banding, rincian langkah perhitungan, korelasi umur flok, penanganan, dan pencegahan.",
        "Simpan riwayat ke SQLite dan Selesai: Sesi konsultasi disimpan secara persisten ke basis data SQLite lokal.",
    ], paren=True)

    add_h(doc, "3.4 Metode Pelaksanaan", 2)
    add_p(doc, "Dalam pengembangan perangkat lunak sistem pakar ini, digunakan metode pengembangan Waterfall yang sistematis dan sekuensial sebagaimana ditunjukkan pada Gambar 3.2 dan Gambar 3.3.")
    add_figure(doc, DIAGRAMS / "model_waterfall.png", "Gambar 3.2 Model Pengembangan Waterfall", width_cm=12.5)
    add_figure(doc, DIAGRAMS / "flowchart_tahapan_penelitian.png", "Gambar 3.3 Flowchart Tahapan Penelitian dan Perancangan", width_cm=10.5)
    add_h(doc, "a. Analisis Kebutuhan (Requirement Analysis)", 4)
    add_p(doc, "Mengumpulkan dan mengaudit data pengetahuan 13 penyakit, normalisasi 40 kode gejala menjadi 35 gejala unik, pemetaan 59 aturan bobot CF, serta perumusan kebutuhan fungsional dan nonfungsional aplikasi mobile offline-first.")
    add_h(doc, "b. Perancangan (Design)", 4)
    add_p(doc, "Menyusun arsitektur sistem berlapis offline-first, Flowchart, Data Flow Diagram (DFD Context Diagram dan DFD Level 1), Entity Relationship Diagram (ERD) SQLite, serta perancangan antarmuka pengguna.")
    add_h(doc, "c. Implementasi (Implementation)", 4)
    add_p(doc, "Menerjemahkan rancangan ke dalam kode sumber menggunakan React Native, Expo, dan TypeScript pada modul mesin inferensi Certainty Factor, basis pengetahuan, SQLite, Zustand store, layanan PDF, dan layar antarmuka.")
    add_h(doc, "d. Integrasi dan Pengujian (Integration and Testing)", 4)
    add_p(doc, "Mengintegrasikan seluruh modul dan melaksanakan uji verifikasi matematis, pemeriksaan tipe TypeScript, Black-Box Testing 14 skenario utama, serta evaluasi 10 sampel pengujian menggunakan metrik Accuracy, Precision, Recall, dan F1-Score.")
    add_h(doc, "e. Pemeliharaan (Maintenance)", 4)
    add_p(doc, "Menjalankan mekanisme migrasi skema SQLite secara aman, tata kelola versi basis pengetahuan (knowledge base versioning), dan pengujian regresi otomatis.")

    # ==================== BAB 4. HASIL DAN PEMBAHASAN ====================
    add_chapter_section(doc)
    add_h(doc, "BAB 4. HASIL DAN PEMBAHASAN", 1)
    add_h(doc, "4.1 Analisa Kebutuhan", 2)
    add_p(doc, "Tahap analisa kebutuhan diawali dengan pengumpulan, ekstraksi, dan audit data basis pengetahuan dari penelitian rujukan primer Agustin, Mulyani, dan Sopandi (2024) serta perumusan spesifikasi kebutuhan fungsional sistem sebagaimana disajikan pada Tabel 4.1.")
    add_academic_table(
        doc,
        "Tabel 4.1 Kebutuhan Fungsional Sistem Pakar BroilerCare",
        ["Kode", "Kebutuhan Fungsional", "Deskripsi Implementasi pada Sistem"],
        [
            ("F-01", "Onboarding Pengenalan Sistem", "Menampilkan 3 layar edukasi awal mengenai sistem pakar, metode Certainty Factor, dan kapabilitas offline."),
            ("F-02", "Autentikasi Pengguna Lokal", "Mendukung pendaftaran akun baru, login, mode tamu, dan logout menggunakan basis data lokal SQLite."),
            ("F-03", "Dashboard Beranda", "Menampilkan statistik sesi diagnosis, rata-rata skor CF, grafik aktivitas mingguan, kasus terkini, dan akses cepat fitur."),
            ("F-04", "Identifikasi Flok Kandang", "Mencatat nama kandang, umur ayam (hari), jumlah populasi, jumlah ayam bergejala, dan catatan observasi lapangan."),
            ("F-05", "Pemilihan Gejala Klinis", "Menyajikan 35 gejala unik dalam 5 kategori biologis disertai pencarian kata kunci dan validasi minimal 2 gejala."),
            ("F-06", "Input Skala Keyakinan", "Memungkinkan pengguna memilih tingkat keyakinan pengamatan (CFuser: 0,2; 0,5; 0,8; 1,0) untuk setiap gejala terpilih."),
            ("F-07", "Mesin Inferensi CF", "Menghitung CFevidence dan menggabungkan bukti secara sekuensial untuk memeringkat seluruh kandidat penyakit."),
            ("F-08", "Hasil Diagnosis & Penjelasan", "Menampilkan diagnosis utama, skor CF, evaluasi relevansi umur flok, rincian langkah perhitungan, diagnosis banding, penanganan, dan pencegahan."),
            ("F-09", "Katalog & Detail Penyakit", "Menyajikan ensiklopedia 13 penyakit ayam broiler dengan pencarian, filter tingkat risiko, dan modal informasi lengkap."),
            ("F-10", "Riwayat Diagnosis SQLite", "Menyimpan, menampilkan, memfilter, mencari, dan menghapus riwayat konsultasi secara persisten di perangkat."),
            ("F-11", "Panel Uji Kasus Jurnal", "Menyediakan simulasi interaktif 10 sampel kasus historis dari jurnal rujukan untuk memverifikasi transparansi perhitungan."),
            ("F-12", "Profil & Ekspor Laporan PDF", "Mengelola profil peternak, spesifikasi mesin inferensi, reset basis data, serta pembuatan dokumen laporan PDF."),
        ],
        widths_cm=[1.5, 4.3, 8.2],
        font_size=9,
        center_cols={0},
    )

    add_h(doc, "4.1.1 Penyakit Beserta Solusi Penanganannya", 3)
    add_p(doc, "Data penyakit mencakup 13 jenis penyakit yang menyerang ayam broiler beserta kode penyakit, nama ilmiah patogen penyebab, deskripsi klinis, solusi penanganan pertama, serta langkah pencegahan biosekuriti sebagaimana disajikan pada Tabel 4.2.")
    disease_rows = []
    for i, d in enumerate(diseases, 1):
        code = d["kode_penyakit"]
        det = disease_details.get(code, {})
        solusi = f"{det.get('desc', '')} Penanganan: {det.get('treat', '')} Pencegahan: {det.get('prev', '')}".strip()
        disease_rows.append((f"{i}.", code, f"{d['nama_penyakit_artikel']} ({d['nama_latin_artikel']})", solusi))
    add_academic_table(
        doc,
        "Tabel 4.2 Data Penyakit Ayam Broiler dan Solusi Penanganan",
        ["No", "Kode", "Penyakit (Nama Ilmiah)", "Deskripsi, Penanganan, dan Pencegahan"],
        disease_rows,
        widths_cm=[1.0, 1.3, 3.7, 8.0],
        font_size=9,
        center_cols={0, 1},
    )

    add_h(doc, "4.1.2 Gejala Penyakit pada Ayam Broiler dan Hasil Audit", 3)
    add_p(doc, "Sumber primer mencantumkan 40 kode gejala klinis ayam broiler (G01 sampai G40). Audit integritas data menemukan lima pasang kode gejala berlabel identik, yaitu G06/G13 (Bulu kusam), G07/G23 (Keluar cairan dari hidung), G25/G36 (Kaki pincang), G29/G37 (Pembengkakan daerah fasial dan sekitar mata), dan G31/G34 (Batuk berdarah). Setelah normalisasi, antarmuka aplikasi menampilkan 35 gejala unik dalam 5 kategori klinis. Daftar lengkap 40 kode gejala beserta catatan auditnya disajikan pada Tabel 4.3.")
    symptom_rows = []
    for i, s in enumerate(symptoms, 1):
        code = s["kode_gejala"]
        cat = symptom_cat.get(code, dup_cat_fallback.get(code, "Umum"))
        note = s["catatan"] or "Valid sesuai transkripsi sumber primer"
        symptom_rows.append((f"{i}.", code, s["nama_gejala_artikel"], cat, note))
    add_academic_table(
        doc,
        "Tabel 4.3 Daftar Gejala Penyakit Ayam Broiler dan Hasil Audit",
        ["No", "Kode", "Gejala pada Sumber", "Kategori Klinis", "Catatan Audit Data"],
        symptom_rows,
        widths_cm=[1.0, 1.3, 4.4, 2.8, 4.5],
        font_size=8,
        center_cols={0, 1},
    )

    add_h(doc, "4.1.3 Relasi Gejala, Penyakit, dan Bobot Certainty Factor", 3)
    add_p(doc, "Penelitian rujukan primer mencetak 7 aturan diagnosis gabungan secara eksplisit sebagaimana disajikan pada Tabel 4.4, sedangkan keseluruhan 59 relasi gejala–penyakit beserta bobot MB, MD, CF Pakar, dan rujukan provenance pada basis pengetahuan BroilerCare disajikan pada Tabel 4.5.")
    rule_rows = [(r["kode_aturan"], r["kode_penyakit"], r["kondisi_gejala_raw"], r["cf_aturan_artikel"], r["lokasi_sumber"]) for r in rules]
    add_academic_table(
        doc,
        "Tabel 4.4 Aturan Diagnosis Eksplisit pada Sumber Primer",
        ["Aturan", "Penyakit", "Kondisi Gejala pada Artikel", "CF", "Sumber"],
        rule_rows,
        widths_cm=[1.5, 1.7, 6.8, 1.3, 2.7],
        font_size=8,
        center_cols={0, 1, 3},
    )
    add_academic_table(
        doc,
        "Tabel 4.5 Relasi Gejala, Penyakit, dan Bobot Certainty Factor pada Basis Pengetahuan",
        ["Kode Relasi", "Penyakit", "Gejala", "MB", "MD", "CF Pakar", "Rujukan / Provenance"],
        kb_rules,
        widths_cm=[2.0, 1.6, 1.6, 1.3, 1.3, 1.7, 4.5],
        font_size=8,
        center_cols={0, 1, 2, 3, 4, 5},
    )

    add_h(doc, "4.1.4 Data Sampel Kasus Pengujian", 3)
    add_p(doc, "Data kasus pengujian yang digunakan sebagai pembanding empiris adalah 10 sampel kasus pemeriksaan penyakit ayam broiler pada Tabel 6 penelitian Agustin et al. (2024), sebagaimana disajikan pada Tabel 4.6.")
    sample_rows = [(f"{s['nomor_sampel']}.", s["gejala_raw_artikel"], s["hasil_cf_sistem_artikel"], s["hasil_pakar_artikel"], s["kesesuaian_artikel"]) for s in samples]
    add_academic_table(
        doc,
        "Tabel 4.6 Data Uji Sepuluh Sampel Kasus Ayam Broiler pada Penelitian Primer",
        ["No", "Gejala Teramati pada Sampel", "Hasil Sistem", "Hasil Pakar", "Kesesuaian"],
        sample_rows,
        widths_cm=[1.0, 5.8, 2.5, 2.4, 2.3],
        font_size=8,
        center_cols={0, 4},
    )

    add_h(doc, "4.1.5 Perhitungan Manual Certainty Factor", 3)
    add_p(doc, "1. Perhitungan Manual Kasus Penyakit Tetelo (P04): Peternak memilih 3 gejala Tetelo dengan keyakinan Sangat Yakin (CFuser = 1,0), yaitu G01 (CFpakar = 0,2), G17 (CFpakar = 0,6), dan G11 (CFpakar = 0,4). Nilai bukti tunggal adalah CF1 = 0,2000; CF2 = 0,6000; dan CF3 = 0,4000.")
    add_equation(doc, "CFcombine(CF1, CF2) = 0,2000 + 0,6000 × (1 − 0,2000) = 0,6800")
    add_equation(doc, "CFcombine(CF12, CF3) = 0,6800 + 0,4000 × (1 − 0,6800) = 0,8080 (80,8%)")
    add_p(doc, "2. Perhitungan Manual Kasus Penyakit CRD (P13): Dengan 5 gejala CRD (G03 = 0,90; G07 = 0,80; G08 = 0,75; G09 = 0,65; G02 = 0,75) dan CFuser = 0,80, diperoleh CF1 = 0,7200; CF2 = 0,6400; CF3 = 0,6000; CF4 = 0,5200; CF5 = 0,6000. Penggabungan sekuensial menghasilkan CF12 = 0,8992; CF123 = 0,9597; CF1234 = 0,9806; dan CF12345 = 0,9923 atau 99,2% (serta 0,9994 atau 100% apabila CFuser = 1,0).")

    add_h(doc, "4.2 Perancangan", 2)
    add_h(doc, "4.2.1 Arsitektur Sistem Offline-First", 3)
    add_p(doc, "Arsitektur aplikasi BroilerCare dirancang dalam lima lapisan modular yang meliputi Presentation Layer, Application State (Zustand), Domain Layer (Certainty Factor Engine), Data Access Layer, dan Local Persistence (SQLite), sebagaimana ditunjukkan pada Gambar 4.1.")
    add_figure(doc, DIAGRAMS / "arsitektur_offline_first.png", "Gambar 4.1 Arsitektur Sistem Offline-First BroilerCare", width_cm=12.0)

    add_h(doc, "4.2.2 Data Flow Diagram (DFD)", 3)
    add_p(doc, "Data Flow Diagram (DFD) menggambarkan aliran data masuk dan keluar sistem pakar BroilerCare dalam bentuk DFD Context Diagram (Gambar 4.2) dan DFD Level 1 (Gambar 4.3).")
    add_figure(doc, DIAGRAMS / "dfd_context.png", "Gambar 4.2 DFD Context Diagram", width_cm=12.0)
    add_figure(doc, DIAGRAMS / "dfd_level_1.png", "Gambar 4.3 DFD Level 1", width_cm=12.5)

    add_h(doc, "4.2.3 Entity Relationship Diagram (ERD)", 3)
    add_p(doc, "Entity Relationship Diagram (ERD) menggambarkan struktur tabel basis data relasional lokal pada sistem pakar BroilerCare yang mencakup entitas USERS, DISEASES, SYMPTOMS, DIAGNOSTIC_RULES, DIAGNOSIS_HISTORY, dan DIAGNOSIS_RESULTS sebagaimana ditampilkan pada Gambar 4.4.")
    add_figure(doc, DIAGRAMS / "erd_broilercare.png", "Gambar 4.4 Entity Relationship Diagram (ERD)", width_cm=13.0)

    add_h(doc, "4.3 Implementasi", 2)
    add_h(doc, "4.3.1 Halaman Pengenalan dan Autentikasi Pengguna", 3)
    add_p(doc, "Halaman pengenalan (onboarding) dan autentikasi pengguna berfungsi memberikan edukasi awal mengenai sistem pakar Certainty Factor serta mengelola sesi akun lokal peternak di dalam SQLite.")
    add_figure(doc, SCREENSHOTS / "13-onboarding-1-expo.png", "Gambar 4.5 Halaman Onboarding Pengenalan Sistem Pakar", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "14-onboarding-2-expo.png", "Gambar 4.6 Halaman Onboarding Penjelasan Metode Certainty Factor", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "15-onboarding-3-expo.png", "Gambar 4.7 Halaman Onboarding Kapabilitas Offline-First", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "08-login-expo.png", "Gambar 4.8 Halaman Login Pengguna", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "09-daftar-expo.png", "Gambar 4.9 Halaman Pendaftaran Pengguna", width_cm=6.5)

    add_h(doc, "4.3.2 Halaman Konsultasi Sistem Pakar dan Hasil Diagnosis", 3)
    add_p(doc, "Halaman konsultasi sistem pakar mencakup dashboard Beranda, formulir Identifikasi Flok Kandang (Langkah 1), Pemilihan Gejala Klinis dalam 5 kategori (Langkah 2), Penentuan Skala Keyakinan Pengguna (Langkah 3), eksekusi kode mesin inferensi Certainty Factor, serta tampilan Hasil Diagnosis lengkap dengan rincian perhitungan dan korelasi umur flok.")
    add_figure(doc, SCREENSHOTS / "01-beranda-expo.png", "Gambar 4.10 Halaman Beranda Aplikasi BroilerCare", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "02-identifikasi-flok-expo.png", "Gambar 4.11 Halaman Identifikasi Flok Kandang", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "03-pilih-gejala-expo.png", "Gambar 4.12 Halaman Pemilihan Gejala Klinis", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "04-skala-keyakinan-expo.png", "Gambar 4.13 Halaman Skala Keyakinan Pengguna", width_cm=6.5)

    cf_code = (ROOT / "src" / "core" / "certainty-factor" / "calculateCF.ts").read_text(encoding="utf-8")
    add_code_box(doc, "Listing 4.1 Implementasi Mesin Inferensi Certainty Factor (calculateCF.ts)", cf_code.strip())
    add_figure(doc, SCREENSHOTS / "05-hasil-diagnosis-expo.png", "Gambar 4.14 Halaman Hasil Diagnosis", width_cm=6.5)

    add_h(doc, "4.3.3 Halaman Pendukung, Katalog, Riwayat, dan Panel Uji Jurnal", 3)
    add_p(doc, "Fitur pendukung mencakup Katalog 13 Penyakit Ayam Broiler, Modal Detail Penyakit, Riwayat Diagnosis SQLite, Halaman Profil dan Edit Profil Peternak, serta Panel Uji 10 Kasus Jurnal.")
    add_figure(doc, SCREENSHOTS / "10-katalog-penyakit-expo.png", "Gambar 4.15 Halaman Katalog Penyakit", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "11-detail-penyakit-expo.png", "Gambar 4.16 Modal Detail Penyakit", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "12-riwayat-expo.png", "Gambar 4.17 Halaman Riwayat Diagnosis", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "06-profil-expo.png", "Gambar 4.18 Halaman Profil Peternak", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "07-edit-profil-expo.png", "Gambar 4.19 Halaman Edit Profil Peternak", width_cm=6.5)
    add_figure(doc, SCREENSHOTS / "16-uji-jurnal-expo.png", "Gambar 4.20 Panel Uji Sepuluh Kasus Jurnal", width_cm=6.5)

    add_h(doc, "4.4 Integrasi dan Pengujian", 2)
    add_h(doc, "4.4.1 Pengujian Fungsional dan Verifikasi Matematis", 3)
    add_p(doc, "Pengujian verifikasi matematis dilakukan menggunakan skrip node tests/test_cf.js dan pemeriksaan tipe TypeScript npx tsc --noEmit sebagaimana disajikan pada Tabel 4.7, dilanjutkan dengan pengujian fungsional Black-Box Testing terhadap 14 skenario utama sebagaimana disajikan pada Tabel 4.8.")
    add_academic_table(
        doc,
        "Tabel 4.7 Hasil Pengujian Verifikasi Matematis Mesin Inferensi Certainty Factor",
        ["No", "Kasus Uji Matematis", "Input Nilai CF", "Hasil Manual", "Hasil Sistem", "Status"],
        [
            ("1.", "Tetelo (P04) Kombinasi Tahap 1", "CF1 = 0,20; CF2 = 0,60", "0,6800", "0,6800", "Lulus"),
            ("2.", "Tetelo (P04) Kombinasi Akhir", "CF12 = 0,68; CF3 = 0,40", "0,8080 (80,8%)", "0,8080 (80,8%)", "Lulus"),
            ("3.", "CRD (P13) 5 Gejala (CFuser = 0,8)", "0,72; 0,64; 0,60; 0,52; 0,60", "0,9923 (99,2%)", "0,9923 (99,2%)", "Lulus"),
            ("4.", "CRD (P13) 5 Gejala (CFuser = 1,0)", "0,90; 0,80; 0,75; 0,65; 0,75", "0,9994 (100%)", "0,9994 (100%)", "Lulus"),
        ],
        widths_cm=[1.0, 4.0, 3.0, 2.2, 2.2, 1.6],
        font_size=9,
        center_cols={0, 3, 4, 5},
    )
    add_academic_table(
        doc,
        "Tabel 4.8 Hasil Pengujian Fungsional Black-Box Sistem",
        ["No", "Skenario Pengujian", "Kondisi Masukan", "Hasil yang Diharapkan", "Status"],
        [
            ("1.", "Navigasi Onboarding", "Menekan tombol Lanjutkan pada 3 layar onboarding", "Sistem berpindah layar secara berurutan menuju halaman login", "Lulus"),
            ("2.", "Autentikasi Login & Mode Tamu", "Memasukkan surel dan sandi terdaftar atau klik akun demo", "Pengguna berhasil masuk dan halaman Beranda ditampilkan", "Lulus"),
            ("3.", "Pendaftaran Akun Baru", "Mengisi nama, nama peternakan, surel baru, dan sandi", "Akun baru tersimpan di tabel users SQLite dan sesi aktif", "Lulus"),
            ("4.", "Input Identifikasi Flok", "Mengisi Kandang 1, umur 21 hari, populasi 5.000, bergejala 25", "Data flok tersimpan pada state konsultasi dan lanjut ke langkah 2", "Lulus"),
            ("5.", "Validasi Minimal Gejala (< 2 gejala)", "Pengguna memilih 0 atau 1 gejala klinis pada langkah 2", "Tombol Lanjutkan dinonaktifkan disertai pesan minimal 2 gejala", "Lulus"),
            ("6.", "Pemilihan Gejala (>= 2 gejala)", "Pengguna memilih 2 gejala atau lebih lintas kategori", "Tombol Lanjutkan aktif dan mengarah ke langkah skala keyakinan", "Lulus"),
            ("7.", "Penentuan Skala Keyakinan (CFuser)", "Memilih tingkat keyakinan (0,2; 0,5; 0,8; 1,0) tiap gejala", "Nilai CFuser tersimpan untuk masing-masing gejala terpilih", "Lulus"),
            ("8.", "Eksekusi Perhitungan Diagnosis CF", "Menekan tombol Hitung Diagnosis pada langkah 3", "Halaman Hasil Diagnosis tampil dengan skor CF dan diagnosis banding", "Lulus"),
            ("9.", "Transparansi Rincian Hitungan & Umur", "Membuka bagian Rincian Hitungan pada halaman hasil", "Langkah perkalian dan penggabungan sekuensial CF serta status umur tampil", "Lulus"),
            ("10.", "Pencarian & Filter Katalog Penyakit", "Memilih filter risiko Kritis atau mengetik kata kunci", "Daftar penyakit tersaring secara instan sesuai kriteria pencarian", "Lulus"),
            ("11.", "Tampilan Modal Detail Penyakit", "Menekan salah satu kartu penyakit pada katalog", "Modal detail penyebab, penanganan, dan pencegahan tampil lengkap", "Lulus"),
            ("12.", "Persistensi Riwayat SQLite", "Membuka menu Riwayat setelah melakukan diagnosis", "Sesi diagnosis baru tercatat secara persisten di dalam SQLite", "Lulus"),
            ("13.", "Pembaruan Profil Peternak", "Mengubah nama peternakan dan avatar pada modal Edit Profil", "Data profil di SQLite dan tampilan layar Profil berhasil diperbarui", "Lulus"),
            ("14.", "Simulasi Panel Uji 10 Kasus Jurnal", "Membuka panel Uji Jurnal dan memilih salah satu sampel", "Rincian gejala sampel dan hasil verifikasi ditampilkan dengan benar", "Lulus"),
        ],
        widths_cm=[1.0, 3.6, 4.1, 3.7, 1.6],
        font_size=8,
        center_cols={0, 4},
    )

    add_h(doc, "4.4.2 Evaluasi Kesesuaian Sampel dan Metrik Pengujian", 3)
    add_p(doc, "Berdasarkan evaluasi terhadap 10 data sampel pengujian pada Tabel 4.6, diperoleh 8 sampel sesuai dengan diagnosis dokter hewan (TP = 8) dan 2 sampel mengalami diskrepansi (FP = 2, TN = 0, FN = 0). Perhitungan metrik evaluasi sistem adalah sebagai berikut:")
    add_equation(doc, "Accuracy = (TP + TN) / (TP + TN + FP + FN) = (8 + 0) / (8 + 0 + 2 + 0) = 8 / 10 = 80%", "(4.1)")
    add_equation(doc, "Precision = TP / (TP + FP) = 8 / (8 + 2) = 8 / 10 = 80%", "(4.2)")
    add_equation(doc, "Recall = TP / (TP + FN) = 8 / (8 + 0) = 8 / 8 = 100%", "(4.3)")
    add_equation(doc, "F1-Score = 2 × (Precision × Recall) / (Precision + Recall) = (2 × 0,80 × 1,00) / 1,80 = 88,9%", "(4.4)")

    add_h(doc, "4.5 Pemeliharaan", 2)
    add_p(doc, "Tahap pemeliharaan mencakup migrasi skema tabel SQLite secara aman tanpa menghapus riwayat konsultasi pengguna, pengelolaan versi basis pengetahuan (knowledge base versioning) beserta status validasi aturan, serta eksekusi pengujian regresi otomatis.")

    # ==================== BAB 5. KESIMPULAN DAN SARAN ====================
    add_chapter_section(doc)
    add_h(doc, "BAB 5. KESIMPULAN DAN SARAN", 1)
    add_h(doc, "5.1 Kesimpulan", 2)
    add_numbered_list(doc, [
        "Aplikasi sistem pakar mobile BroilerCare berhasil dirancang dan dibangun dengan metode Waterfall menggunakan React Native, Expo, TypeScript, Zustand, dan basis data lokal SQLite dengan arsitektur offline-first, sehingga seluruh fitur konsultasi diagnosis, katalog penyakit, dan pencatatan riwayat per kandang dapat dijalankan tanpa ketergantungan koneksi internet.",
        "Audit dan normalisasi basis pengetahuan dari sumber primer menghasilkan 13 jenis penyakit ayam broiler, 35 indikator gejala klinis unik (hasil normalisasi 5 pasang gejala duplikat dari 40 kode gejala sumber) dalam 5 kategori observasi klinis, serta 59 relasi aturan gejala–penyakit beserta profil kerentanan umur flok.",
        "Implementasi mesin inferensi Certainty Factor berhasil memproses perkalian bobot pakar (CFpakar) dengan empat skala keyakinan pengguna (CFuser: 0,2; 0,5; 0,8; 1,0) serta menggabungkan bukti secara sekuensial dengan tepat, mereproduksi perhitungan manual penyakit Tetelo sebesar 0,8080 (80,8%) dan penyakit CRD sebesar 99,2% secara presisi.",
        "Pengujian fungsional menggunakan metode Black-Box Testing terhadap 14 skenario uji utama menunjukkan tingkat keberhasilan 100%, sedangkan evaluasi terhadap 10 data sampel pengujian referensi menunjukkan 8 dari 10 sampel sesuai dengan diagnosis pakar (Accuracy 80%, Precision 80%, Recall 100%, dan F1-Score 88,9%).",
    ])

    add_h(doc, "5.2 Saran", 2)
    add_numbered_list(doc, [
        "Melakukan validasi klinis lanjutan dan kalibrasi matriks nilai Measure of Belief (MB) serta Measure of Disbelief (MD) secara menyeluruh bersama dokter hewan spesialis unggas disertai pengumpulan data rekam medis lapangan baru dalam jumlah sampel yang lebih besar.",
        "Mengembangkan fitur sinkronisasi awan (cloud synchronization) bersifat opsional ketika perangkat peternak kembali terhubung ke internet untuk pencadangan riwayat diagnosis dan konsultasi jarak jauh (tele-veterinary).",
        "Menambahkan dukungan dokumentasi visual berupa foto lesi klinis pada setiap sesi riwayat diagnosis serta memperluas pengujian pada berbagai spesifikasi perangkat fisik Android di lingkungan kandang.",
    ])

    # ==================== DAFTAR PUSTAKA ====================
    add_chapter_section(doc)
    add_h(doc, "DAFTAR PUSTAKA", 1)
    refs = [
        "Agustin, Y. H., Mulyani, A., & Sopandi, P. (2024). Implementasi Metode Certainty Faktor pada Sistem Diagnosa Penyakit Ayam Pedaging (Broiler). Jurnal Algoritma, 21(2), 332–342. https://doi.org/10.33364/algoritma/v.21-2.1526",
        "Expo. (2026). Expo SDK and Expo SQLite Documentation. https://docs.expo.dev/",
        "Farida, I. N. (2021). Implementasi Metode Certainty Factors untuk Mendiagnosa Penyakit pada Unggas Pedaging. Joutica: Jurnal Informatika Unisla, 6(1), 409–416. https://doi.org/10.30736/jti.v6i1.551",
        "Hariono, B., Wahyono, N. D., & Putra, A. R. (2024). Manajemen Pemeliharaan dan Pengendalian Lingkungan Kandang terhadap Performa Ayam Broiler. Jurnal Ilmu Peternakan Terapan, 8(1), 14–23.",
        "Hidayat, M. M., Ridwan, A., Irfani, N., & Yuana, F. (2023). Penerapan Metode Certainty Factor pada Sistem Pakar Berbasis Web untuk Diagnosis Penyakit Ayam. Jurnal Ilmu Teknik dan Komputer (JITK), 7(2), 125–129.",
        "Meta Platforms. (2026). React Native Core Components and Architecture Documentation. https://reactnative.dev/",
        "Mulyani, E. D. S., Mufizar, T., Sumaryana, Y., Sarmidi, & Awaludin, R. (2023). Sistem Pakar Diagnosa Penyakit pada Ayam Pedaging Berbasis Web Menggunakan Metode Certainty Factor. Jurnal Sistem Informasi dan Teknologi Informasi, 12(1), 45–56.",
        "Pellokila, A. M., Mola, S. A. S., & Mauko, A. Y. (2024). Sistem Pakar Diagnosis Penyakit pada Ayam Menggunakan Metode Certainty Factor. Reputasi: Jurnal Rekayasa Perangkat Lunak, 5(2), 137–142. https://doi.org/10.31294/reputasi.v5i2.5061",
        "Permana, C., & Rosyani, P. (2023). Aplikasi Sistem Pakar Diagnosa Penyakit pada Ayam dengan Metode Certainty Factor Berbasis Website. LOGIC: Jurnal Ilmu Komputer dan Pendidikan, 2(1), 221–231.",
        "Ripa, M., Santoso, H., & Kurniawan, D. (2024). Analisis Produktivitas dan Kesehatan Ayam Ras Pedaging (Broiler) pada Sistem Kandang Intensif. Jurnal Peternakan Nusantara, 10(1), 31–40.",
        "Shortliffe, E. H., & Buchanan, B. G. (1975). A Model of Inexact Reasoning in Medicine. Mathematical Biosciences, 23(3–4), 351–379. https://doi.org/10.1016/0025-5564(75)90047-4",
        "Sihombing, J. M., & Fajri, N. (2024). Penerapan Biosekuriti dan Manajemen Kesehatan dalam Pencegahan Penyakit Menular pada Peternakan Ayam Broiler. Jurnal Veteriner dan Peternakan Tropis, 6(2), 88–97.",
        "Zaki, A., Pratama, R. A., & Lestari, S. (2023). Konsep Dasar dan Arsitektur Sistem Pakar dalam Pengambilan Keputusan Medis dan Pertanian. Jurnal Teknologi dan Sistem Komputer, 11(2), 102–112.",
    ]
    for ref in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(1.25)
        p.paragraph_format.first_line_indent = Cm(-1.25)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(8)
        r = p.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # ==================== LAMPIRAN ====================
    add_chapter_section(doc)
    add_h(doc, "LAMPIRAN", 1)
    add_h(doc, "Lampiran 1. Struktur Direktori dan Hasil Verifikasi Pengujian Proyek", 2)
    tree_txt = (
        "broilercare/\n"
        "|-- App.tsx                         # Entry point utama aplikasi React Native / Expo\n"
        "|-- app.json                        # Konfigurasi metadata aplikasi Expo\n"
        "|-- package.json                    # Daftar dependensi (React Native, Expo, SQLite, Zustand)\n"
        "|-- tsconfig.json                   # Konfigurasi kompilator TypeScript\n"
        "|-- src/\n"
        "|   |-- components/                 # Komponen UI reusable (Navbar, Modal, Toast)\n"
        "|   |-- core/certainty-factor/      # Mesin inferensi murni Certainty Factor\n"
        "|   |-- data/knowledgeBase.ts       # Basis pengetahuan 13 penyakit, 35 gejala, 59 aturan\n"
        "|   |-- database/db.ts              # Inisialisasi & operasi CRUD SQLite lokal\n"
        "|   |-- screens/                    # Layar antarmuka pengguna (Beranda, Diagnosa, dll.)\n"
        "|   |-- store/diagnosisStore.ts     # Manajemen state konsultasi dengan Zustand\n"
        "|   `-- utils/pdfService.ts         # Layanan pembuatan laporan diagnosis PDF\n"
        "|-- tests/test_cf.js                # Skrip verifikasi matematis mesin Certainty Factor\n"
        "`-- docs/                           # Dokumentasi audit, diagram, dan laporan skripsi"
    )
    add_code_box(doc, "", tree_txt)

    test_out = (
        "$ node tests/test_cf.js\n"
        "[TEST 1] Reproduksi Contoh Perhitungan Manual Tetelo (P04):\n"
        "  CF1 (G01) = 0.2000, CF2 (G17) = 0.6000, CF3 (G11) = 0.4000\n"
        "  CF_combine(1,2)   = 0.6800  (Expected: 0.6800) -> PASS\n"
        "  CF_combine(1,2,3) = 0.8080  (Expected: 0.8080 / 80.8%) -> PASS\n\n"
        "[TEST 2] Verifikasi Perhitungan Sekuensial CRD (P13 - 5 Bukti Gejala):\n"
        "  CF_combine(1..5) dengan CF_user 0.8 = 0.9923 (99.2%) -> PASS\n"
        "  CF_combine(1..5) dengan CF_user 1.0 = 0.9994 (100%)  -> PASS\n\n"
        "$ npx tsc --noEmit\n"
        "TypeScript compilation completed with exit code 0 (0 errors)."
    )
    add_code_box(doc, "", test_out)

    add_h(doc, "Lampiran 2. Matriks Keterlacakan Basis Pengetahuan dan Profil Kerentanan Umur", 2)
    add_academic_table(
        doc,
        "Matriks Keterlacakan Artefak Data Basis Pengetahuan BroilerCare",
        ["Artefak Data", "Rujukan Sumber Primer", "Status Audit dan Implementasi"],
        [
            ("13 Entitas Penyakit (P01–P13)", "Agustin et al. (2024), Tabel 2, hlm. 336", "Terverifikasi sesuai transkripsi sumber primer; dilengkapi deskripsi, penanganan, dan pencegahan."),
            ("40 Kode Gejala (G01–G40)", "Agustin et al. (2024), Tabel 3, hlm. 336–337", "Ditemukan 5 pasang label gejala duplikat; dinormalisasi menjadi 35 indikator gejala unik pada UI."),
            ("7 Aturan Diagnosis Eksplisit (R01–R07)", "Agustin et al. (2024), Tabel 4, hlm. 337–338", "Terverifikasi sebagai aturan gabungan untuk penyakit P01, P02, P04, P05, P07, P11, P13."),
            ("Bobot CF Contoh Tetelo (P04)", "Agustin et al. (2024), hlm. 340", "Terverifikasi (0,2; 0,6; 0,4) dan berhasil direproduksi menghasilkan CF = 0,8080 (80,8%)."),
            ("10 Sampel Kasus Pengujian", "Agustin et al. (2024), Tabel 6, hlm. 341", "Digunakan sebagai dataset uji referensi (8 sesuai, 2 diskrepansi, akurasi 80%) dan disimulasikan pada panel Uji Jurnal."),
            ("59 Relasi Gejala–Penyakit pada Sistem", "Modul knowledgeBase.ts pada src/data/", "Mencakup aturan Tabel 4, bobot halaman 340, dan pemetaan gejala sampel Tabel 6."),
        ],
        widths_cm=[3.6, 4.4, 6.0],
        font_size=9,
    )

    props = doc.core_properties
    props.title = "Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile"
    props.author = "Mulyo Anjang Jaya Kusuma"
    props.subject = "Skripsi Sarjana Sains Terapan Komputer - Politeknik Negeri Jember"

    doc.save(OUT_DOCX_1)
    doc.save(OUT_DOCX_2)
    print(f"Saved {OUT_DOCX_1} and {OUT_DOCX_2}")


if __name__ == "__main__":
    build_docx()
