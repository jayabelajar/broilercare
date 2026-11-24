from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Ellipse, Polygon


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "diagrams"
OUT.mkdir(parents=True, exist_ok=True)

BLUE = "#2563EB"
BLUE_LIGHT = "#DBEAFE"
NAVY = "#0F172A"
SLATE = "#475569"
GRAY = "#E2E8F0"
GREEN = "#10B981"
ORANGE = "#F59E0B"
RED = "#EF4444"


def canvas(w=12, h=8):
    fig, ax = plt.subplots(figsize=(w, h), dpi=200)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text, fc="white", ec=BLUE, fontsize=9, radius=0.12, lw=1.5):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.04,rounding_size={radius}",
                       facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(p)
    ax.text(x+w/2, y+h/2, text, ha="center", va="center", fontsize=fontsize,
            color=NAVY, wrap=True)
    return p


def arrow(ax, x1, y1, x2, y2, text=None, color=SLATE, style="->"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=1.5,
                                connectionstyle="arc3,rad=0.0"))
    if text:
        ax.text((x1+x2)/2, (y1+y2)/2+0.18, text, ha="center", va="center",
                fontsize=7.5, color=SLATE, bbox=dict(fc="white", ec="none", pad=1))


def save(fig, name):
    fig.tight_layout(pad=0.5)
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", facecolor="white", dpi=240)
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def flowchart_cf():
    fig, ax = canvas(9, 12)
    ax.set_xlim(0, 9); ax.set_ylim(0, 14)
    ax.set_title("Flowchart Metode Certainty Factor", fontsize=15, fontweight="bold", color=NAVY, pad=12)
    vertical = [
        (12.7, "Mulai", BLUE_LIGHT, BLUE, 0.3),
        (11.35, "Input identitas flok dan gejala ayam", "white", BLUE, 0.1),
        (10.0, "Input tingkat keyakinan pengguna\nCF user: 0,2; 0,5; 0,8; 1,0", "white", BLUE, 0.1),
        (8.65, "Ambil relasi gejala–penyakit\ndan CF pakar", "white", BLUE, 0.1),
        (7.3, "Hitung CF evidence = CF pakar × CF user\ndan inisialisasi CF gabungan", "#ECFDF5", GREEN, 0.1),
    ]
    for y,text,fc,ec,r in vertical:
        box(ax, 2.0, y, 5.0, 0.9, text, fc=fc, ec=ec, fontsize=8.5, radius=r)
    for i in range(len(vertical)-1):
        arrow(ax, 4.5, vertical[i][0], 4.5, vertical[i+1][0]+0.9)
    # decision and loop
    y=5.7
    poly = Polygon([[4.5,y+1.0],[7.0,y+0.5],[4.5,y],[2.0,y+0.5]],closed=True,
                   facecolor="#FFF7ED",edgecolor=ORANGE,linewidth=1.5)
    ax.add_patch(poly); ax.text(4.5,y+0.5,"Ada bukti berikutnya\nuntuk penyakit yang sama?",ha="center",va="center",fontsize=8)
    arrow(ax,4.5,7.3,4.5,6.7)
    box(ax,6.65,4.15,2.1,0.95,"Kombinasikan CF\nsecara sekuensial",fc="#ECFDF5",ec=GREEN,fontsize=8)
    arrow(ax,7.0,6.2,7.7,5.1,"Ya")
    arrow(ax,7.7,4.15,7.7,3.65)
    arrow(ax,7.7,3.65,8.55,3.65)
    arrow(ax,8.55,3.65,8.55,6.2)
    arrow(ax,8.55,6.2,7.0,6.2)
    # no branch and final steps
    box(ax,2.0,3.85,5.0,0.9,"Urutkan penyakit berdasarkan CF akhir",fc="white",ec=BLUE,fontsize=8.5)
    arrow(ax,4.5,5.7,4.5,4.75,"Tidak")
    box(ax,2.0,2.45,5.0,0.9,"Tampilkan diagnosis, rincian hitungan,\ndan rekomendasi",fc="white",ec=BLUE,fontsize=8.5)
    arrow(ax,4.5,3.85,4.5,3.35)
    box(ax,2.0,1.05,5.0,0.9,"Simpan riwayat ke SQLite",fc="white",ec=BLUE,fontsize=8.5)
    arrow(ax,4.5,2.45,4.5,1.95)
    box(ax,2.0,-0.35,5.0,0.9,"Selesai",fc=BLUE_LIGHT,ec=BLUE,fontsize=8.5,radius=0.3)
    arrow(ax,4.5,1.05,4.5,0.55)
    ax.set_ylim(-0.7,14)
    save(fig, "flowchart_cf")


def waterfall():
    fig, ax = canvas(12, 7)
    ax.set_title("Model Pengembangan Waterfall", fontsize=15, fontweight="bold", color=NAVY, pad=12)
    labels = [
        ("1", "Analisis\nKebutuhan", "#DBEAFE"),
        ("2", "Perancangan\nSistem", "#E0E7FF"),
        ("3", "Implementasi", "#DCFCE7"),
        ("4", "Integrasi &\nPengujian", "#FEF3C7"),
        ("5", "Pemeliharaan", "#FCE7F3"),
    ]
    for i, (n, label, color) in enumerate(labels):
        x = 0.55 + i*2.15
        y = 7.7 - i*1.35
        box(ax, x, y, 2.0, 1.05, f"{n}\n{label}", fc=color, ec=BLUE, fontsize=9)
        if i < len(labels)-1:
            arrow(ax, x+1.75, y-0.05, x+2.45, y-0.95, "dokumen")
    ax.text(6, 0.6, "Setiap tahap menghasilkan artefak yang menjadi masukan tahap berikutnya.",
            ha="center", fontsize=9, color=SLATE)
    save(fig, "model_waterfall")


def flowchart_research():
    fig, ax = canvas(10, 11)
    ax.set_xlim(0, 10); ax.set_ylim(0, 13)
    ax.set_title("Flowchart Tahapan Penelitian dan Perancangan", fontsize=15, fontweight="bold", color=NAVY, pad=12)
    labels = [
        "Identifikasi masalah peternak broiler",
        "Studi literatur dan audit sumber primer",
        "Inventaris 13 penyakit, 40 kode gejala,\n7 aturan eksplisit, dan 10 sampel historis",
        "Analisis kebutuhan fungsional dan nonfungsional",
        "Perancangan alur diagnosis, DFD, ERD,\ndan antarmuka mobile",
        "Implementasi React Native, TypeScript,\nSQLite, Zustand, dan mesin CF",
        "Pengujian formula, TypeScript, black-box,\ndan reproduksi sampel yang tersedia",
        "Evaluasi keterbatasan dan dokumentasi",
        "Penyusunan laporan penelitian",
    ]
    for i, label in enumerate(labels):
        y = 11.4 - i*1.3
        box(ax, 1.7, y, 6.6, 0.85, label, fc=BLUE_LIGHT if i in (0,8) else "white", fontsize=8.5)
        if i < len(labels)-1:
            arrow(ax, 5, y, 5, y-0.45)
    save(fig, "flowchart_tahapan_penelitian")


def dfd_context():
    fig, ax = canvas(12, 7)
    ax.set_title("DFD Context Diagram BroilerCare", fontsize=15, fontweight="bold", color=NAVY, pad=12)
    box(ax, 0.5, 4.2, 2.4, 1.2, "PETERNAK /\nPENGGUNA", fc=BLUE_LIGHT, fontsize=10)
    box(ax, 4.35, 3.4, 3.3, 2.4, "0\nSISTEM PAKAR\nBROILERCARE", fc="#ECFDF5", ec=GREEN, fontsize=11, radius=0.25)
    box(ax, 9.1, 4.2, 2.4, 1.2, "ADMIN /\nPENGELOLA DATA", fc="#FEF3C7", ec=ORANGE, fontsize=10)
    arrow(ax, 2.9, 4.9, 4.35, 4.9, "akun, data flok, gejala, CF user")
    arrow(ax, 4.35, 4.2, 2.9, 4.2, "hasil, rekomendasi, riwayat")
    arrow(ax, 9.1, 4.9, 7.65, 4.9, "penyakit, gejala, aturan")
    arrow(ax, 7.65, 4.2, 9.1, 4.2, "status data & laporan")
    ax.text(6, 1.1, "Seluruh proses diagnosis berjalan lokal dan tidak bergantung pada API eksternal.",
            ha="center", fontsize=9, color=SLATE)
    save(fig, "dfd_context")


def dfd_level1():
    fig, ax = canvas(13, 9)
    ax.set_xlim(0, 13); ax.set_ylim(0, 10)
    ax.set_title("DFD Level 1 BroilerCare", fontsize=15, fontweight="bold", color=NAVY, pad=12)
    box(ax, 0.25, 7.4, 1.8, 0.9, "Pengguna", fc=BLUE_LIGHT)
    procs = [
        (2.8, 8.2, "1.0\nAutentikasi"), (5.6, 8.2, "2.0\nKelola Profil"),
        (2.8, 5.4, "3.0\nKonsultasi"), (5.6, 5.4, "4.0\nHitung CF"),
        (8.4, 5.4, "5.0\nKelola Hasil"), (8.4, 8.2, "6.0\nKatalog Penyakit"),
    ]
    for x,y,t in procs: box(ax,x,y,2.0,1.0,t,fc="white")
    stores = [
        (1.1, 1.4, "D1 Users"), (3.9, 1.4, "D2 Knowledge Base"),
        (6.7, 1.4, "D3 Diagnosis History"), (9.5, 1.4, "D4 Notifications"),
    ]
    for x,y,t in stores:
        ax.add_patch(Rectangle((x,y),2.0,0.7,facecolor="#F8FAFC",edgecolor=SLATE,lw=1.5))
        ax.text(x+1,y+0.35,t,ha="center",va="center",fontsize=8)
    arrow(ax,2.05,7.9,2.8,8.65,"kredensial")
    arrow(ax,2.05,7.6,2.8,5.9,"flok & gejala")
    arrow(ax,4.8,5.9,5.6,5.9,"CF user")
    arrow(ax,7.6,5.9,8.4,5.9,"peringkat penyakit")
    arrow(ax,10.4,5.4,11.7,7.3,"hasil & saran")
    arrow(ax,3.8,8.2,2.1,2.1,"data akun")
    arrow(ax,6.6,5.4,4.9,2.1,"aturan & bobot")
    arrow(ax,9.4,5.4,7.7,2.1,"simpan riwayat")
    arrow(ax,10.3,5.4,10.5,2.1,"notifikasi")
    arrow(ax,8.4,8.7,4.9,2.1,"data penyakit")
    save(fig, "dfd_level_1")


def erd():
    fig, ax = canvas(14, 10)
    ax.set_xlim(0, 14); ax.set_ylim(0, 11)
    ax.set_title("Entity Relationship Diagram BroilerCare", fontsize=15, fontweight="bold", color=NAVY, pad=12)
    entities = {
        "USERS": (0.3, 7.5, ["PK id", "name", "farm_name", "email", "password", "avatar"]),
        "DIAGNOSIS_HISTORY": (4.7, 7.0, ["PK id", "FK user_id", "FK primary_disease_id", "date/time", "confidence_score", "cage_name", "chicken_age", "population_count"]),
        "DISEASES": (9.8, 7.5, ["PK id", "code", "name", "description", "treatment", "prevention", "risk_level"]),
        "SYMPTOMS": (0.3, 2.0, ["PK id", "code", "name", "category", "source_reference"]),
        "DIAGNOSTIC_RULES": (4.7, 2.0, ["PK id", "FK disease_id", "FK symptom_id", "mb", "md", "cf_expert", "validation_status"]),
        "DIAGNOSIS_RESULTS": (9.8, 2.0, ["PK id", "FK diagnosis_id", "FK disease_id", "cf_score", "rank"]),
    }
    dims = {}
    for name,(x,y,attrs) in entities.items():
        w=3.5; h=0.55+0.38*len(attrs)
        ax.add_patch(Rectangle((x,y),w,h,facecolor="white",edgecolor=BLUE,lw=1.5))
        ax.add_patch(Rectangle((x,y+h-0.55),w,0.55,facecolor=BLUE_LIGHT,edgecolor=BLUE,lw=1.5))
        ax.text(x+w/2,y+h-0.275,name,ha="center",va="center",fontsize=8.5,fontweight="bold")
        for i,a in enumerate(attrs): ax.text(x+0.12,y+h-0.88-0.38*i,a,fontsize=7.2,va="center")
        dims[name]=(x,y,w,h)
    # cardinality labels and connectors
    arrow(ax,3.8,9.0,4.7,9.0,"1 : N",style="-")
    arrow(ax,8.2,9.0,9.8,9.0,"N : 1",style="-")
    arrow(ax,3.8,3.3,4.7,3.3,"1 : N",style="-")
    arrow(ax,8.2,3.3,9.8,3.3,"N : 1",style="-")
    arrow(ax,6.45,7.0,6.45,4.8,"1 : N",style="-")
    arrow(ax,11.55,7.5,11.55,4.7,"1 : N",style="-")
    ax.text(6.45,5.8,"riwayat–hasil",ha="center",fontsize=7,color=SLATE,bbox=dict(fc="white",ec="none"))
    save(fig, "erd_broilercare")


def architecture():
    fig, ax = canvas(12, 8)
    ax.set_title("Arsitektur Aplikasi Offline-First BroilerCare", fontsize=15, fontweight="bold", color=NAVY, pad=12)
    layers = [
        (8.1, "Presentation Layer", "Screens, Components, Navbar, Modal", "#DBEAFE"),
        (6.3, "Application State", "Zustand diagnosisStore", "#E0E7FF"),
        (4.5, "Domain Layer", "Certainty Factor Engine", "#DCFCE7"),
        (2.7, "Data Access Layer", "db.ts dan knowledgeBase.ts", "#FEF3C7"),
        (0.9, "Local Persistence", "SQLite: users, history, notifications", "#FCE7F3"),
    ]
    for y,title,desc,color in layers:
        box(ax,1.3,y,9.4,1.15,f"{title}\n{desc}",fc=color,ec=BLUE,fontsize=10)
    for i in range(len(layers)-1): arrow(ax,6,layers[i][0],6,layers[i+1][0]+1.15,"data / event")
    save(fig, "arsitektur_offline_first")


if __name__ == "__main__":
    flowchart_cf()
    waterfall()
    flowchart_research()
    dfd_context()
    dfd_level1()
    erd()
    architecture()
    print(f"Generated diagrams in {OUT}")
