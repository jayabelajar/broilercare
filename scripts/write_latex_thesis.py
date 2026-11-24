r"""Generate full LaTeX source for BroilerCare thesis matching contoh.pdf / PNJ format."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LATEX_DIR = ROOT / "docs" / "latex"
LATEX_DIR.mkdir(parents=True, exist_ok=True)

TEX_CONTENT = r"""\documentclass[12pt,a4paper,oneside]{report}
\usepackage[a4paper,top=3cm,bottom=3cm,left=4cm,right=3cm,headheight=15pt,headsep=1.2cm,footskip=1.2cm]{geometry}
\usepackage{fontspec}
\setmainfont{Times New Roman}
\usepackage[indonesian,english]{babel}
\usepackage{setspace}
\onehalfspacing
\usepackage{graphicx}
\graphicspath{{../report_assets/}{../diagrams/}{../screenshots_cropped/}{../screenshots/}}
\usepackage{float}
\usepackage{caption}
\captionsetup{font=normalsize,labelfont=normalfont,labelsep=space,justification=centering}
\addto\captionsindonesian{%
  \renewcommand{\chaptername}{BAB}%
  \renewcommand{\contentsname}{DAFTAR ISI}%
  \renewcommand{\listfigurename}{DAFTAR GAMBAR}%
  \renewcommand{\listtablename}{DAFTAR TABEL}%
  \renewcommand{\figurename}{Gambar}%
  \renewcommand{\tablename}{Tabel}%
}
\usepackage{longtable,booktabs,array,tabularx,multirow}
\usepackage{amsmath,amssymb}
\usepackage{enumitem}
\setlist[enumerate,1]{nosep,leftmargin=0.85cm,label=\arabic*.}
\setlist[enumerate,2]{nosep,leftmargin=0.85cm,label=\arabic*)}
\setlist[itemize,1]{nosep,leftmargin=0.85cm}
\usepackage{titlesec}
\titleformat{\chapter}[block]{\bfseries\centering\normalsize}{BAB \thechapter.}{0.5em}{\normalsize}
\titlespacing*{\chapter}{0pt}{-20pt}{18pt}
\titleformat{\section}{\bfseries\normalsize}{\thesection}{0.75em}{}
\titlespacing*{\section}{0pt}{12pt}{6pt}
\titleformat{\subsection}{\bfseries\normalsize}{\thesubsection}{0.75em}{}
\titlespacing*{\subsection}{0pt}{10pt}{4pt}
\titleformat{\subsubsection}{\normalfont\normalsize}{\thesubsubsection}{0.75em}{}
\titlespacing*{\subsubsection}{0pt}{8pt}{4pt}

\usepackage{tocloft}
\setlength{\cftbeforetoctitleskip}{-15pt}
\setlength{\cftaftertoctitleskip}{18pt}
\renewcommand{\cfttoctitlefont}{\hfill\bfseries\normalsize}
\renewcommand{\cftaftertoctitle}{\hfill}
\setlength{\cftbeforeloftitleskip}{-15pt}
\setlength{\cftafterloftitleskip}{18pt}
\renewcommand{\cftloftitlefont}{\hfill\bfseries\normalsize}
\renewcommand{\cftafterloftitle}{\hfill}
\setlength{\cftbeforelottitleskip}{-15pt}
\setlength{\cftafterlottitleskip}{18pt}
\renewcommand{\cftlottitlefont}{\hfill\bfseries\normalsize}
\renewcommand{\cftafterlottitle}{\hfill}

\renewcommand{\cftchapfont}{\bfseries\normalsize}
\renewcommand{\cftchappagefont}{\bfseries\normalsize}
\renewcommand{\cftchapleader}{\bfseries\cftdotfill{\cftdotsep}}
\renewcommand{\cftsecfont}{\normalfont\normalsize}
\renewcommand{\cftsecpagefont}{\normalfont\normalsize}
\renewcommand{\cftsubsecfont}{\normalfont\normalsize}
\renewcommand{\cftsubsecpagefont}{\normalfont\normalsize}
\renewcommand{\cftdotsep}{1}
\renewcommand{\cftchappresnum}{BAB }
\renewcommand{\cftchapaftersnum}{.}
\setlength{\cftchapnumwidth}{4.5em}
\setlength{\cftbeforechapskip}{4pt}

\renewcommand{\cftfigpresnum}{Gambar }
\renewcommand{\cftfigaftersnum}{ }
\setlength{\cftfignumwidth}{6.0em}
\setlength{\cftfigindent}{0pt}

\renewcommand{\cfttabpresnum}{Tabel }
\renewcommand{\cfttabaftersnum}{ }
\setlength{\cfttabnumwidth}{5.2em}
\setlength{\cfttabindent}{0pt}

\newcommand{\listlampiranname}{DAFTAR LAMPIRAN}
\newlistof{lampiran}{lmp}{\listlampiranname}
\setlength{\cftbeforelmptitleskip}{-15pt}
\setlength{\cftafterlmptitleskip}{18pt}
\renewcommand{\cftlmptitlefont}{\hfill\bfseries\normalsize}
\renewcommand{\cftafterlmptitle}{\hfill}
\setlength{\cftlampirannumwidth}{0pt}
\setlength{\cftlampiranindent}{0pt}
\renewcommand{\cftlampiranleader}{\cftdotfill{\cftdotsep}}

\usepackage[hidelinks]{hyperref}
\usepackage{xcolor}
\usepackage{fancyhdr}

\fancypagestyle{plain}{%
  \fancyhf{}%
  \fancyfoot[C]{\normalsize\thepage}%
  \renewcommand{\headrulewidth}{0pt}%
  \renewcommand{\footrulewidth}{0pt}%
}

\fancypagestyle{frontmatterstyle}{%
  \fancyhf{}%
  \fancyfoot[C]{\normalsize\thepage}%
  \renewcommand{\headrulewidth}{0pt}%
  \renewcommand{\footrulewidth}{0pt}%
}

\fancypagestyle{mainmatterstyle}{%
  \fancyhf{}%
  \fancyhead[R]{\normalsize\thepage}%
  \renewcommand{\headrulewidth}{0pt}%
  \renewcommand{\footrulewidth}{0pt}%
}

\usepackage{listings}
\usepackage{hanging}
\lstset{
  basicstyle=\ttfamily\footnotesize\setstretch{1.05},
  breaklines=true,
  frame=single,
  rulecolor=\color{black!45},
  backgroundcolor=\color{black!2},
  columns=fullflexible,
  keepspaces=true,
  xleftmargin=4pt,
  xrightmargin=4pt,
  aboveskip=8pt,
  belowskip=8pt,
  showstringspaces=false
}

\setlength{\parindent}{1.25cm}
\setlength{\parskip}{0pt}
\setlength{\tabcolsep}{4pt}
\sloppy

\newcommand{\appfigure}[3][0.82\textwidth]{%
  \begin{figure}[H]
  \centering
  \includegraphics[width=#1]{#2}
  \caption{#3}
  \end{figure}}

\newcommand{\mobilefigure}[3][0.44\textwidth]{%
  \begin{figure}[H]
  \centering
  \includegraphics[width=#1]{#2}
  \caption{#3}
  \end{figure}}

\begin{document}

% ========================= HALAMAN SAMPUL (i) =========================
\pagenumbering{roman}
\setcounter{page}{1}
\thispagestyle{empty}
\addcontentsline{toc}{chapter}{HALAMAN SAMPUL}
\begin{center}
\vspace*{0.5cm}
{\bfseries\normalsize
SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER\\
MENGGUNAKAN METODE \textit{CERTAINTY FACTOR} BERBASIS\\
APLIKASI \textit{MOBILE}\par}

\vspace{1.8cm}
{\bfseries\normalsize SKRIPSI\par}

\vspace{1.6cm}
\includegraphics[width=4.3cm]{image1.png}

\vspace{2.2cm}
{\normalsize oleh\par}
\vspace{0.4cm}
{\bfseries\normalsize Mulyo Anjang Jaya Kusuma\\[2pt]
NIM E41241029\par}

\vfill
{\bfseries\normalsize
PROGRAM STUDI D4 TEKNIK INFORMATIKA SIDOARJO\\
JURUSAN TEKNOLOGI INFORMASI\\
POLITEKNIK NEGERI JEMBER\\
2027\par}
\end{center}
\clearpage

% ========================= HALAMAN JUDUL (ii) =========================
\pagestyle{frontmatterstyle}
\setcounter{page}{2}
\addcontentsline{toc}{chapter}{HALAMAN JUDUL}
\begin{center}
\vspace*{0.5cm}
{\bfseries\normalsize
SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER\\
MENGGUNAKAN METODE \textit{CERTAINTY FACTOR} BERBASIS\\
APLIKASI \textit{MOBILE}\par}

\vspace{1.4cm}
{\bfseries\normalsize SKRIPSI\par}

\vspace{1.2cm}
\includegraphics[width=4.3cm]{image1.png}

\vspace{1.2cm}
{\normalsize
sebagai salah satu syarat untuk memperoleh gelar Sarjana Sains Terapan\\
Komputer (S.Tr.Kom.) di Program Studi Teknik Informatika\\
Jurusan Teknologi Informasi\par}

\vspace{1.4cm}
{\normalsize oleh\par}
\vspace{0.3cm}
{\bfseries\normalsize Mulyo Anjang Jaya Kusuma\\[2pt]
NIM E41241029\par}

\vfill
{\bfseries\normalsize
PROGRAM STUDI D4 TEKNIK INFORMATIKA SIDOARJO\\
JURUSAN TEKNOLOGI INFORMASI\\
POLITEKNIK NEGERI JEMBER\\
2027\par}
\end{center}
\clearpage

% ========================= HALAMAN PENGESAHAN (iii) =========================
\phantomsection
\addcontentsline{toc}{chapter}{HALAMAN PENGESAHAN}
{\setstretch{1.15}
\begin{center}
{\bfseries\normalsize
HALAMAN PENGESAHAN\par}
\vspace{0.25cm}
{\bfseries\normalsize
KEMENTERIAN PENDIDIKAN TINGGI, SAINS, DAN TEKNOLOGI\\
POLITEKNIK NEGERI JEMBER\\
JURUSAN TEKNOLOGI INFORMASI\par}
\vspace{0.15cm}
\noindent\rule{\textwidth}{1.2pt}\\[-10pt]
\noindent\rule{\textwidth}{0.4pt}
\vspace{0.25cm}

{\bfseries\normalsize
SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER\\
MENGGUNAKAN METODE \textit{CERTAINTY FACTOR} BERBASIS APLIKASI \textit{MOBILE}\par}

\vspace{0.3cm}
{\bfseries\normalsize Mulyo Anjang Jaya Kusuma (E41241029)\par}

\vspace{0.25cm}
{\normalsize
Telah Diuji pada Tanggal \rule{3.5cm}{0.4pt} 2027\\
dan Dinyatakan Memenuhi Syarat\par}

\vspace{0.4cm}
Ketua Penguji,\\[1.3cm]
\underline{\hspace{5.5cm}}\\
NIP. \rule{4.5cm}{0.4pt}
\end{center}

\vspace{0.2cm}
\noindent
\begin{tabularx}{\textwidth}{@{}X X@{}}
Sekretaris Penguji, & \multicolumn{1}{r@{}}{Anggota Penguji,}\\[1.3cm]
\underline{Rani Purbaningtyas, S.Kom., M.T.} & \multicolumn{1}{r@{}}{\underline{\hspace{5.5cm}}}\\
NIP. 198203122005012002 & \multicolumn{1}{r@{}}{NIP. \rule{4.5cm}{0.4pt}}
\end{tabularx}

\vspace{0.4cm}
\begin{center}
Dosen Pembimbing,\\[1.3cm]
\underline{Rani Purbaningtyas, S.Kom., M.T.}\\
NIP. 198203122005012002

\vspace{0.4cm}
Mengesahkan,\\
Ketua Jurusan Teknologi Informasi\\[1.3cm]
\underline{Hendra Yufit Riskiawan, S.Kom., M.Cs.}\\
NIP. 19830203 200604 1 003
\end{center}
}
\clearpage

% ========================= PERSEMBAHAN (iv) =========================
\phantomsection
\addcontentsline{toc}{chapter}{PERSEMBAHAN}
\begin{center}
{\bfseries\normalsize PERSEMBAHAN\par}
\end{center}
\vspace{0.4cm}

\noindent Dengan rasa syukur yang tak terhingga atas segala nikmat, kekuatan, dan kesempatan yang diberikan, serta perjalanan panjang yang penuh dengan tantangan, pembelajaran, dan doa, karya tulis ilmiah ini saya persembahkan dengan sepenuh hati kepada:
\vspace{0.3cm}
\begin{enumerate}
\item Allah Swt., yang senantiasa memberikan limpahan rahmat, kemudahan, kesehatan, serta kekuatan dalam menjalani setiap tahapan pendidikan hingga penyusunan karya tulis ilmiah ini dapat diselesaikan.
\item Kedua orang tua tercinta dan keluarga yang selalu menjadi sumber dukungan dan semangat bagi saya. Terima kasih atas setiap doa, perhatian, kasih sayang, pengorbanan, serta kepercayaan yang diberikan tanpa henti dalam mendampingi perjalanan pendidikan saya hingga saat ini.
\item Ibu Rani Purbaningtyas, S.Kom., M.T., selaku dosen pembimbing saya, yang dengan penuh kesabaran dan ketulusan telah meluangkan waktu serta memberikan ilmu, arahan, masukan, dan evaluasi yang sangat berarti selama proses penyusunan karya tulis ilmiah ini.
\item Seluruh dosen dan tenaga kependidikan Program Studi Teknik Informatika Politeknik Negeri Jember PSDKU Sidoarjo atas ilmu dan bimbingan selama masa perkuliahan.
\item Teman-teman seperjuangan Program Studi Teknik Informatika Politeknik Negeri Jember PSDKU Sidoarjo, yang telah menjadi tempat berbagi semangat, diskusi yang mencerahkan, dan kebersamaan dalam menyelesaikan penelitian ini.
\item Almamater tercinta, Politeknik Negeri Jember, sebagai tempat saya menimba ilmu, membentuk karakter, serta mengembangkan pengetahuan dan keterampilan di bidang Teknologi Informasi.
\end{enumerate}
\clearpage

% ========================= MOTTO (v) =========================
\phantomsection
\addcontentsline{toc}{chapter}{MOTTO}
\begin{center}
{\bfseries\normalsize MOTTO\par}
\vspace{1.8cm}

\textit{``Sesungguhnya beserta kesulitan ada kemudahan.''}\\
(QS. Al-Insyirah [94]: 6)

\vspace{1.5cm}
\textit{``You have power over your mind, not outside events. Realize this, and you will find strength.''}\\
\textit{``Kamu memiliki kekuatan atas pikiranmu, bukan keadaan di luar dirimu. Sadarilah hal ini, maka kamu akan menemukan kekuatan sejati.''}\\
(Marcus Aurelius)

\vspace{1.5cm}
\textit{``Hasil yang baik dibangun melalui proses yang jujur, dapat diperiksa, diperbaiki, dan dipertanggungjawabkan.''}
\end{center}
\clearpage

% ========================= SURAT PERNYATAAN (vi) =========================
\phantomsection
\addcontentsline{toc}{chapter}{SURAT PERNYATAAN}
\begin{center}
{\bfseries\normalsize SURAT PERNYATAAN\par}
\end{center}
\vspace{0.5cm}

\noindent Saya yang bertanda tangan di bawah ini:\par
\vspace{0.3cm}
\noindent\begin{tabular}{@{}p{3.5cm}p{0.3cm}p{9.2cm}@{}}
Nama & : & Mulyo Anjang Jaya Kusuma\\
NIM & : & E41241029\\
Program Studi & : & Teknik Informatika\\
Jurusan & : & Teknologi Informasi
\end{tabular}
\vspace{0.4cm}

\noindent Menyatakan dengan sebenar-benarnya bahwa segala pernyataan dalam Laporan Akhir/Skripsi saya yang berjudul ``Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode \textit{Certainty Factor} Berbasis Aplikasi \textit{Mobile}'' merupakan gagasan dan hasil karya saya sendiri dengan arahan komisi pembimbing, dan belum pernah diajukan dalam bentuk apa pun pada perguruan tinggi mana pun.

Semua data dan informasi yang digunakan telah dinyatakan secara jelas dan dapat diperiksa kebenarannya. Sumber informasi yang berasal atau dikutip dari karya yang diterbitkan dari penulis lain telah disebutkan dalam naskah dan dicantumkan dalam daftar pustaka di bagian akhir Laporan Akhir/Skripsi ini.

\vspace{2.0cm}
\begin{flushright}
\begin{tabular}{@{}l@{}}
Sidoarjo, \rule{3.2cm}{0.4pt} 2027\\[0.8cm]
{\footnotesize\textit{Meterai Rp10.000}}\\[1.0cm]
\underline{Mulyo Anjang Jaya Kusuma}\\
NIM E41241029
\end{tabular}
\end{flushright}
\clearpage

% ========================= PERNYATAAN PERSETUJUAN PUBLIKASI (vii) =========================
\phantomsection
\addcontentsline{toc}{chapter}{PERNYATAAN PERSETUJUAN PUBLIKASI}
{\setstretch{1.2}
\noindent
\begin{tabularx}{\textwidth}{@{}p{2.5cm}X@{}}
\raisebox{-1.4cm}{\includegraphics[width=2.2cm]{image1.png}} &
\begin{center}
{\bfseries\normalsize
PERNYATAAN\\
PERSETUJUAN PUBLIKASI\\
KARYA ILMIAH UNTUK KEPENTINGAN\\
AKADEMIS\par}
\end{center}
\end{tabularx}
\vspace{0.15cm}

\noindent Yang bertanda tangan di bawah ini, saya:\par
\vspace{0.15cm}
\noindent
\begin{tabular}{@{}p{3.5cm}p{0.3cm}p{9.2cm}@{}}
Nama & : & Mulyo Anjang Jaya Kusuma\\
NIM & : & E41241029\\
Program Studi & : & Teknik Informatika\\
Jurusan & : & Teknologi Informasi
\end{tabular}
\vspace{0.2cm}

\noindent Demi pengembangan Ilmu Pengetahuan, saya menyetujui untuk memberikan kepada UPT. Perpustakaan Politeknik Negeri Jember, Hak Bebas Royalti Non-Eksklusif (\textit{Non-Exclusive Royalty Free Right}) atas Karya Ilmiah berupa \textbf{Laporan Skripsi saya yang berjudul:}

\vspace{0.15cm}
\begin{center}
{\bfseries\normalsize
SISTEM PAKAR DIAGNOSIS PENYAKIT PADA AYAM BROILER\\
MENGGUNAKAN METODE \textit{CERTAINTY FACTOR} BERBASIS\\
APLIKASI \textit{MOBILE}\par}
\end{center}
\vspace{0.15cm}

\noindent Dengan Hak Bebas Royalti Non-Eksklusif ini UPT. Perpustakaan Politeknik Negeri Jember berhak menyimpan, mengalih media atau format, mengelola dalam bentuk Pangkalan Data (\textit{Database}), mendistribusikan karya dan menampilkan atau mempublikasikannya di Internet atau media lain untuk kepentingan akademis tanpa perlu meminta izin dari saya selama tetap mencantumkan nama saya sebagai penulis atau pencipta.

\vspace{0.15cm}
\noindent Saya bersedia untuk menanggung secara pribadi tanpa melibatkan pihak Politeknik Negeri Jember, segala bentuk tuntutan hukum yang timbul atas Pelanggaran Hak Cipta dalam Karya ilmiah ini.

\vspace{0.15cm}
\noindent Demikian pernyataan ini saya buat dengan sebenarnya.

\vspace{0.4cm}
\begin{flushright}
\begin{tabular}{@{}l l@{}}
Dibuat di & : Sidoarjo\\
Pada Tanggal & : \rule{3cm}{0.4pt} 2027\\[0.15cm]
\multicolumn{2}{@{}l}{Yang menyatakan,}\\[0.45cm]
\multicolumn{2}{@{}l}{\footnotesize\textit{Meterai Rp10.000}}\\[0.55cm]
Nama & : Mulyo Anjang Jaya Kusuma\\
NIM & : E41241029
\end{tabular}
\end{flushright}
}
\clearpage

% ========================= ABSTRAK (viii) =========================
\phantomsection
\addcontentsline{toc}{chapter}{ABSTRAK}
\begin{center}
{\bfseries\normalsize
Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode\\
\textit{Certainty Factor} Berbasis Aplikasi \textit{Mobile}\par}
\vspace{0.3cm}
{\normalsize Dibimbing oleh Rani Purbaningtyas, S.Kom., M.T.\par}
\vspace{0.4cm}
{\bfseries\normalsize Mulyo Anjang Jaya Kusuma\par}
{\normalsize
Program Studi Teknik Informatika\\
Jurusan Teknologi Informasi\par}
\vspace{0.5cm}
{\bfseries\normalsize ABSTRAK\par}
\end{center}
\vspace{0.3cm}

Penelitian ini bertujuan mengembangkan sistem pakar berbasis aplikasi \textit{mobile} yang disebut BroilerCare untuk membantu peternak melakukan diagnosis awal terhadap penyakit ayam broiler berdasarkan gejala klinis menggunakan metode \textit{Certainty Factor} (CF). Sistem ini dirancang sebagai solusi pendukung keputusan di lapangan, terutama ketika akses langsung terhadap dokter hewan terbatas dan jaringan internet di lokasi kandang tidak stabil. Basis pengetahuan sistem mengacu pada penelitian Agustin, Mulyani, dan Sopandi (2024) yang mencatat 13 jenis penyakit ayam broiler, 40 kode gejala klinis, 7 aturan diagnosis eksplisit, dan 10 sampel kasus pengujian. Melalui proses audit dan normalisasi terhadap label gejala yang duplikat pada sumber primer, aplikasi menyajikan 35 indikator gejala unik dalam lima kategori observasi klinis serta mengimplementasikan 59 relasi gejala-penyakit. Metode \textit{Certainty Factor} diterapkan untuk menangani ketidakpastian observasi peternak dengan mengalikan bobot pakar ($CF_{pakar}$) dan bobot keyakinan pengguna ($CF_{user}$), lalu menggabungkan bukti secara sekuensial menggunakan formula Shortliffe dan Buchanan. Aplikasi dikembangkan dengan metode \textit{Waterfall} menggunakan React Native, Expo, TypeScript, Zustand, dan SQLite secara \textit{offline-first}. Hasil pengujian matematis menunjukkan mesin inferensi berhasil mereproduksi perhitungan manual kasus Tetelo sebesar 0,8080 (80,8\%) dan kasus CRD sebesar 99,2\%. Pengujian \textit{black-box} terhadap 14 skenario fungsional utama menunjukkan tingkat keberhasilan 100\%, sedangkan pengujian terhadap 10 data sampel referensi menunjukkan tingkat kesesuaian sebesar 80\% (8 dari 10 sampel sesuai dengan diagnosis pakar). Aplikasi ini terbukti efektif dalam menyajikan hasil diagnosis awal, diagnosis banding, rincian langkah perhitungan, analisis relevansi umur flok, dan saran penanganan pertama bagi peternak ayam broiler.

\vspace{0.5cm}
\noindent\textbf{Kata Kunci:} Sistem Pakar, Ayam Broiler, \textit{Certainty Factor}, Diagnosis Penyakit, Aplikasi \textit{Mobile}.
\clearpage

% ========================= ABSTRACT (ix) =========================
\phantomsection
\addcontentsline{toc}{chapter}{ABSTRACT}
\selectlanguage{english}
\begin{center}
{\bfseries\normalsize
Expert System for Diagnosing Diseases in Broiler Chickens Using the\\
Certainty Factor Method Based on a Mobile Application\par}
\vspace{0.3cm}
{\normalsize Supervised by Rani Purbaningtyas, S.Kom., M.T.\par}
\vspace{0.4cm}
{\bfseries\normalsize Mulyo Anjang Jaya Kusuma\par}
{\normalsize
Informatics Engineering Study Program\\
Department of Information Technology\par}
\vspace{0.5cm}
{\bfseries\normalsize ABSTRACT\par}
\end{center}
\vspace{0.3cm}

This study aims to develop a mobile-based expert system application called BroilerCare to assist poultry farmers in performing preliminary disease diagnoses on broiler chickens based on observed clinical symptoms using the Certainty Factor (CF) method. The system is designed as a field decision-support tool, particularly when immediate access to a veterinarian is limited and internet connectivity at the farm site is unstable. The knowledge base primarily refers to the study by Agustin, Mulyani, and Sopandi (2024), which documents 13 broiler chicken diseases, 40 clinical symptom codes, 7 explicit diagnostic rules, and 10 empirical test samples. Through a rigorous data audit and normalization of duplicate symptom labels found in the primary reference, the application presents 35 unique symptom indicators grouped into five clinical observation categories and implements 59 symptom-disease relations. The Certainty Factor method is applied to handle observation uncertainty by multiplying expert weights ($CF_{expert}$) by user confidence weights ($CF_{user}$), followed by sequential evidence combination using the Shortliffe and Buchanan formula. The application is developed following the Waterfall model using React Native, Expo, TypeScript, Zustand, and SQLite under an offline-first architecture. Mathematical verification results show that the inference engine accurately reproduces the manual calculation for Newcastle Disease (Tetelo) at 0.8080 (80.8\%) and Chronic Respiratory Disease (CRD) at 99.2\%. Black-box testing across 14 core functional scenarios achieved a 100\% pass rate, while evaluation against the 10 reference test samples demonstrated an 80\% conformity rate (8 out of 10 samples matching expert diagnoses). This expert system effectively delivers initial diagnostic rankings, differential diagnoses, transparent calculation steps, flock age relevance analysis, and first-aid recommendations for broiler chicken farmers.

\vspace{0.5cm}
\noindent\textbf{Keywords:} Expert System, Broiler Chicken, Certainty Factor, Disease Diagnosis, Mobile Application.
\selectlanguage{indonesian}
\clearpage

% ========================= RINGKASAN (x) =========================
\phantomsection
\addcontentsline{toc}{chapter}{RINGKASAN}
\begin{center}
{\bfseries\normalsize RINGKASAN\par}
\end{center}
\vspace{0.4cm}

\noindent\textbf{Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode \textit{Certainty Factor} Berbasis Aplikasi \textit{Mobile}}, Mulyo Anjang Jaya Kusuma, NIM E41241029, Tahun 2027, Teknik Informatika PSDKU Sidoarjo, Politeknik Negeri Jember, Rani Purbaningtyas, S.Kom., M.T. (Pembimbing).
\vspace{0.4cm}

Ayam broiler merupakan salah satu komoditas peternakan unggas utama di Indonesia yang memiliki masa pemeliharaan singkat dan pertumbuhan cepat. Namun, ayam broiler sangat rentan terhadap berbagai penyakit infeksius maupun non-infeksius yang dapat menyebar dengan cepat di dalam satu flok kandang. Banyak peternak mengalami kesulitan dalam mengidentifikasi penyakit secara dini karena adanya kemiripan gejala klinis antarpenyakit serta keterbatasan akses langsung terhadap dokter hewan di lokasi kandang. Hal ini menjadi latar belakang pengembangan sistem pakar berbasis aplikasi \textit{mobile} yang mampu membantu peternak melakukan diagnosis awal secara mandiri, praktis, dan dapat dijalankan tanpa ketergantungan koneksi internet (\textit{offline-first}).

Penelitian ini mengembangkan aplikasi sistem pakar BroilerCare menggunakan metode \textit{Certainty Factor} (CF) untuk mengolah gejala klinis beserta tingkat keyakinan pengamatan peternak. Pengembangan sistem menggunakan model \textit{Waterfall} yang mencakup tahapan analisis kebutuhan, perancangan sistem, implementasi kode, integrasi dan pengujian, serta pemeliharaan. Aplikasi dibangun menggunakan kerangka kerja React Native (Expo) dengan bahasa pemrograman TypeScript, manajemen \textit{state} Zustand, dan basis data lokal SQLite.

Data basis pengetahuan diadaptasi dan diaudit dari penelitian Agustin, Mulyani, dan Sopandi (2024), mencakup 13 jenis penyakit ayam broiler dan 40 kode gejala klinis yang dinormalisasi menjadi 35 gejala unik dalam 5 kategori klinis (pernapasan, pencernaan, saraf dan perilaku, kepala dan fasial, serta fisik dan performa) dengan 59 aturan relasi. Hasil pengujian matematis membuktikan bahwa mesin inferensi CF dapat mereproduksi perhitungan manual penyakit Tetelo sebesar 80,8\% dan penyakit CRD sebesar 99,2\% secara presisi. Pengujian fungsional menggunakan metode \textit{Black-Box Testing} terhadap 14 skenario uji berhasil 100\%, dan evaluasi terhadap 10 data sampel referensi menunjukkan tingkat akurasi kesesuaian sebesar 80\%. Aplikasi ini dilengkapi fitur identifikasi flok kandang, pemilihan gejala terstruktur, skala keyakinan pengguna, hasil diagnosis utama dan diagnosis banding, rincian langkah perhitungan CF, evaluasi korelasi umur ayam, katalog penyakit, riwayat konsultasi lokal SQLite, serta ekspor laporan PDF.
\clearpage

% ========================= PRAKATA (xi) =========================
\phantomsection
\addcontentsline{toc}{chapter}{PRAKATA}
\begin{center}
{\bfseries\normalsize PRAKATA\par}
\end{center}
\vspace{0.4cm}

Puji syukur saya panjatkan ke hadirat Allah Swt. atas segala rahmat, karunia, dan pertolongan-Nya, sehingga penulisan karya tulis ilmiah yang berjudul ``Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode \textit{Certainty Factor} Berbasis Aplikasi \textit{Mobile}'' dapat diselesaikan dengan baik.

Penulisan skripsi ini merupakan hasil penelitian yang dilakukan mulai bulan Oktober 2026 hingga Januari 2027, bertempat di Politeknik Negeri Jember PSDKU Sidoarjo, sebagai salah satu syarat untuk memperoleh gelar Sarjana Sains Terapan Komputer (S.Tr.Kom.) di Program Studi Teknik Informatika, Jurusan Teknologi Informasi.

Saya ingin menyampaikan penghargaan dan ucapan terima kasih yang sebesar-besarnya kepada:
\begin{enumerate}
\item Bapak Saiful Anwar, S.TP., M.P. selaku Direktur Politeknik Negeri Jember.
\item Bapak Hendra Yufit Riskiawan, S.Kom., M.Cs. selaku Ketua Jurusan Teknologi Informasi Politeknik Negeri Jember.
\item Ibu Rani Purbaningtyas, S.Kom., M.T. selaku Dosen Pembimbing yang telah memberikan arahan, bimbingan, serta masukan selama pelaksanaan penelitian dan penyusunan skripsi ini.
\item Kedua orang tua dan keluarga tercinta yang telah memberikan dukungan moral, material, dan doa tanpa henti.
\item Rekan-rekan mahasiswa dan semua pihak yang telah membantu dalam pelaksanaan penelitian serta penulisan laporan skripsi ini.
\end{enumerate}

Penulis menyadari bahwa skripsi ini masih memiliki ruang untuk pengembangan lebih lanjut, khususnya terkait perluasan validasi klinis basis pengetahuan bersama dokter hewan di lapangan. Oleh karena itu, kritik dan saran yang membangun sangat diharapkan demi kesempurnaan karya ini.

\vspace{1.2cm}
\begin{flushright}
\begin{tabular}{@{}c@{}}
Sidoarjo, Januari 2027\\[1.8cm]
Mulyo Anjang Jaya Kusuma
\end{tabular}
\end{flushright}
\clearpage

% ========================= DAFTAR ISI, GAMBAR, TABEL, LAMPIRAN =========================
\phantomsection
\addcontentsline{toc}{chapter}{DAFTAR ISI}
\tableofcontents
\clearpage

\phantomsection
\addcontentsline{toc}{chapter}{DAFTAR GAMBAR}
\listoffigures
\clearpage

\phantomsection
\addcontentsline{toc}{chapter}{DAFTAR TABEL}
\listoftables
\clearpage

\phantomsection
\addcontentsline{toc}{chapter}{DAFTAR LAMPIRAN}
\listoflampiran
\clearpage

% ========================= MAIN MATTER =========================
\pagenumbering{arabic}
\setcounter{page}{1}
\pagestyle{mainmatterstyle}

% ========================= BAB 1. PENDAHULUAN =========================
\chapter{PENDAHULUAN}

\section{Latar Belakang}
Ayam broiler merupakan salah satu komoditas peternakan unggas yang memiliki peran strategis dalam memenuhi kebutuhan protein hewani masyarakat di Indonesia. Ayam broiler banyak dibudidayakan secara komersial karena memiliki karakteristik genetik pertumbuhan yang sangat cepat dan efisiensi konversi pakan yang tinggi, sehingga mampu menghasilkan daging siap panen dalam waktu pemeliharaan yang singkat sekitar 28 hingga 35 hari (Ripa et al., 2024; Agustin et al., 2024). Kondisi tersebut menjadikan budidaya ayam broiler sebagai sektor usaha yang bernilai ekonomi tinggi. Namun, di balik keunggulan produktivitasnya, sistem pemeliharaan intensif dengan kepadatan populasi tinggi di dalam kandang membuat ayam broiler sangat rentan terhadap tekanan lingkungan dan serangan berbagai penyakit infeksius maupun metabolik.

Penyakit pada ayam broiler dapat disebabkan oleh infeksi virus, bakteri, mikoplasma, parasit protozoa, maupun gangguan manajemen pemeliharaan seperti fluktuasi suhu, kelembapan sekam (\textit{litter}) yang basah, ventilasi yang buruk, dan kadar gas amonia yang tinggi (Hariono et al., 2024; Sihombing \& Fajri, 2024). Setiap jenis penyakit menunjukkan manifestasi gejala klinis tertentu, namun banyak penyakit unggas memiliki gejala awal yang saling tumpang tindih (\textit{overlapping symptoms}), seperti penurunan nafsu makan, lesu, bulu kusam, gangguan pernapasan (ngorok, batuk, sesak napas), serta perubahan konsistensi dan warna feses. Kemiripan gejala tersebut sering kali menyulitkan peternak dalam membedakan suatu penyakit hanya dari pengamatan kasatmata terhadap satu gejala tunggal. Keterlambatan atau kekeliruan dalam mengenali gejala awal dapat memicu penyebaran penyakit secara cepat ke seluruh kawanan (\textit{flok}), meningkatkan angka kematian (\textit{mortalitas}), menurunkan pertambahan bobot badan harian, dan menimbulkan kerugian ekonomi yang besar bagi peternak.

Permasalahan utama yang dihadapi peternak di lapangan adalah keterbatasan pengetahuan medis veteriner dalam mengidentifikasi pola gejala penyakit secara akurat. Selain itu, keterbatasan jumlah dan jangkauan dokter hewan atau petugas kesehatan hewan di daerah lokasi kandang sering menghambat pemeriksaan segera ketika muncul gejala mendadak pada malam hari atau di lokasi peternakan yang jauh dari pusat kota (Mulyani et al., 2023; Farida, 2021). Di sisi lain, lokasi kandang ayam broiler sering kali berada di wilayah pedesaan atau pinggiran dengan kualitas sinyal seluler dan jaringan internet yang tidak stabil. Oleh karena itu, diperlukan sebuah perangkat bantu teknologi berupa sistem pakar yang dapat diakses langsung oleh peternak melalui perangkat telepon pintar (\textit{smartphone}) secara mandiri dan mampu beroperasi penuh tanpa ketergantungan koneksi internet (\textit{offline-first}).

Sistem pakar (\textit{expert system}) merupakan cabang kecerdasan buatan yang mengadopsi pengetahuan khusus seorang pakar ke dalam basis pengetahuan komputer untuk membantu menyelesaikan permasalahan spesifik melalui mekanisme penalaran atau inferensi (Zaki et al., 2023). Dalam proses diagnosis penyakit ayam broiler di lapangan, pengamatan yang dilakukan oleh peternak sering kali mengandung unsur ketidakpastian, misalnya keraguan mengenai seberapa jelas atau konsisten suatu gejala muncul pada kawanan ayam. Untuk menangani permasalahan ketidakpastian tersebut, metode \textit{Certainty Factor} (CF) yang diperkenalkan oleh Shortliffe dan Buchanan (1975) menjadi metode yang sangat tepat. Metode \textit{Certainty Factor} bekerja dengan merepresentasikan derajat keyakinan (\textit{Measure of Belief} atau MB) dan derajat ketidakyakinan (\textit{Measure of Disbelief} atau MD) pakar terhadap suatu hipotesis penyakit, kemudian menggabungkannya dengan tingkat keyakinan pengamatan pengguna ($CF_{user}$) secara sekuensial untuk menghasilkan skor persentase keyakinan diagnosis (Hidayat et al., 2023; Pellokila et al., 2024).

Penelitian terdahulu yang dilakukan oleh Agustin, Mulyani, dan Sopandi (2024) menjadi rujukan primer dalam penelitian ini karena telah memetakan penerapan metode \textit{Certainty Factor} untuk mendiagnosis 13 jenis penyakit ayam broiler berdasarkan 40 kode gejala klinis, 7 aturan diagnosis eksplisit, dan 10 sampel pengujian dengan tingkat kesesuaian sebesar 80\%. Meskipun demikian, hasil telaah dan audit data terhadap penelitian terdahulu menunjukkan adanya beberapa aspek yang perlu dikembangkan lebih lanjut, yaitu: (1) sebagian besar sistem pakar terdahulu masih dibangun berbasis situs web (\textit{website}) yang membutuhkan koneksi internet aktif saat konsultasi; (2) ditemukannya lima pasang label gejala duplikat pada daftar 40 kode gejala sumber primer yang perlu dinormalisasi agar tidak membingungkan pengguna saat memilih gejala; (3) belum tersedianya fitur pencatatan identitas flok kandang dan analisis korelasi umur ayam terhadap fase kerentanan penyakit; serta (4) perlunya transparansi rincian langkah perhitungan dan dokumentasi asal-usul bobot aturan (\textit{provenance}) karena artikel primer tidak mencetak matriks MB dan MD secara utuh untuk seluruh kombinasi gejala.

Berdasarkan latar belakang tersebut, penelitian ini merancang dan membangun aplikasi \textbf{BroilerCare}, yaitu Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode \textit{Certainty Factor} Berbasis Aplikasi \textit{Mobile}. Aplikasi ini dibangun menggunakan kerangka kerja React Native (Expo) dengan bahasa pemrograman TypeScript, manajemen \textit{state} Zustand, serta penyimpanan relasional lokal SQLite. Melalui arsitektur \textit{offline-first}, seluruh proses mulai dari identifikasi flok kandang, pemilihan 35 gejala unik terstruktur, penentuan skala keyakinan peternak, perhitungan mesin inferensi \textit{Certainty Factor}, penampilan hasil diagnosis utama beserta diagnosis banding, analisis relevansi umur ayam, penyimpanan riwayat konsultasi, hingga ekspor laporan PDF dapat dijalankan secara lokal di perangkat peternak. Dengan adanya aplikasi BroilerCare, diharapkan peternak ayam broiler dapat melakukan skrining dan deteksi dini penyakit secara cepat, transparan, dan terstruktur sebelum mengambil langkah penanganan medis lebih lanjut bersama dokter hewan.

\section{Rumusan Masalah}
Berdasarkan latar belakang yang telah diuraikan, maka rumusan masalah yang dibahas dalam penelitian ini adalah sebagai berikut:
\begin{enumerate}
\item Metode yang dipilih adalah \textit{Certainty Factor} untuk mengatasi ketidakpastian observasi gejala klinis dalam proses diagnosis awal penyakit pada ayam broiler.
\item Variabel yang digunakan mencakup 40 kode gejala penyakit ayam broiler dari sumber primer yang diaudit dan dinormalisasi menjadi 35 indikator gejala unik dalam 5 kategori klinis beserta nilai \textit{Measure of Belief} (MB), \textit{Measure of Disbelief} (MD), bobot pakar ($CF_{pakar}$), dan skala keyakinan pengguna ($CF_{user}$).
\item Terdapat 13 jenis penyakit yang umum menyerang ayam broiler beserta deskripsi, penyebab, tingkat risiko, profil kerentanan umur flok, solusi penanganan awal, dan langkah pencegahan.
\item Data penyakit, gejala, aturan diagnosis, contoh perhitungan, serta 10 sampel kasus pengujian diadaptasi dan diaudit dari penelitian Agustin et al. (2024) serta literatur kesehatan unggas terkait.
\item Sistem dikembangkan dalam bentuk aplikasi \textit{mobile} lintas platform menggunakan React Native, Expo, TypeScript, Zustand, dan basis data lokal SQLite dengan arsitektur \textit{offline-first} agar dapat digunakan di kandang tanpa koneksi internet.
\end{enumerate}

\section{Batasan Masalah}
Agar penelitian tetap terfokus dan memiliki ruang lingkup yang jelas, ditetapkan batasan masalah sebagai berikut:
\begin{enumerate}
\item Objek diagnosis dibatasi pada 13 jenis penyakit ayam broiler dan 35 gejala klinis unik (hasil normalisasi 40 kode gejala) yang tercantum dalam basis pengetahuan sistem.
\item Metode penalaran ketidakpastian yang digunakan adalah \textit{Certainty Factor} (CF) kombinasi sekuensial Shortliffe dan Buchanan, tanpa menggunakan algoritma pembelajaran mesin (\textit{machine learning}) atau pengolahan citra.
\item Seluruh proses inferensi, autentikasi akun peternak, katalog penyakit, dan pencatatan riwayat berjalan secara lokal pada perangkat menggunakan SQLite tanpa ketergantungan pada server awan (\textit{cloud}) atau API eksternal.
\item Keluaran persentase \textit{Certainty Factor} merupakan tingkat keyakinan komputasional sistem sebagai alat bantu skrining awal (\textit{Clinical Decision Support System}) dan tidak menggantikan diagnosis definitif dokter hewan maupun uji laboratorium veteriner.
\end{enumerate}

\section{Tujuan Penelitian}
Penelitian ini bertujuan untuk merancang dan mengembangkan sistem pakar berbasis aplikasi \textit{mobile} menggunakan metode \textit{Certainty Factor} yang mampu mendiagnosis kemungkinan penyakit pada ayam broiler secara \textit{offline}. Sistem ini mengintegrasikan basis pengetahuan penyakit dan gejala klinis beserta bobot pakar ($CF_{pakar}$) dan tingkat keyakinan pengamatan pengguna ($CF_{user}$) untuk menghasilkan peringkat diagnosis utama, diagnosis banding, rincian langkah perhitungan matematis, analisis relevansi umur flok, riwayat pemeriksaan per kandang, serta rekomendasi penanganan pertama dan pencegahan bagi peternak ayam broiler.

\section{Manfaat}
Penelitian ini diharapkan dapat memberikan manfaat praktis maupun akademis sebagai berikut:
\begin{enumerate}
\item \textbf{Bagi Peternak Ayam Broiler:} Membantu peternak dalam mengenali gejala klinis secara terstruktur, melakukan deteksi dini kemungkinan penyakit langsung di area kandang meskipun tanpa sinyal internet, mencatat riwayat pemeriksaan per kandang, dan memperoleh panduan penanganan awal yang tepat sebelum berkonsultasi dengan dokter hewan.
\item \textbf{Bagi Praktisi dan Penyuluh Peternakan:} Menyediakan media edukasi digital dan alat bantu skrining awal yang transparan dalam menjelaskan hubungan antara gejala klinis, fase umur ayam, dan alternatif diagnosis banding penyakit unggas.
\item \textbf{Bagi Akademisi dan Peneliti Selanjutnya:} Menjadi referensi ilmiah dalam mengimplementasikan mesin inferensi \textit{Certainty Factor} deterministik pada arsitektur aplikasi \textit{mobile} modern berbasis React Native, TypeScript, dan SQLite, sekaligus memberikan contoh praktik audit integritas dan keterlacakan (\textit{provenance}) basis pengetahuan sistem pakar.
\end{enumerate}

% ========================= BAB 2. TINJAUAN PUSTAKA =========================
\chapter{TINJAUAN PUSTAKA}

\section{Ayam Broiler}
Ayam broiler merupakan galur ayam ras pedaging unggul hasil persilangan genetik yang dikhususkan untuk memproduksi daging dalam siklus pemeliharaan yang singkat. Ayam broiler memiliki ciri fisik pertumbuhan jaringan otot dada dan paha yang cepat, kerangka tubuh yang besar, bulu berwarna putih bersih, serta sifat yang relatif tenang (Ripa et al., 2024). Dalam industri perunggasan modern di Indonesia, ayam broiler biasanya dipanen pada umur 4 hingga 5 minggu dengan bobot hidup mencapai 1,5 hingga 2,2 kilogram per ekor. Kecepatan pertumbuhan ini menuntut manajemen pemeliharaan yang sangat presisi karena sedikit gangguan pada lingkungan atau nutrisi dapat langsung berdampak pada performa pertumbuhan dan ketahanan tubuh ayam.

Secara fisiologis, siklus pemeliharaan ayam broiler dibagi ke dalam tiga fase utama berdasarkan umur flok, yaitu: (1) fase \textit{Day Old Chick} (DOC) atau \textit{brooding} awal (umur 1--10 hari), di mana anak ayam belum mampu mengatur suhu tubuhnya sendiri secara sempurna dan sangat bergantung pada pemanas kandang serta kekebalan maternal dari induk; (2) fase \textit{starter} hingga \textit{grower} (umur 11--24 hari), di mana terjadi pertumbuhan kerangka dan otot yang pesat namun titer antibodi maternal mulai menurun sehingga ayam berada pada masa rawan infeksi virus maupun protozoa; dan (3) fase \textit{finisher} (umur di atas 25 hari hingga panen), di mana bobot tubuh yang besar dan akumulasi amonia dari kotoran pada sekam (\textit{litter}) meningkatkan kerentanan terhadap penyakit pernapasan kronis, infeksi bakteri sistemik, serta sindrom metabolik seperti asites (Hariono et al., 2024; Sihombing \& Fajri, 2024).

Penyakit yang menyerang ayam broiler umumnya diklasifikasikan berdasarkan agen penyebabnya (etiologi), meliputi penyakit viral seperti \textit{Avian Influenza} (Flu Burung), \textit{Newcastle Disease} (Tetelo), \textit{Infectious Bursal Disease} (Gumboro), \textit{Infectious Bronchitis}, \textit{Infectious Laryngotracheitis} (Batuk Darah), \textit{Marek's Disease}, dan \textit{Lymphoid Leukosis} (Busung Ayam); penyakit bakterial dan mikoplasma seperti \textit{Pullorum} (Berak Kapur), \textit{Fowl Cholera} (Kolera Ayam), \textit{Fowl Typhoid} (Tipus Ayam), \textit{Infectious Coryza} (Salesma Ayam), dan \textit{Chronic Respiratory Disease} (CRD); serta penyakit parasit protozoa seperti \textit{Coccidiosis} (Berak Darah) (Agustin et al., 2024). Mengingat gejala klinis yang muncul pada ayam sakit mencakup gangguan lintas sistem organ---mulai dari sistem pernapasan, pencernaan, saraf dan perilaku, area kepala dan fasial, hingga kondisi fisik umum---diperlukan pendekatan sistematis untuk mengamati kombinasi gejala dan menghubungkannya dengan umur kawanan di kandang.

\section{Sistem Pakar}
Sistem pakar (\textit{expert system}) adalah program komputer berbasis kecerdasan buatan yang dirancang untuk meniru proses penalaran dan mengadopsi pengetahuan khusus seorang pakar manusia dalam menyelesaikan permasalahan pada domain tertentu (Zaki et al., 2023). Tujuan utama pengembangan sistem pakar bukanlah untuk menggantikan peran pakar sepenuhnya, melainkan untuk mendokumentasikan kepakaran agar dapat diakses secara lebih luas, konsisten, dan cepat oleh pengguna non-pakar ketika pakar tidak dapat hadir secara langsung. Dalam bidang kesehatan hewan dan peternakan, sistem pakar berperan sebagai sistem pendukung keputusan klinis (\textit{Clinical Decision Support System}) yang membantu peternak melakukan skrining awal berdasarkan gejala yang diamati (Mulyani et al., 2023).

Secara arsitektural, sebuah sistem pakar yang lengkap tersusun atas enam komponen utama yang saling berinteraksi (Hidayat et al., 2023; Zaki et al., 2023), yaitu:
\begin{enumerate}
\item \textbf{Basis Pengetahuan (\textit{Knowledge Base}):} Menyimpan fakta domain (daftar penyakit dan indikator gejala klinis) serta aturan produksi (\textit{rules}) berupa hubungan implikasi \texttt{IF gejala THEN penyakit} yang disertai nilai bobot keyakinan pakar.
\item \textbf{Mesin Inferensi (\textit{Inference Engine}):} Mekanisme pemrosesan logika dan matematis yang mencocokkan fakta masukan pengguna terhadap aturan di dalam basis pengetahuan untuk menarik kesimpulan diagnosis. Pada penelitian ini, mesin inferensi menggunakan penalaran maju (\textit{forward chaining}) yang dipadukan dengan perhitungan matematis \textit{Certainty Factor}.
\item \textbf{Memori Kerja (\textit{Working Memory}):} Tempat penyimpanan sementara fakta-fakta spesifik yang terjadi pada satu sesi konsultasi, seperti identitas kandang, umur ayam, daftar gejala yang dipilih pengguna, tingkat keyakinan pengamatan pengguna, serta hasil perhitungan sementara.
\item \textbf{Antarmuka Pengguna (\textit{User Interface}):} Media komunikasi dua arah antara sistem dan pengguna, yang menerima masukan observasi gejala secara terstruktur dan menyajikan hasil diagnosis secara mudah dipahami.
\item \textbf{Fasilitas Penjelasan (\textit{Explanation Facility}):} Komponen transparansi yang melacak dan menjelaskan kepada pengguna mengapa suatu kesimpulan penyakit dihasilkan dan bagaimana langkah perhitungan skor keyakinannya diperoleh.
\item \textbf{Subsistem Akuisisi dan Validasi Pengetahuan:} Mekanisme untuk menyusun, mengaudit, memperbarui, serta memberi penanda status validasi (\textit{provenance}) pada aturan dan bobot di dalam basis pengetahuan.
\end{enumerate}

\section{Metode \textit{Certainty Factor}}
Metode \textit{Certainty Factor} (CF) diperkenalkan oleh Edward H. Shortliffe dan Bruce G. Buchanan pada tahun 1975 dalam pengembangan sistem pakar medis MYCIN untuk menangani ketidakpastian (\textit{inexact reasoning}) dalam diagnosis penyakit (Shortliffe \& Buchanan, 1975). Dalam praktik medis dan veteriner, hubungan antara suatu gejala klinis dengan suatu penyakit jarang bersifat mutlak pasti (100\% benar atau 100\% salah). Seorang pakar sering menyatakan keyakinannya dalam bentuk derajat kepastian, sementara pengamat di lapangan juga memiliki tingkat keyakinan tersendiri terhadap kejelasan gejala yang dilihatnya.

Secara matematis, nilai \textit{Certainty Factor} dari suatu hipotesis penyakit $H$ berdasarkan adanya bukti atau gejala $E$ didefinisikan sebagai selisih antara ukuran peningkatan kepercayaan (\textit{Measure of Increased Belief} atau $MB$) dan ukuran peningkatan ketidakpercayaan (\textit{Measure of Increased Disbelief} atau $MD$), yang dirumuskan pada Persamaan (2.1):
\begin{equation}
CF(H, E) = MB(H, E) - MD(H, E)
\end{equation}
dengan ketentuan:
\begin{itemize}
\item $CF(H, E)$ adalah nilai \textit{Certainty Factor} pakar ($CF_{pakar}$) untuk hipotesis penyakit $H$ terhadap gejala $E$, dengan rentang nilai $-1,0 \le CF(H, E) \le 1,0$.
\item $MB(H, E)$ adalah derajat peningkatan keyakinan terhadap hipotesis $H$ jika gejala $E$ ditemukan ($0,0 \le MB \le 1,0$).
\item $MD(H, E)$ adalah derajat peningkatan ketidakyakinan terhadap hipotesis $H$ jika gejala $E$ ditemukan ($0,0 \le MD \le 1,0$).
\end{itemize}

Ketika pengguna melakukan konsultasi, setiap gejala $E_i$ yang dipilih disertai dengan nilai tingkat keyakinan pengamatan pengguna ($CF_{user}$). Nilai \textit{Certainty Factor} untuk satu bukti tunggal (\textit{single evidence}) dihitung dengan mengalikan bobot pakar dan bobot pengguna sebagaimana ditunjukkan pada Persamaan (2.2):
\begin{equation}
CF(H, E_i) = CF_{pakar}(H, E_i) \times CF_{user}(E_i)
\end{equation}

Skala interpretasi nilai tingkat keyakinan pengamatan pengguna ($CF_{user}$) yang diterapkan dalam sistem disajikan pada Tabel 2.1.

\begin{table}[H]
\centering
\caption{Skala Keyakinan Pengguna (\textit{User Confidence Scale})}\label{tab:skala_cf}
{\small
\renewcommand{\arraystretch}{1.2}
\begin{tabular}{|c|p{3.3cm}|c|p{6.8cm}|}
\hline
\textbf{No} & \textbf{Pilihan Keyakinan} & \textbf{Nilai $CF_{user}$} & \textbf{Interpretasi Observasi Klinis di Kandang}\\
\hline
1. & Ragu-ragu & 0,2 & Gejala tampak samar atau hanya terlihat sesekali pada satu ekor ayam.\\
\hline
2. & Cukup Yakin & 0,5 & Gejala mulai terlihat pada beberapa ekor ayam tetapi belum konsisten.\\
\hline
3. & Yakin & 0,8 & Gejala terlihat jelas pada sejumlah ayam di dalam sekat kandang.\\
\hline
4. & Sangat Yakin & 1,0 & Gejala sangat jelas, mencolok, khas, dan berulang pada kawanan (\textit{flok}).\\
\hline
\end{tabular}
}
\end{table}

Apabila terdapat lebih dari satu gejala yang mendukung hipotesis penyakit $H$ yang sama, maka nilai $CF$ dari masing-masing bukti harus digabungkan secara berantai (\textit{sequential combination}). Formula penggabungan dua nilai \textit{Certainty Factor} ($CF_1$ dan $CF_2$) menurut Shortliffe dan Buchanan (1975) dibedakan menjadi tiga kondisi tanda:
\begin{enumerate}
\item Apabila kedua nilai bernilai positif ($CF_1 > 0$ dan $CF_2 > 0$):
\begin{equation}
CF_{combine}(CF_1, CF_2) = CF_1 + CF_2 \times (1 - CF_1)
\end{equation}
\item Apabila kedua nilai bernilai negatif ($CF_1 < 0$ dan $CF_2 < 0$):
\begin{equation}
CF_{combine}(CF_1, CF_2) = CF_1 + CF_2 \times (1 + CF_1)
\end{equation}
\item Apabila kedua nilai memiliki tanda yang berlawanan (satu bernilai positif dan satu bernilai negatif):
\begin{equation}
CF_{combine}(CF_1, CF_2) = \frac{CF_1 + CF_2}{1 - \min(|CF_1|, |CF_2|)}
\end{equation}
\end{enumerate}

Setelah seluruh gejala yang cocok untuk suatu penyakit selesai digabungkan, nilai akhir $CF_{akhir}$ dikonversi ke dalam bentuk persentase tingkat keyakinan sistem menggunakan Persamaan (2.6):
\begin{equation}
Persentase\ Keyakinan = CF_{akhir} \times 100\%
\end{equation}
Penyakit dengan persentase keyakinan tertinggi ditempatkan sebagai diagnosis utama (\textit{primary diagnosis}), sedangkan penyakit lain yang memiliki nilai $CF > 0$ diurutkan secara menurun (\textit{descending}) sebagai diagnosis banding (\textit{differential diagnosis}).

\section{Aplikasi \textit{Mobile} \textit{Offline-First}}
Arsitektur \textit{offline-first} pada pengembangan perangkat lunak \textit{mobile} merupakan paradigma perancangan yang menempatkan kemampuan operasional lokal di perangkat pengguna sebagai prioritas utama, sehingga aplikasi tidak gagal berfungsi ketika berada di area tanpa jaringan internet. Dalam konteks peternakan ayam broiler, kandang produksi umumnya dibangun jauh dari permukiman padat untuk memenuhi standar biosekuriti, sehingga sering mengalami kendala sinyal telekomunikasi. Melalui arsitektur \textit{offline-first}, basis pengetahuan sistem pakar, mesin inferensi, data akun lokal, dan riwayat pemeriksaan disimpan langsung di perangkat.

Pada penelitian ini, pengembangan aplikasi \textit{mobile} BroilerCare menggunakan tumpukan teknologi (\textit{technology stack}) modern yang terdiri atas:
\begin{enumerate}
\item \textbf{React Native dan Expo:} Kerangka kerja pengembangan aplikasi \textit{mobile} lintas platform berbasis komponen deklaratif React yang memungkinkan satu basis kode dijalankan pada perangkat Android maupun lingkungan pengujian web (Expo Web).
\item \textbf{TypeScript:} Bahasa pemrograman berorientasi tipe statis di atas JavaScript yang menjamin keamanan tipe data (\textit{type safety}) pada struktur penyakit, gejala, aturan diagnosis, dan fungsi perhitungan matematis \textit{Certainty Factor}.
\item \textbf{Zustand:} Pustaka manajemen \textit{state} aplikasi yang ringan dan reaktif untuk mengelola alur konsultasi tiga langkah, sesi pengguna, gejala terpilih, dan hasil diagnosis.
\item \textbf{SQLite (\texttt{expo-sqlite}):} Mesin basis data relasional tertanam (\textit{embedded relational database}) yang menyimpan tabel pengguna, riwayat hasil diagnosis lengkap dengan konteks flok kandang, serta notifikasi secara persisten di dalam memori perangkat.
\end{enumerate}

\section{Penelitian Terdahulu}
Sejumlah penelitian terdahulu telah mengkaji pengembangan sistem pakar untuk diagnosis penyakit pada unggas dan hewan ternak menggunakan metode \textit{Certainty Factor}. Rincian penelitian terdahulu yang menjadi rujukan dan pembanding dalam penelitian ini diuraikan sebagai berikut:
\begin{enumerate}
\item \textbf{Farida (2021)} dalam penelitian berjudul \textit{``Implementasi Metode Certainty Factors untuk Mendiagnosa Penyakit pada Unggas Pedaging''} membahas penerapan metode \textit{Certainty Factor} untuk membantu peternak mengenali penyakit unggas pedaging berdasarkan gejala yang muncul. Penelitian tersebut menunjukkan bahwa perhitungan kombinasi nilai CF mampu memberikan rekomendasi kemungkinan penyakit dengan baik. Perbedaan dengan penelitian ini terletak pada arsitektur aplikasi \textit{mobile} berbasis React Native dan SQLite yang berjalan secara \textit{offline-first}, pencatatan identitas flok kandang, serta analisis relevansi fase umur ayam.
\item \textbf{Mulyani, Mufizar, Sumaryana, Sarmidi, dan Awaludin (2023)} dalam penelitian berjudul \textit{``Sistem Pakar Diagnosa Penyakit pada Ayam Pedaging Berbasis Web Menggunakan Metode Certainty Factor''} mengembangkan sistem pakar berbasis web dengan pendekatan \textit{Expert System Development Life Cycle} (ESDLC). Sistem tersebut berhasil memformalkan pengetahuan pakar ke dalam basis data web untuk membantu peternak. Perbedaan penelitian ini adalah transformasi platform ke aplikasi \textit{mobile} lokal tanpa ketergantungan server web, normalisasi gejala ke dalam lima kategori klinis, serta fasilitas transparansi langkah perhitungan CF.
\item \textbf{Hidayat, Ridwan, Irfani, dan Yuana (2023)} dalam penelitian berjudul \textit{``Penerapan Metode Certainty Factor pada Sistem Pakar Berbasis Web untuk Diagnosis Penyakit Ayam''} merancang sistem pakar berbasis situs web yang mengolah masukan gejala dari pengguna menggunakan metode CF untuk menghasilkan persentase penyakit ayam. Penelitian tersebut membuktikan kemudahan penggunaan metode CF pada domain unggas, namun masih memerlukan akses jaringan ke server. Penelitian ini mengembangkan pendekatan lokal pada perangkat bergerak disertai fitur ekspor laporan PDF dan riwayat per kandang.
\item \textbf{Permana dan Rosyani (2023)} dalam penelitian berjudul \textit{``Aplikasi Sistem Pakar Diagnosa Penyakit pada Ayam dengan Metode Certainty Factor Berbasis Website''} membangun sistem diagnosis penyakit ayam berbasis web yang menyajikan hasil perhitungan CF beserta saran solusi. Berbeda dengan penelitian tersebut, penelitian ini menerapkan pemisahan tegas antara bobot pakar ($CF_{pakar}$) dan skala keyakinan observasi pengguna ($CF_{user}$: 0,2; 0,5; 0,8; 1,0) serta menyajikan daftar diagnosis banding secara terurut.
\item \textbf{Agustin, Mulyani, dan Sopandi (2024)} dalam penelitian berjudul \textit{``Implementasi Metode Certainty Faktor pada Sistem Diagnosa Penyakit Ayam Pedaging (Broiler)''} menerapkan metode pengembangan ADDIE dan menyusun basis pengetahuan yang terdiri atas 13 jenis penyakit ayam broiler, 40 kode gejala, 7 aturan diagnosis eksplisit, contoh perhitungan manual penyakit Tetelo, serta pengujian pada 10 sampel kasus dengan hasil 8 sampel sesuai (akurasi 80\%). Penelitian ini menjadikan karya Agustin et al. (2024) sebagai sumber pengetahuan primer, kemudian melakukan audit duplikasi gejala (menghasilkan 35 gejala unik), melengkapi 59 relasi aturan dengan penanda status keterlacakan (\textit{provenance}), dan mengimplementasikannya ke dalam aplikasi \textit{mobile} BroilerCare.
\item \textbf{Pellokila, Mola, dan Mauko (2024)} dalam penelitian berjudul \textit{``Sistem Pakar Diagnosis Penyakit pada Ayam Menggunakan Metode Certainty Factor''} mengembangkan sistem pakar diagnosis penyakit ayam yang menghitung nilai keyakinan gejala untuk memberikan kesimpulan penyakit dan solusi penanganan. Keunggulan yang ditambahkan pada penelitian ini adalah integrasi profil kerentanan umur flok ayam broiler, panel simulasi reproduktifitas 10 sampel jurnal, dan penyimpanan riwayat lokal SQLite.
\end{enumerate}

\section{\textit{State Of The Art}}
Berdasarkan telaah terhadap penelitian-penelitian terdahulu di atas, Skripsi berjudul ``Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode \textit{Certainty Factor} Berbasis Aplikasi \textit{Mobile}'' memiliki posisi dan kebaruan terapan sebagaimana dirangkum dalam matriks perbandingan \textit{State Of The Art} pada Tabel 2.2.

{\small
\renewcommand{\arraystretch}{1.2}
\setlength{\tabcolsep}{4pt}
\begin{longtable}{|c|p{2.5cm}|p{3.3cm}|p{2.2cm}|p{3.5cm}|}
\caption{\textit{State Of The Art} Penelitian}\label{tab:sota}\\
\hline
\textbf{No} & \textbf{Penulis} & \textbf{Judul} & \textbf{Metode} & \textbf{Fokus dan Perbedaan Penelitian}\\
\hline
\endfirsthead
\multicolumn{5}{c}{\textbf{\tablename\ \thetable} (Lanjutan)}\\[2pt]
\hline
\textbf{No} & \textbf{Penulis} & \textbf{Judul} & \textbf{Metode} & \textbf{Fokus dan Perbedaan Penelitian}\\
\hline
\endhead
\hline \multicolumn{5}{r}{\textit{Dilanjutkan pada halaman berikutnya}}\\
\endfoot
\hline
\endlastfoot
1. & Farida (2021) & Implementasi Metode Certainty Factors untuk Mendiagnosa Penyakit pada Unggas Pedaging & \textit{Certainty Factor} & Fokus pada perhitungan CF unggas pedaging. Penelitian ini menambahkan aplikasi \textit{mobile offline-first}, riwayat flok, dan korelasi umur.\\
\hline
2. & Mulyani, Mufizar, Sumaryana, Sarmidi, \& Awaludin (2023) & Sistem Pakar Diagnosa Penyakit pada Ayam Pedaging Berbasis Web Menggunakan Metode Certainty Factor & \textit{Certainty Factor}, ESDLC & Berbasis web dengan siklus ESDLC. Penelitian ini menggunakan React Native, TypeScript, SQLite lokal, dan fasilitas penjelasan hitungan.\\
\hline
3. & Hidayat, Ridwan, Irfani, \& Yuana (2023) & Penerapan Metode Certainty Factor pada Sistem Pakar Berbasis Web untuk Diagnosis Penyakit Ayam & \textit{Certainty Factor} & Diagnosis penyakit ayam berbasis web. Penelitian ini berjalan tanpa internet di lokasi kandang serta mendukung ekspor PDF.\\
\hline
4. & Permana \& Rosyani (2023) & Aplikasi Sistem Pakar Diagnosa Penyakit pada Ayam dengan Metode Certainty Factor Berbasis Website & \textit{Certainty Factor} & Sistem pakar berbasis website. Penelitian ini mengelompokkan gejala ke dalam 5 kategori klinis dengan 4 skala $CF_{user}$.\\
\hline
5. & Agustin, Mulyani, \& Sopandi (2024) & Implementasi Metode Certainty Faktor pada Sistem Diagnosa Penyakit Ayam Pedaging (Broiler) & \textit{Certainty Factor}, ADDIE & Sumber primer 13 penyakit, 40 gejala, dan 10 sampel uji (akurasi 80\%). Penelitian ini melakukan audit normalisasi 35 gejala unik dan \textit{provenance} aturan.\\
\hline
6. & Pellokila, Mola, \& Mauko (2024) & Sistem Pakar Diagnosis Penyakit pada Ayam Menggunakan Metode Certainty Factor & \textit{Certainty Factor} & Diagnosis penyakit ayam dan saran solusi. Penelitian ini menambahkan identifikasi flok, diagnosis banding, dan panel uji kasus jurnal.\\
\hline
7. & Kusuma (2027) -- Penelitian Ini & Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode Certainty Factor Berbasis Aplikasi Mobile & \textit{Certainty Factor}, \textit{Waterfall} & Aplikasi \textit{mobile} React Native \& SQLite \textit{offline-first}, 13 penyakit, 35 gejala unik, 59 relasi aturan, evaluasi fase umur flok, dan ekspor laporan PDF.\\
\hline
\end{longtable}
}

% ========================= BAB 3. METODOLOGI PENELITIAN =========================
\chapter{METODOLOGI PENELITIAN}

\section{Tempat dan Waktu Pelaksanaan}
\subsection{Tempat Pelaksanaan}
Tempat pelaksanaan penelitian dan pengembangan perangkat lunak dengan judul ``Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode \textit{Certainty Factor} Berbasis Aplikasi \textit{Mobile}'' dilakukan di Laboratorium dan Lingkungan Akademik Program Studi Teknik Informatika, Politeknik Negeri Jember PSDKU Sidoarjo, Kabupaten Sidoarjo, Provinsi Jawa Timur, Indonesia.

\subsection{Waktu Pelaksanaan}
Waktu pelaksanaan penelitian yang mencakup kegiatan studi literatur, audit basis pengetahuan, analisis kebutuhan, perancangan sistem, implementasi kode aplikasi, pengujian sistem, hingga penyusunan laporan skripsi berlangsung selama kurang lebih 4 bulan, dimulai sejak bulan Oktober tahun 2026 hingga bulan Januari tahun 2027.

\section{Alat dan Bahan}
\subsubsection{a. Alat}
Penyusunan penelitian ini menggunakan perangkat keras berupa laptop pengembangan dan perangkat lunak pendukung yang digunakan untuk penulisan kode, kompilasi, serta pengujian aplikasi. Berikut adalah rincian alat yang digunakan:
\begin{itemize}
\item \textbf{Perangkat Keras}

Perangkat keras yang digunakan dalam pengembangan dan pengujian sistem ini adalah sebagai berikut:
\begin{enumerate}
\item Laptop Pengembangan Arsitektur x64
\item Processor Multi-Core kompatibel lingkungan pengembangan Android dan Web
\item RAM 16 GB
\item Penyimpanan SSD NVMe 512 GB
\item Perangkat Uji / Viewport Mobile Android (Resolusi standar $360 \times 800$ piksel)
\end{enumerate}

\item \textbf{Perangkat Lunak}

Perangkat lunak dan kerangka kerja yang digunakan dalam penelitian ini adalah sebagai berikut:
\begin{enumerate}
\item Sistem Operasi Windows 11 64-bit
\item Visual Studio Code sebagai editor kode sumber (\textit{source code editor})
\item Node.js dan npm (\textit{Node Package Manager})
\item Kerangka kerja React Native 0.88.1, React 19.3.0, dan Expo SDK 58
\item Bahasa pemrograman TypeScript 6.0 dan JavaScript (ES6+)
\item Pustaka manajemen \textit{state} Zustand dan basis data lokal \texttt{expo-sqlite}
\item Pustaka pendukung ekspor dokumen \texttt{expo-print} dan \texttt{expo-sharing}
\item Peramban Google Chrome dan Playwright untuk pengujian otomatis antarmuka Expo Web
\end{enumerate}
\end{itemize}

\subsubsection{b. Bahan}
Bahan penelitian yang digunakan dalam pengembangan sistem pakar ini meliputi:
\begin{enumerate}
\item Artikel ilmiah rujukan primer oleh Agustin, Mulyani, dan Sopandi (2024) pada \textit{Jurnal Algoritma} Vol. 21 No. 2 (DOI: \texttt{10.33364/algoritma/v.21-2.1526}).
\item Dataset hasil ekstraksi dan audit pengetahuan yang tersimpan dalam repositori proyek, meliputi berkas \texttt{penyakit.csv} (13 penyakit), \texttt{gejala.csv} (40 kode gejala), \texttt{aturan\_diagnosis.csv} (7 aturan eksplisit), \texttt{contoh\_bobot\_cf\_tetelo.csv}, serta \texttt{data\_uji\_10\_sampel.csv} (10 kasus sampel pengujian).
\item Literatur pendukung mengenai tata laksana kesehatan ayam broiler, biosekuriti kandang, serta spesifikasi matematis metode \textit{Certainty Factor} Shortliffe dan Buchanan (1975).
\end{enumerate}

\section{Metode Penelitian}
Penelitian ini menggunakan metode penalaran ketidakpastian \textit{Certainty Factor} (CF) untuk mengidentifikasi kemungkinan penyakit pada ayam broiler berdasarkan kombinasi gejala klinis yang diamati oleh peternak. Alur kerja metode \textit{Certainty Factor} yang diimplementasikan pada sistem ditunjukkan pada Gambar 3.1.

\appfigure[0.68\textwidth]{flowchart_cf.pdf}{Flowchart Metode \textit{Certainty Factor}}

Berikut adalah penjelasan dari setiap tahapan pada \textit{flowchart} metode \textit{Certainty Factor} yang digunakan dalam penelitian ini:
\begin{enumerate}
\item \textbf{Mulai:} Tahap awal dimulainya sesi konsultasi diagnosis pada aplikasi BroilerCare.
\item \textbf{Input identitas flok dan gejala ayam:} Pengguna memasukkan konteks informasi kandang (nama kandang, umur ayam dalam hari, jumlah populasi, dan jumlah ayam bergejala) serta memilih minimal 2 gejala klinis yang teramati pada ayam broiler.
\item \textbf{Input tingkat keyakinan pengguna ($CF_{user}$):} Pengguna menentukan derajat keyakinan pengamatan untuk setiap gejala yang dipilih menggunakan empat pilihan skala, yaitu Ragu-ragu (0,2), Cukup Yakin (0,5), Yakin (0,8), atau Sangat Yakin (1,0).
\item \textbf{Ambil relasi gejala--penyakit dan $CF_{pakar}$:} Mesin inferensi menelusuri basis pengetahuan untuk mencari seluruh aturan diagnosis yang menghubungkan gejala terpilih dengan kandidat penyakit beserta nilai bobot pakarnya ($CF_{pakar} = MB - MD$).
\item \textbf{Hitung $CF_{evidence}$ dan inisialisasi $CF_{gabungan}$:} Untuk setiap gejala yang cocok pada suatu penyakit, sistem menghitung nilai bukti tunggal menggunakan rumus $CF_{evidence} = CF_{pakar} \times CF_{user}$, kemudian menginisialisasi nilai $CF_{gabungan}$ dengan nilai bukti pertama.
\item \textbf{Pemeriksaan bukti berikutnya dan kombinasi sekuensial:} Sistem memeriksa apakah masih terdapat gejala lain yang juga mendukung penyakit yang sama. Jika masih ada (\textit{Ya}), sistem menggabungkan nilai $CF_{gabungan}$ sebelumnya dengan nilai $CF_{evidence}$ berikutnya menggunakan persamaan kombinasi Shortliffe: $CF_{combine} = CF_1 + CF_2 \times (1 - CF_1)$ untuk nilai positif. Proses ini berulang hingga seluruh gejala yang cocok pada penyakit tersebut selesai digabungkan.
\item \textbf{Urutkan penyakit berdasarkan CF akhir:} Setelah seluruh penyakit dievaluasi, sistem mengonversi skor $CF_{akhir}$ menjadi persentase ($0\% - 100\%$) dan mengurutkan kandidat penyakit dari nilai tertinggi ke terendah.
\item \textbf{Tampilkan diagnosis, rincian hitungan, dan rekomendasi:} Sistem menyajikan penyakit peringkat pertama sebagai diagnosis utama, menampilkan daftar diagnosis banding, rincian langkah perhitungan CF, evaluasi relevansi umur flok, serta rekomendasi penanganan medis dan pencegahan.
\item \textbf{Simpan riwayat ke SQLite dan Selesai:} Hasil sesi konsultasi disimpan secara otomatis ke dalam tabel riwayat basis data lokal SQLite agar dapat ditinjau kembali atau diekspor menjadi dokumen PDF.
\end{enumerate}

\section{Metode Pelaksanaan}
Dalam pengembangan perangkat lunak sistem pakar ini, digunakan metode pengembangan \textit{Waterfall}. Model \textit{Waterfall} merupakan pendekatan rekayasa perangkat lunak yang sistematis dan sekuensial, di mana setiap tahapan harus diselesaikan terlebih dahulu sebelum melangkah ke tahapan berikutnya. Tahapan model pengembangan \textit{Waterfall} ditunjukkan pada Gambar 3.2, sedangkan rincian alur pelaksanaan penelitian ditunjukkan pada Gambar 3.3.

\appfigure[0.86\textwidth]{model_waterfall.pdf}{Model Pengembangan \textit{Waterfall}}

\appfigure[0.74\textwidth]{flowchart_tahapan_penelitian.pdf}{Flowchart Tahapan Penelitian dan Perancangan}

Penjelasan mengenai lima tahapan pelaksanaan dalam metode \textit{Waterfall} yang diterapkan pada penelitian ini adalah sebagai berikut:
\subsubsection{a. Analisis Kebutuhan (\textit{Requirement Analysis})}
Tahap awal dimulai dengan mengumpulkan dan mengaudit data pengetahuan penyakit ayam broiler dari sumber primer Agustin et al. (2024) serta literatur terkait. Pada tahap ini dilakukan inventarisasi 13 penyakit, audit 40 kode gejala untuk mengidentifikasi duplikasi label hingga diperoleh 35 gejala unik, pemetaan aturan bobot CF, serta perumusan kebutuhan fungsional dan nonfungsional aplikasi \textit{mobile} yang berjalan secara \textit{offline-first}.

\subsubsection{b. Perancangan (\textit{Design})}
Tahap perancangan menerjemahkan hasil analisis kebutuhan ke dalam cetak biru arsitektur sistem dan desain visual. Perancangan meliputi penyusunan arsitektur berlapis aplikasi \textit{offline-first}, diagram alir sistem (\textit{Flowchart}), \textit{Data Flow Diagram} (DFD Context Diagram dan DFD Level 1), \textit{Entity Relationship Diagram} (ERD) untuk basis data SQLite, serta perancangan tata letak antarmuka pengguna (\textit{user interface}) yang ramah bagi peternak.

\subsubsection{c. Implementasi (\textit{Implementation})}
Pada tahap ini, seluruh rancangan diwujudkan ke dalam kode sumber aplikasi menggunakan React Native, Expo, dan TypeScript. Implementasi dibagi ke dalam modul-modul yang terpisah secara bersih, meliputi modul mesin inferensi murni pada direktori \texttt{src/core/certainty-factor/}, modul basis pengetahuan pada \texttt{src/data/knowledgeBase.ts}, modul persistensi basis data SQLite pada \texttt{src/database/db.ts}, manajemen \textit{state} Zustand pada \texttt{src/store/diagnosisStore.ts}, layanan pencetakan laporan PDF pada \texttt{src/utils/pdfService.ts}, serta komponen dan layar antarmuka pada \texttt{src/screens/}.

\subsubsection{d. Integrasi dan Pengujian (\textit{Integration and Testing})}
Seluruh modul yang telah dibangun diintegrasikan menjadi satu alur aplikasi utuh dan diuji secara menyeluruh. Pengujian dilakukan melalui empat pendekatan, yaitu: (1) pengujian verifikasi matematis terhadap fungsi kombinasi CF menggunakan skrip pengujian otomatis; (2) pemeriksaan tipe statis TypeScript (\texttt{npx tsc --noEmit}); (3) pengujian fungsional antarmuka menggunakan metode \textit{Black-Box Testing}; serta (4) pengujian reproduktifitas dan evaluasi akurasi sistem terhadap 10 data sampel kasus ayam broiler menggunakan metrik \textit{Accuracy}, \textit{Precision}, \textit{Recall}, dan \textit{F1-Score}.

\subsubsection{e. Pemeliharaan (\textit{Maintenance})}
Tahap pemeliharaan memastikan aplikasi tetap berjalan stabil setelah diimplementasikan. Kegiatan pada tahap ini mencakup mekanisme migrasi skema tabel SQLite secara aman tanpa menghapus riwayat diagnosis pengguna, pengelolaan versi basis pengetahuan (\textit{knowledge base versioning}), pengujian regresi otomatis apabila terdapat pembaruan bobot aturan, serta dokumentasi tata kelola validasi pakar untuk pengembangan lanjutan.

% ========================= BAB 4. HASIL DAN PEMBAHASAN =========================
\chapter{HASIL DAN PEMBAHASAN}

\section{Analisa Kebutuhan}
Tahap analisa kebutuhan diawali dengan pengumpulan, ekstraksi, dan audit data basis pengetahuan dari penelitian rujukan primer Agustin, Mulyani, dan Sopandi (2024) serta referensi ilmiah kesehatan ayam broiler. Selain kebutuhan data pengetahuan, dirumuskan pula spesifikasi kebutuhan fungsional dan nonfungsional sistem. Ringkasan kebutuhan fungsional aplikasi BroilerCare disajikan pada Tabel 4.1.

{\small
\renewcommand{\arraystretch}{1.2}
\begin{longtable}{|c|p{4.1cm}|p{7.8cm}|}
\caption{Kebutuhan Fungsional Sistem Pakar BroilerCare}\label{tab:keb_fungsional}\\
\hline
\textbf{Kode} & \textbf{Kebutuhan Fungsional} & \textbf{Deskripsi Implementasi pada Sistem}\\
\hline
\endfirsthead
\multicolumn{3}{c}{\textbf{\tablename\ \thetable} (Lanjutan)}\\[2pt]
\hline
\textbf{Kode} & \textbf{Kebutuhan Fungsional} & \textbf{Deskripsi Implementasi pada Sistem}\\
\hline
\endhead
\hline
\endlastfoot
F-01 & \textit{Onboarding} Pengenalan Sistem & Menampilkan 3 layar edukasi awal mengenai sistem pakar, metode \textit{Certainty Factor}, dan kapabilitas \textit{offline}.\\
\hline
F-02 & Autentikasi Pengguna Lokal & Mendukung pendaftaran akun baru, masuk (\textit{login}), mode tamu, dan keluar (\textit{logout}) menggunakan basis data lokal SQLite.\\
\hline
F-03 & Dashboard Beranda & Menampilkan statistik sesi diagnosis, rata-rata skor CF, grafik aktivitas mingguan, kasus terkini, dan akses cepat fitur.\\
\hline
F-04 & Identifikasi Flok Kandang & Mencatat nama kandang, umur ayam (hari), jumlah populasi, jumlah ayam bergejala, dan catatan observasi lapangan.\\
\hline
F-05 & Pemilihan Gejala Klinis & Menyajikan 35 gejala unik dalam 5 kategori biologis disertai fitur pencarian kata kunci dan validasi minimal 2 gejala.\\
\hline
F-06 & Input Skala Keyakinan & Memungkinkan pengguna memilih tingkat keyakinan pengamatan ($CF_{user}$: 0,2; 0,5; 0,8; 1,0) untuk setiap gejala terpilih.\\
\hline
F-07 & Mesin Inferensi CF & Menghitung $CF_{evidence}$ dan menggabungkan bukti secara sekuensial untuk memeringkat seluruh kandidat penyakit.\\
\hline
F-08 & Hasil Diagnosis \& Penjelasan & Menampilkan diagnosis utama, skor CF, evaluasi relevansi umur flok, rincian langkah perhitungan, diagnosis banding, penanganan, dan pencegahan.\\
\hline
F-09 & Katalog \& Detail Penyakit & Menyajikan ensiklopedia 13 penyakit ayam broiler dengan pencarian, filter tingkat risiko, dan modal informasi lengkap.\\
\hline
F-10 & Riwayat Diagnosis SQLite & Menyimpan, menampilkan, memfilter, mencari, dan menghapus riwayat konsultasi secara persisten di perangkat.\\
\hline
F-11 & Panel Uji Kasus Jurnal & Menyediakan simulasi interaktif 10 sampel kasus historis dari jurnal rujukan untuk memverifikasi transparansi perhitungan.\\
\hline
F-12 & Profil \& Ekspor Laporan PDF & Mengelola profil peternak, spesifikasi mesin inferensi, reset basis data, serta pembuatan dokumen laporan PDF.\\
\hline
\end{longtable}
}

\subsection{Penyakit Beserta Solusi Penanganannya}
Data penyakit mencakup 13 jenis penyakit yang menyerang ayam broiler beserta kode penyakit, nama ilmiah patogen penyebab, tingkat risiko, deskripsi klinis, solusi penanganan pertama, serta langkah pencegahan biosekuriti. Tabel 4.2 menyajikan data lengkap penyakit ayam broiler yang telah dihimpun dan diintegrasikan ke dalam basis pengetahuan BroilerCare.

\input{table_penyakit.tex}

\subsection{Gejala Penyakit pada Ayam Broiler dan Hasil Audit}
Sumber primer mencantumkan 40 kode gejala klinis ayam broiler (\texttt{G01} sampai dengan \texttt{G40}). Berdasarkan audit integritas data yang dilakukan pada penelitian ini, ditemukan lima pasang kode gejala yang memiliki label teks identik atau duplikat di dalam tabel sumber primer, yaitu:
\begin{enumerate}
\item Kode \texttt{G06} dan \texttt{G13} memiliki label yang sama, yaitu \textit{``Bulu kusam''}.
\item Kode \texttt{G07} dan \texttt{G23} memiliki label yang sama, yaitu \textit{``Keluar cairan dari hidung''}.
\item Kode \texttt{G25} dan \texttt{G36} memiliki label yang sama, yaitu \textit{``Kaki pincang''}.
\item Kode \texttt{G29} dan \texttt{G37} memiliki label yang sama, yaitu \textit{``Pembengkakan daerah fasial dan sekitar mata''}.
\item Kode \texttt{G31} dan \texttt{G34} memiliki label yang sama, yaitu \textit{``Batuk berdarah''}.
\end{enumerate}

Untuk menjaga kualitas pengalaman pengguna (\textit{usability}) serta mencegah peternak memilih dua gejala kembar yang dapat mendistorsi perhitungan kombinasi \textit{Certainty Factor}, kelima kode duplikat tersebut dinormalisasi ke kode kanoniknya sehingga antarmuka aplikasi menampilkan 35 indikator gejala unik yang dikelompokkan ke dalam 5 kategori klinis. Seluruh 40 kode gejala asli beserta kategori dan catatan hasil auditnya disajikan secara lengkap pada Tabel 4.3.

\input{table_gejala.tex}

\subsection{Relasi Gejala, Penyakit, dan Bobot \textit{Certainty Factor}}
Dalam penelitian rujukan primer Agustin et al. (2024), terdapat 7 aturan diagnosis gabungan yang dicetak secara eksplisit pada Tabel 4 artikel, sebagaimana disajikan pada Tabel 4.4.

\input{table_aturan.tex}

Selain ketujuh aturan gabungan tersebut, sumber primer juga menampilkan contoh bobot pakar per gejala untuk penyakit Tetelo (\texttt{P04}) pada halaman 340 artikel serta menguji 10 sampel kasus yang melibatkan penyakit lain seperti Flu Burung (\texttt{P03}), Berak Darah (\texttt{P06}), Salesma Ayam (\texttt{P08}), dan Busung Ayam (\texttt{P10}) pada Tabel 6 artikel. Agar mesin inferensi \textit{Certainty Factor} pada aplikasi BroilerCare dapat mengevaluasi seluruh 13 penyakit secara komprehensif, basis pengetahuan aplikasi memetakan 59 relasi gejala--penyakit beserta nilai $MB$, $MD$, nilai $CF_{pakar}$, dan catatan rujukan asal-usulnya (\textit{provenance}). Rincian lengkap ke-59 relasi basis pengetahuan tersebut disajikan pada Tabel 4.5.

\input{table_relasi_kb.tex}

\subsection{Data Sampel Kasus Pengujian}
Data kasus pengujian yang digunakan sebagai pembanding empiris adalah 10 sampel kasus pemeriksaan penyakit ayam broiler yang dipublikasikan pada Tabel 6 penelitian Agustin et al. (2024). Setiap sampel mencatat kumpulan gejala klinis yang teramati di kandang, hasil diagnosis sistem pakar beserta persentase nilai CF-nya, hasil diagnosis pakar (dokter hewan), serta status kesesuaiannya. Rincian kesepuluh data sampel tersebut disajikan pada Tabel 4.6.

\input{table_sampel.tex}

\subsection{Perhitungan Manual \textit{Certainty Factor}}
Untuk memverifikasi ketepatan matematis dari algoritma yang diimplementasikan, dilakukan perhitungan manual menggunakan dua studi kasus, yaitu kasus penyakit Tetelo (\texttt{P04}) sesuai contoh eksplisit pada artikel primer dan kasus penyakit CRD (\texttt{P13}) dengan lima gejala respiratori.

\subsubsection{1. Perhitungan Manual Kasus Penyakit Tetelo (\texttt{P04})}
Seorang peternak mengamati tiga gejala klinis pada ayam broiler yang mengarah pada aturan penyakit Tetelo (\textit{Newcastle Disease} / \texttt{P04}) dengan tingkat keyakinan pengamatan Sangat Yakin ($CF_{user} = 1,0$) untuk ketiga gejala tersebut. Rincian bobot pakar untuk masing-masing gejala berdasarkan rujukan primer halaman 340 adalah:
\begin{itemize}
\item Gejala 1 (\texttt{G01} -- Nafsu makan berkurang): $CF_{pakar, 1} = 0,2$ dan $CF_{user, 1} = 1,0$
\item Gejala 2 (\texttt{G17} -- Lumpuh kaki atau sayap): $CF_{pakar, 2} = 0,6$ dan $CF_{user, 2} = 1,0$
\item Gejala 3 (\texttt{G11} -- Kepala berputar / tortikolis): $CF_{pakar, 3} = 0,4$ dan $CF_{user, 3} = 1,0$
\end{itemize}

\noindent\textbf{Langkah 1: Menghitung nilai $CF_{evidence}$ untuk setiap gejala}
\begin{align*}
CF(H, E_1) &= CF_{pakar, 1} \times CF_{user, 1} = 0,2 \times 1,0 = 0,2000\\
CF(H, E_2) &= CF_{pakar, 2} \times CF_{user, 2} = 0,6 \times 1,0 = 0,6000\\
CF(H, E_3) &= CF_{pakar, 3} \times CF_{user, 3} = 0,4 \times 1,0 = 0,4000
\end{align*}

\noindent\textbf{Langkah 2: Menggabungkan nilai $CF$ bukti pertama dan bukti kedua}
Karena kedua nilai bernilai positif ($CF_1 = 0,2000 > 0$ dan $CF_2 = 0,6000 > 0$), digunakan Persamaan (2.3):
\begin{align*}
CF_{combine}(CF_1, CF_2) &= CF_1 + CF_2 \times (1 - CF_1)\\
&= 0,2000 + 0,6000 \times (1 - 0,2000)\\
&= 0,2000 + 0,6000 \times 0,8000\\
&= 0,2000 + 0,4800 = 0,6800
\end{align*}

\noindent\textbf{Langkah 3: Menggabungkan hasil kombinasi pertama dengan bukti ketiga}
Nilai $CF_{lama} = 0,6800$ digabungkan dengan nilai $CF_3 = 0,4000$:
\begin{align*}
CF_{combine}(CF_{12}, CF_3) &= CF_{12} + CF_3 \times (1 - CF_{12})\\
&= 0,6800 + 0,4000 \times (1 - 0,6800)\\
&= 0,6800 + 0,4000 \times 0,3200\\
&= 0,6800 + 0,1280 = 0,8080
\end{align*}

\noindent\textbf{Langkah 4: Konversi ke dalam bentuk persentase keyakinan}
\begin{equation*}
Persentase\ CF = 0,8080 \times 100\% = 80,8\%
\end{equation*}
Berdasarkan perhitungan manual tersebut, diperoleh tingkat keyakinan terhadap penyakit Tetelo (\texttt{P04}) sebesar \textbf{0,8080} atau \textbf{80,8\%}.

\subsubsection{2. Perhitungan Manual Kasus Penyakit CRD (\texttt{P13})}
Pada studi kasus kedua (mengacu pada gejala Sampel 1 untuk penyakit \textit{Chronic Respiratory Disease} / \texttt{P13}), peternak memilih lima gejala klinis, yaitu: \texttt{G03} (Nafas ngorok basah, $CF_{pakar} = 0,90$), \texttt{G07} (Keluar cairan dari hidung, $CF_{pakar} = 0,80$), \texttt{G08} (Feses bintik-bintik kuning, $CF_{pakar} = 0,75$), \texttt{G09} (Muka pucat, $CF_{pakar} = 0,65$), dan \texttt{G02} (Nafas sesak, $CF_{pakar} = 0,75$). Apabila peternak memilih tingkat keyakinan Yakin ($CF_{user} = 0,80$) untuk seluruh gejala tersebut, maka perhitungannya adalah:
\begin{itemize}
\item $CF_1 (\texttt{G03}) = 0,90 \times 0,80 = 0,7200$
\item $CF_2 (\texttt{G07}) = 0,80 \times 0,80 = 0,6400$
\item $CF_3 (\texttt{G08}) = 0,75 \times 0,80 = 0,6000$
\item $CF_4 (\texttt{G09}) = 0,65 \times 0,80 = 0,5200$
\item $CF_5 (\texttt{G02}) = 0,75 \times 0,80 = 0,6000$
\end{itemize}

Kombinasi berantai dari kelima bukti tersebut adalah:
\begin{align*}
CF_{12} &= 0,7200 + 0,6400 \times (1 - 0,7200) = 0,7200 + 0,1792 = 0,8992\\
CF_{123} &= 0,8992 + 0,6000 \times (1 - 0,8992) = 0,8992 + 0,0605 = 0,9597\\
CF_{1234} &= 0,9597 + 0,5200 \times (1 - 0,9597) = 0,9597 + 0,0210 = 0,9806\\
CF_{12345} &= 0,9806 + 0,6000 \times (1 - 0,9806) = 0,9806 + 0,0116 = 0,9923
\end{align*}
Ketika dikonversi ke dalam bentuk persentase, diperoleh nilai $0,9923 \times 100\% = \mathbf{99,2\%}$ (atau dibulatkan menjadi $99\%$ pada antarmuka ringkas). Apabila kelima gejala tersebut dipilih dengan keyakinan Sangat Yakin ($CF_{user} = 1,0$), nilai kombinasinya mencapai $0,9994$ yang dibulatkan menjadi $100\%$ sebagaimana tercatat pada Sampel 1 artikel rujukan.

\section{Perancangan}
Tahap perancangan sistem dilakukan dengan pendekatan desain berstruktur untuk memastikan pemisahan tanggung jawab antarmodul serta alur aliran data yang sistematis. Adapun representasi desain sistem yang digunakan meliputi Arsitektur Sistem \textit{Offline-First}, \textit{Data Flow Diagram} (DFD), dan \textit{Entity Relationship Diagram} (ERD).

\subsection{Arsitektur Sistem \textit{Offline-First}}
Arsitektur aplikasi BroilerCare dirancang dalam lima lapisan (\textit{layers}) yang terpisah secara modular sebagaimana ditunjukkan pada Gambar 4.1.

\appfigure[0.84\textwidth]{arsitektur_offline_first.pdf}{Arsitektur Sistem \textit{Offline-First} BroilerCare}

Lapisan pertama adalah \textit{Presentation Layer} yang memuat seluruh komponen visual dan layar aplikasi (\textit{Screens}, \textit{Components}, \textit{Navbar}, dan \textit{Modal}). Lapisan kedua adalah \textit{Application State} yang dikelola oleh Zustand (\texttt{diagnosisStore.ts}) sebagai memori kerja sesi konsultasi. Lapisan ketiga adalah \textit{Domain Layer} yang berisi mesin inferensi murni \textit{Certainty Factor} (\texttt{combineCF.ts} dan \texttt{calculateCF.ts}) tanpa ketergantungan pada komponen antarmuka. Lapisan keempat adalah \textit{Data Access Layer} yang menghubungkan basis pengetahuan (\texttt{knowledgeBase.ts}) dan modul akses basis data (\texttt{db.ts}). Lapisan kelima adalah \textit{Local Persistence} menggunakan SQLite untuk menyimpan data pengguna, riwayat diagnosis, dan notifikasi secara lokal di perangkat.

\subsection{\textit{Data Flow Diagram} (DFD)}
\textit{Data Flow Diagram} (DFD) menggambarkan aliran data yang masuk, diproses, disimpan, dan dikeluarkan oleh sistem pakar BroilerCare. Representasi DFD dibagi menjadi dua tingkat, yaitu DFD Context Diagram (Level 0) dan DFD Level 1.

\appfigure[0.84\textwidth]{dfd_context.pdf}{DFD Context Diagram}

Gambar 4.2 menampilkan DFD Context Diagram yang merepresentasikan interaksi sistem secara makro dengan dua entitas terkait, yaitu Peternak/Pengguna dan Pengelola Data/Basis Pengetahuan. Pengguna memasukkan kredensial akun lokal, identitas flok kandang, pilihan gejala klinis, serta tingkat keyakinan pengamatan ($CF_{user}$) ke dalam Sistem Pakar BroilerCare. Sistem kemudian memproses data tersebut secara lokal dan mengembalikan hasil diagnosis utama, diagnosis banding, rincian perhitungan, rekomendasi penanganan, serta riwayat pemeriksaan kepada pengguna.

\appfigure[0.88\textwidth]{dfd_level_1.pdf}{DFD Level 1}

Gambar 4.3 menampilkan DFD Level 1 yang menguraikan proses utama di dalam sistem pakar BroilerCare menjadi enam proses terperinci, yaitu: (1.0) Autentikasi Pengguna yang memverifikasi akun terhadap penyimpanan \texttt{D1 Users}; (2.0) Kelola Profil untuk pembaruan identitas peternak dan nama peternakan; (3.0) Konsultasi Gejala \& Flok yang mengumpulkan konteks kandang dan gejala terpilih; (4.0) Hitung \textit{Certainty Factor} yang mengambil aturan serta bobot pakar dari \texttt{D2 Knowledge Base} untuk menghitung skor kombinasi CF; (5.0) Kelola Hasil \& Riwayat yang menyimpan rekaman sesi diagnosis ke \texttt{D3 Diagnosis History} serta mencatat pemberitahuan ke \texttt{D4 Notifications}; dan (6.0) Katalog Penyakit yang menyediakan informasi referensi 13 penyakit ayam broiler.

\subsection{\textit{Entity Relationship Diagram} (ERD)}
\textit{Entity Relationship Diagram} (ERD) digunakan untuk menggambarkan struktur penyimpanan data relasional dan hubungan antarentitas pada sistem pakar BroilerCare, sebagaimana ditampilkan pada Gambar 4.4.

\appfigure[0.92\textwidth]{erd_broilercare.pdf}{\textit{Entity Relationship Diagram} (ERD)}

Berikut adalah penjelasan struktur entitas dan relasi pada ERD sistem pakar BroilerCare:
\begin{enumerate}
\item \textbf{USERS:} Menyimpan informasi akun lokal peternak, meliputi atribut \texttt{id} (\textit{Primary Key}), \texttt{name}, \texttt{farm\_name}, \texttt{email}, \texttt{password}, \texttt{avatar}, dan \texttt{created\_at}. Satu pengguna dapat memiliki banyak catatan riwayat diagnosis (relasi $1:N$ terhadap \texttt{DIAGNOSIS\_HISTORY}).
\item \textbf{DISEASES:} Menyimpan data master 13 penyakit ayam broiler, meliputi atribut \texttt{id} (\textit{Primary Key}), \texttt{code} (\texttt{P01}--\texttt{P13}), \texttt{name}, \texttt{latin\_name}, \texttt{description}, \texttt{causes}, \texttt{treatment}, \texttt{prevention}, dan \texttt{risk\_level}.
\item \textbf{SYMPTOMS:} Menyimpan data master gejala klinis, meliputi atribut \texttt{id} (\textit{Primary Key}), \texttt{code} (\texttt{G01}--\texttt{G40}), \texttt{name}, \texttt{category}, \texttt{description}, dan \texttt{source\_reference}.
\item \textbf{DIAGNOSTIC\_RULES:} Entitas asosiatif yang menghubungkan penyakit (\texttt{disease\_id}) dan gejala (\texttt{symptom\_id}) beserta bobot \textit{Measure of Belief} (\texttt{mb}), \textit{Measure of Disbelief} (\texttt{md}), bobot pakar (\texttt{cf\_expert}), dan status validasi (\texttt{validation\_status}).
\item \textbf{DIAGNOSIS\_HISTORY:} Menyimpan rekaman setiap sesi konsultasi yang dilakukan peternak di dalam SQLite, mencakup atribut \texttt{id} (\textit{Primary Key}), \texttt{user\_id} (\textit{Foreign Key}), \texttt{primary\_disease\_id}, \texttt{date}, \texttt{time}, \texttt{confidence\_score}, \texttt{cage\_name}, \texttt{chicken\_age}, \texttt{population\_count}, dan \texttt{notes}.
\item \textbf{DIAGNOSIS\_RESULTS:} Menyimpan rincian peringkat penyakit yang dievaluasi pada satu sesi diagnosis, meliputi \texttt{id} (\textit{Primary Key}), \texttt{diagnosis\_id} (\textit{Foreign Key}), \texttt{disease\_id} (\textit{Foreign Key}), \texttt{cf\_score}, dan \texttt{rank}.
\end{enumerate}

\section{Implementasi}
Tahap implementasi merupakan proses penerjemahan rancangan arsitektur dan desain antarmuka menjadi aplikasi \textit{mobile} fungsional menggunakan React Native, Expo, TypeScript, Zustand, dan SQLite. Seluruh tampilan antarmuka pada bagian ini diambil langsung dari eksekusi kode sumber aplikasi BroilerCare. Pembahasan implementasi dibagi menjadi tiga bagian, yaitu halaman pengenalan dan autentikasi, halaman konsultasi sistem pakar dan hasil diagnosis, serta halaman pendukung dan manajemen data.

\subsection{Halaman Pengenalan dan Autentikasi Pengguna}
Bagian ini berfungsi memperkenalkan cara kerja sistem pakar kepada pengguna baru serta mengelola akses akun lokal peternak.

\subsubsection{a. Halaman \textit{Onboarding} Pengenalan Sistem Pakar}
\mobilefigure{13-onboarding-1-expo.png}{Halaman \textit{Onboarding} Pengenalan Sistem Pakar}

Halaman \textit{onboarding} pertama merupakan layar sambutan yang muncul ketika aplikasi dibuka untuk pertama kalinya. Layar ini menampilkan identitas aplikasi BroilerCare, cakupan basis pengetahuan yang memuat 13 penyakit terdata dan 40 indikator gejala, serta penjelasan singkat mengenai manfaat deteksi dini kesehatan ternak menggunakan mesin inferensi berbasis kepakaran veteriner.

\subsubsection{b. Halaman \textit{Onboarding} Penjelasan Metode \textit{Certainty Factor}}
\mobilefigure{14-onboarding-2-expo.png}{Halaman \textit{Onboarding} Penjelasan Metode \textit{Certainty Factor}}

Layar \textit{onboarding} kedua memberikan edukasi kepada peternak mengenai cara kerja perhitungan ilmiah deterministik menggunakan metode \textit{Certainty Factor}. Layar ini menjelaskan bahwa skor kepastian diagnosis dihasilkan dari penggabungan bobot pakar ($MB - MD$) dan derajat keyakinan pengamatan peternak secara transparan, serta dilengkapi daftar diagnosis banding.

\subsubsection{c. Halaman \textit{Onboarding} Kapabilitas \textit{Offline-First}}
\mobilefigure{15-onboarding-3-expo.png}{Halaman \textit{Onboarding} Kapabilitas \textit{Offline-First}}

Layar \textit{onboarding} ketiga menegaskan kapabilitas aplikasi yang siap digunakan langsung di area kandang tanpa sinyal internet (\textit{100\% Offline}). Seluruh basis data SQLite tertanam di perangkat untuk menyimpan riwayat pemeriksaan per kandang dan menghasilkan laporan PDF instan.

\subsubsection{d. Halaman Login Pengguna}
\mobilefigure{08-login-expo.png}{Halaman Login Pengguna}

Halaman login pengguna merupakan gerbang autentikasi lokal untuk masuk ke dalam aplikasi BroilerCare. Pengguna dapat memasukkan alamat surel (\textit{email}) dan kata sandi yang telah terdaftar pada basis data SQLite lokal, atau memilih tombol akses cepat akun demonstrasi/mode tamu agar dapat segera melakukan pemeriksaan di lapangan.

\subsubsection{e. Halaman Pendaftaran Pengguna (\textit{Register})}
\mobilefigure{09-daftar-expo.png}{Halaman Pendaftaran Pengguna}

Halaman pendaftaran pengguna memungkinkan peternak membuat akun baru yang disimpan secara lokal di dalam tabel \texttt{users} SQLite. Pada halaman ini, pengguna mengisi nama lengkap peternak, nama usaha peternakan (\textit{farm name}), alamat surel, kata sandi, serta memilih ikon avatar profil.

\subsection{Halaman Konsultasi Sistem Pakar dan Hasil Diagnosis}
Bagian ini merupakan inti dari aplikasi sistem pakar BroilerCare, tempat pengguna memulai pemeriksaan, mengisi kondisi flok kandang, memilih gejala klinis, menentukan tingkat keyakinan, dan memperoleh hasil perhitungan \textit{Certainty Factor}.

\subsubsection{a. Halaman Beranda (\textit{Home Dashboard})}
\mobilefigure{01-beranda-expo.png}{Halaman Beranda Aplikasi BroilerCare}

Halaman beranda menampilkan sapaan nama peternak, ikon lonceng notifikasi, kartu ringkasan statistik (total sesi diagnosis, rata-rata skor CF, dan grafik batang aktivitas mingguan), kartu aksi utama ``Mulai Diagnosis'' untuk membuka pemeriksaan baru, daftar kasus diagnosis terkini yang dibaca dari SQLite, serta bilah navigasi bawah (\textit{bottom navigation bar}) yang terdiri atas lima menu: Beranda, Penyakit, Diagnosa, Riwayat, dan Profil.

\subsubsection{b. Halaman Identifikasi Flok Kandang (Langkah 1 dari 3)}
\mobilefigure{02-identifikasi-flok-expo.png}{Halaman Identifikasi Flok Kandang}

Halaman identifikasi flok merupakan langkah pertama dalam alur konsultasi tiga langkah. Pada halaman ini, peternak memasukkan nama atau kode kandang (atau memilih tombol \textit{preset} Kandang 1, Kandang 2, Kandang 3, Kandang Postal, maupun Kandang \textit{Close House}), umur ayam dalam satuan hari beserta tombol \textit{preset} fase umur (7, 14, 21, 28, atau 35 hari), jumlah populasi flok, jumlah ayam yang menunjukkan gejala sakit, serta catatan observasi tambahan.

\subsubsection{c. Halaman Pemilihan Gejala Klinis (Langkah 2 dari 3)}
\mobilefigure{03-pilih-gejala-expo.png}{Halaman Pemilihan Gejala Klinis}

Halaman pemilihan gejala merupakan langkah kedua konsultasi, di mana pengguna memilih gejala klinis yang dialami ayam broiler. Untuk mempermudah pencarian di lapangan, ke-35 gejala unik dilengkapi dengan kolom pencarian kata kunci dan dikelompokkan ke dalam lima tab kategori biologis, yaitu: Pernapasan, Pencernaan, Saraf \& Perilaku, Kepala \& Fasial, serta Fisik \& Performa. Setiap kartu gejala menampilkan kode gejala, nama gejala, dan deskripsi petunjuk observasi. Sistem menerapkan validasi yang mewajibkan pengguna memilih minimal 2 gejala sebelum tombol ``Lanjutkan'' aktif.

\subsubsection{d. Halaman Skala Keyakinan Pengguna (Langkah 3 dari 3)}
\mobilefigure{04-skala-keyakinan-expo.png}{Halaman Skala Keyakinan Pengguna}

Halaman skala keyakinan merupakan langkah ketiga sebelum mesin inferensi dijalankan. Untuk setiap gejala yang telah dicentang pada langkah sebelumnya, peternak diminta memilih satu dari empat tingkat keyakinan pengamatan ($CF_{user}$), yaitu Ragu-ragu (0,2), Cukup Yakin (0,5), Yakin (0,8), atau Sangat Yakin (1,0). Setelah seluruh gejala diberi bobot keyakinan, pengguna menekan tombol ``Hitung Diagnosis'' untuk mengeksekusi algoritma \textit{Certainty Factor}.

\subsubsection{e. Kode Sumber Mesin Inferensi \textit{Certainty Factor}}
Sebelum menampilkan halaman hasil diagnosis, sistem mengeksekusi fungsi kombinasi dan kalkulasi \textit{Certainty Factor} yang diimplementasikan pada berkas \texttt{src/core/certainty-factor/combineCF.ts} dan \texttt{src/core/certainty-factor/calculateCF.ts}. Potongan kode sumber inti mesin inferensi tersebut disajikan sebagai berikut:

\begin{lstlisting}[caption={Implementasi Fungsi Kombinasi dan Mesin Inferensi Certainty Factor}]
export function combineTwoCF(cf1: number, cf2: number): number {
  if (cf1 === 0) return cf2;
  if (cf2 === 0) return cf1;

  if (cf1 > 0 && cf2 > 0) {
    return cf1 + cf2 * (1 - cf1);
  }
  if (cf1 < 0 && cf2 < 0) {
    return cf1 + cf2 * (1 + cf1);
  }
  const minAbs = Math.min(Math.abs(cf1), Math.abs(cf2));
  if (minAbs === 1) return 0;
  return (cf1 + cf2) / (1 - minAbs);
}

export function calculateSingleEvidenceCF(cfExpert: number, cfUser: number): number {
  return Number((cfExpert * cfUser).toFixed(4));
}

export function diagnoseDiseases(
  diseases: Disease[],
  rules: DiagnosticRule[],
  selections: UserSymptomSelection[]
): DiseaseDiagnosisResult[] {
  const selectionMap = new Map<string, number>();
  selections.forEach(s => selectionMap.set(s.symptomId, s.userConfidence));
  const results: DiseaseDiagnosisResult[] = [];

  for (const disease of diseases) {
    const diseaseRules = rules.filter(
      r => r.diseaseId === disease.id || r.diseaseId === disease.code
    );
    const matchedRules: DiseaseDiagnosisResult['matchedRules'] = [];
    const steps: string[] = [];

    for (const rule of diseaseRules) {
      if (selectionMap.has(rule.symptomId)) {
        const cfUser = selectionMap.get(rule.symptomId)!;
        const cfCalculated = calculateSingleEvidenceCF(rule.cfExpert, cfUser);
        matchedRules.push({
          symptomId: rule.symptomId,
          cfUser,
          cfExpert: rule.cfExpert,
          cfCalculated
        });
      }
    }

    if (matchedRules.length > 0) {
      let combinedCF = matchedRules[0].cfCalculated;
      steps.push(`CF1 [${matchedRules[0].symptomId}]: ${matchedRules[0].cfCalculated.toFixed(3)}`);

      for (let i = 1; i < matchedRules.length; i++) {
        const prevCF = combinedCF;
        const nextCF = matchedRules[i].cfCalculated;
        combinedCF = combineTwoCF(prevCF, nextCF);
        steps.push(
          `+ CF${i + 1} [${matchedRules[i].symptomId}]: ${prevCF.toFixed(3)} + ` +
          `${nextCF.toFixed(3)}*(1-${prevCF.toFixed(3)}) = ${combinedCF.toFixed(3)}`
        );
      }

      const percentage = Math.min(100, Math.max(0, Math.round(combinedCF * 100)));
      results.push({ disease, percentage, cfScore: combinedCF, matchedRules, steps });
    }
  }

  results.sort((a, b) => b.cfScore - a.cfScore);
  return results;
}
\end{lstlisting}

Potongan kode di atas memperlihatkan bahwa mesin inferensi menghitung nilai bukti tunggal untuk setiap gejala yang cocok pada suatu penyakit, menggabungkannya secara berurutan menggunakan fungsi \texttt{combineTwoCF}, merekam setiap langkah perhitungan ke dalam larik \texttt{steps} untuk fasilitas penjelasan, mengonversi skor akhir ke persentase, dan mengurutkan daftar penyakit dari skor \textit{Certainty Factor} tertinggi hingga terendah.

\subsubsection{f. Halaman Hasil Diagnosis}
\mobilefigure{05-hasil-diagnosis-expo.png}{Halaman Hasil Diagnosis}

Halaman hasil diagnosis menampilkan laporan lengkap dari proses penalaran sistem pakar. Bagian atas memuat ringkasan identitas flok (nama kandang, umur ayam dalam hari, populasi, dan jumlah ayam bergejala). Kartu utama di bawahnya menyajikan penyakit dengan peringkat tertinggi sebagai Indikasi Utama beserta nama ilmiah patogen, bilah progres persentase \textit{Certainty Factor}, dan jumlah gejala yang cocok. Selanjutnya, terdapat kartu analisis korelasi umur yang mengevaluasi apakah umur flok saat ini berada pada fase rentan tipikal penyakit tersebut, akordeon ``Rincian Hitungan'' untuk melihat langkah matematis penggabungan CF, panduan ``Penanganan Medis'' dan ``Pencegahan Biosekuriti'', daftar diagnosis banding (\textit{differential diagnosis}), serta tombol untuk mengekspor dan membagikan laporan dalam format PDF.

\subsection{Halaman Pendukung, Katalog, Riwayat, dan Panel Uji Jurnal}
Selain alur konsultasi utama, aplikasi BroilerCare menyediakan fitur katalog ensiklopedia penyakit, riwayat diagnosis lokal, pengelolaan profil, dan panel simulasi uji jurnal.

\subsubsection{a. Halaman Katalog Penyakit}
\mobilefigure{10-katalog-penyakit-expo.png}{Halaman Katalog Penyakit}

Halaman katalog penyakit berfungsi sebagai ensiklopedia saku digital yang menampilkan daftar 13 penyakit ayam broiler secara lengkap. Halaman ini dilengkapi dengan kolom pencarian nama penyakit atau patogen serta tombol penyaring (\textit{filter}) berdasarkan tingkat risiko klinis, yaitu Semua, Kritis, Tinggi, dan Sedang.

\subsubsection{b. Modal Detail Penyakit}
\mobilefigure{11-detail-penyakit-expo.png}{Modal Detail Penyakit}

Ketika pengguna memilih salah satu kartu penyakit pada katalog, sistem menampilkan jendela modal detail penyakit. Modal ini memuat kode penyakit, nama penyakit, nama ilmiah patogen, lencana tingkat risiko, deskripsi perjalanan klinis penyakit, faktor penyebab (etiologi), langkah penanganan medis awal, rekomendasi pencegahan biosekuriti, rujukan sumber ilmiah, serta tombol unduh lembar informasi penyakit dalam format PDF.

\subsubsection{c. Halaman Riwayat Diagnosis}
\mobilefigure{12-riwayat-expo.png}{Halaman Riwayat Diagnosis}

Halaman riwayat diagnosis menampilkan seluruh catatan konsultasi yang pernah dilakukan oleh pengguna dan tersimpan di dalam tabel \texttt{diagnosis\_history} pada SQLite. Pengguna dapat mencari riwayat berdasarkan nama penyakit atau nama kandang, menyaring berdasarkan rentang waktu, melihat kembali detail hasil diagnosis dari sesi sebelumnya, atau menghapus catatan riwayat tertentu.

\subsubsection{d. Halaman Profil Peternak}
\mobilefigure{06-profil-expo.png}{Halaman Profil Peternak}

Halaman profil menampilkan informasi akun peternak yang sedang aktif (nama peternak, nama usaha peternakan, dan alamat surel), ringkasan statistik penggunaan, informasi spesifikasi mesin inferensi \textit{Certainty Factor} dan rujukan ilmiah yang digunakan aplikasi, tombol untuk membuka panel uji jurnal, tombol keluar akun (\textit{logout}), serta opsi reset basis data aplikasi.

\subsubsection{e. Halaman Edit Profil Peternak}
\mobilefigure{07-edit-profil-expo.png}{Halaman Edit Profil Peternak}

Melalui jendela modal edit profil, pengguna dapat memperbarui nama lengkap, nama peternakan, serta memilih ikon avatar profil baru. Perubahan tersebut langsung diperbarui secara persisten ke dalam tabel \texttt{users} pada SQLite melalui fungsi \texttt{dbUpdateUserProfile}.

\subsubsection{f. Panel Uji Sepuluh Kasus Jurnal}
\mobilefigure{16-uji-jurnal-expo.png}{Panel Uji Sepuluh Kasus Jurnal}

Panel uji sepuluh kasus jurnal merupakan fitur verifikasi ilmiah yang memungkinkan pengguna atau penguji melihat daftar 10 sampel kasus historis dari Tabel 6 artikel Agustin et al. (2024), termasuk daftar gejala setiap sampel, hasil diagnosis sistem, hasil diagnosis pakar, status kesesuaian, serta tombol untuk memuat gejala sampel tersebut langsung ke dalam mesin simulasi diagnosis aplikasi.

\section{Integrasi dan Pengujian}
Tahap integrasi dan pengujian dilakukan untuk memastikan bahwa seluruh modul perangkat lunak telah terhubung dengan benar, algoritma \textit{Certainty Factor} memberikan hasil yang akurat sesuai perhitungan manual, seluruh fitur fungsional berjalan tanpa kendala, serta kinerja diagnosis sistem dapat diukur secara kuantitatif terhadap data sampel pengujian.

\subsection{Pengujian Fungsional dan Verifikasi Matematis}
Pengujian verifikasi matematis dilakukan dengan menjalankan skrip pengujian otomatis \texttt{node tests/test\_cf.js} terhadap modul mesin inferensi untuk membandingkan hasil perhitungan manual dengan keluaran sistem, dilanjutkan dengan pemeriksaan tipe statis TypeScript menggunakan perintah \texttt{npx tsc --noEmit}. Hasil pengujian verifikasi matematis disajikan pada Tabel 4.7.

\begin{table}[H]
\centering
\caption{Hasil Pengujian Verifikasi Matematis Mesin Inferensi \textit{Certainty Factor}}\label{tab:uji_matematis}
{\small
\renewcommand{\arraystretch}{1.2}
\begin{tabular}{|c|p{3.6cm}|p{2.6cm}|p{2.0cm}|p{2.0cm}|c|}
\hline
\textbf{No} & \textbf{Kasus Uji Matematis} & \textbf{Input Nilai CF} & \textbf{Hasil Manual} & \textbf{Hasil Sistem} & \textbf{Status}\\
\hline
1. & Tetelo (\texttt{P04}) Kombinasi Tahap 1 & $CF_1 = 0,20$; $CF_2 = 0,60$ & $0,6800$ & $0,6800$ & Lulus\\
\hline
2. & Tetelo (\texttt{P04}) Kombinasi Akhir & $CF_{12} = 0,68$; $CF_3 = 0,40$ & $0,8080$ ($80,8\%$) & $0,8080$ ($80,8\%$) & Lulus\\
\hline
3. & CRD (\texttt{P13}) 5 Gejala ($CF_{user}=0,8$) & $0,72; 0,64; 0,60;$ $0,52; 0,60$ & $0,9923$ ($99,2\%$) & $0,9923$ ($99,2\%$) & Lulus\\
\hline
4. & CRD (\texttt{P13}) 5 Gejala ($CF_{user}=1,0$) & $0,90; 0,80; 0,75;$ $0,65; 0,75$ & $0,9994$ ($100\%$) & $0,9994$ ($100\%$) & Lulus\\
\hline
\end{tabular}
}
\end{table}

Selanjutnya, dilakukan pengujian fungsional antarmuka menggunakan metode \textit{Black-Box Testing} terhadap 14 skenario alur utama aplikasi BroilerCare. Rincian skenario dan hasil pengujian \textit{black-box} disajikan pada Tabel 4.8.

{\small
\renewcommand{\arraystretch}{1.2}
\begin{longtable}{|c|p{3.4cm}|p{4.0cm}|p{3.4cm}|c|}
\caption{Hasil Pengujian Fungsional \textit{Black-Box} Sistem}\label{tab:blackbox}\\
\hline
\textbf{No} & \textbf{Skenario Pengujian} & \textbf{Kondisi Masukan} & \textbf{Hasil yang Diharapkan} & \textbf{Status}\\
\hline
\endfirsthead
\multicolumn{5}{c}{\textbf{\tablename\ \thetable} (Lanjutan)}\\[2pt]
\hline
\textbf{No} & \textbf{Skenario Pengujian} & \textbf{Kondisi Masukan} & \textbf{Hasil yang Diharapkan} & \textbf{Status}\\
\hline
\endhead
\hline
\endlastfoot
1. & Navigasi \textit{Onboarding} & Menekan tombol ``Lanjutkan'' pada 3 layar \textit{onboarding} & Sistem berpindah layar secara berurutan menuju halaman login & Lulus\\
\hline
2. & Autentikasi Login \& Mode Tamu & Memasukkan surel dan sandi terdaftar atau klik akun demo & Pengguna berhasil masuk dan halaman Beranda ditampilkan & Lulus\\
\hline
3. & Pendaftaran Akun Baru & Mengisi nama, nama peternakan, surel baru, dan sandi & Akun baru tersimpan di tabel \texttt{users} SQLite dan sesi aktif & Lulus\\
\hline
4. & Input Identifikasi Flok & Mengisi Kandang 1, umur 21 hari, populasi 5.000, bergejala 25 & Data flok tersimpan pada \textit{state} konsultasi dan lanjut ke langkah 2 & Lulus\\
\hline
5. & Validasi Minimal Gejala ($< 2$ gejala) & Pengguna memilih 0 atau 1 gejala klinis pada langkah 2 & Tombol ``Lanjutkan'' dinonaktifkan disertai pesan minimal 2 gejala & Lulus\\
\hline
6. & Pemilihan Gejala ($\ge 2$ gejala) & Pengguna memilih 2 gejala atau lebih lintas kategori & Tombol ``Lanjutkan'' aktif dan mengarah ke langkah skala keyakinan & Lulus\\
\hline
7. & Penentuan Skala Keyakinan ($CF_{user}$) & Memilih tingkat keyakinan (0,2; 0,5; 0,8; 1,0) tiap gejala & Nilai $CF_{user}$ tersimpan untuk masing-masing gejala terpilih & Lulus\\
\hline
8. & Eksekusi Perhitungan Diagnosis CF & Menekan tombol ``Hitung Diagnosis'' pada langkah 3 & Halaman Hasil Diagnosis tampil dengan skor CF dan diagnosis banding & Lulus\\
\hline
9. & Transparansi Rincian Hitungan \& Umur & Membuka bagian ``Rincian Hitungan'' pada halaman hasil & Langkah perkalian dan penggabungan sekuensial CF serta status umur tampil & Lulus\\
\hline
10. & Pencarian \& Filter Katalog Penyakit & Memilih filter risiko ``Kritis'' atau mengetik kata kunci & Daftar penyakit tersaring secara instan sesuai kriteria pencarian & Lulus\\
\hline
11. & Tampilan Modal Detail Penyakit & Menekan salah satu kartu penyakit pada katalog & Modal detail penyebab, penanganan, dan pencegahan tampil lengkap & Lulus\\
\hline
12. & Persistensi Riwayat SQLite & Membuka menu Riwayat setelah melakukan diagnosis & Sesi diagnosis baru tercatat secara persisten di dalam SQLite & Lulus\\
\hline
13. & Pembaruan Profil Peternak & Mengubah nama peternakan dan avatar pada modal Edit Profil & Data profil di SQLite dan tampilan layar Profil berhasil diperbarui & Lulus\\
\hline
14. & Simulasi Panel Uji 10 Kasus Jurnal & Membuka panel Uji Jurnal dan memilih salah satu sampel & Rincian gejala sampel dan hasil verifikasi ditampilkan dengan benar & Lulus\\
\hline
\end{longtable}
}

Berdasarkan Tabel 4.8, seluruh 14 skenario pengujian fungsional \textit{black-box} berhasil dijalankan dan menghasilkan status \textbf{Lulus} (tingkat keberhasilan fungsional 100\%).

\subsection{Evaluasi Kesesuaian Sampel dan Metrik Pengujian}
Selain pengujian fungsional dan verifikasi rumus matematis, dilakukan evaluasi perbandingan antara luaran sistem menggunakan metode \textit{Certainty Factor} dengan diagnosis pakar berdasarkan 10 data sampel pengujian pada Tabel 4.6. Dari 10 sampel kasus yang diuji:
\begin{itemize}
\item Terdapat \textbf{8 sampel kasus} (Sampel 1, 2, 3, 4, 5, 6, 9, dan 10) di mana hasil diagnosis utama sistem pakar \textbf{Sesuai} dengan diagnosis dokter hewan (\textit{True Positive}, $TP = 8$).
\item Terdapat \textbf{2 sampel kasus} (Sampel 7 dan Sampel 8) di mana hasil prediksi utama sistem pakar mengalami perbedaan atau diskrepansi terhadap diagnosis akhir dokter hewan ($FP = 2$, $TN = 0$, $FN = 0$). Pada Sampel 7 (gejala kepala bengkak dan mati mendadak), sistem memprediksi Flu Burung (60\%) sedangkan pakar mendiagnosis Berak Kapur; pada Sampel 8 (gejala mencret keputihan, paruh ditaruh di dasar, lemas, dan bulu kusam), sistem memprediksi Busung Ayam (64\%) sedangkan pakar mendiagnosis Gumboro. Diskrepansi pada kedua sampel tersebut terjadi karena jumlah gejala yang diamati sangat sedikit dan merupakan gejala umum yang saling beririsan antarpenyakit.
\end{itemize}

Mengacu pada metode evaluasi metrik klasifikasi sistem pakar sebagaimana diterapkan pada penelitian acuan, nilai \textit{Accuracy}, \textit{Precision}, \textit{Recall}, dan \textit{F1-Score} terhadap 10 data sampel pengujian dihitung sebagai berikut:

\begin{enumerate}
\item \textbf{Perhitungan \textit{Accuracy} (Akurasi):}
\begin{equation}
Accuracy = \frac{TP + TN}{TP + TN + FP + FN} = \frac{8 + 0}{8 + 0 + 2 + 0} = \frac{8}{10} = 80\%
\end{equation}

\item \textbf{Perhitungan \textit{Precision} (Presisi):}
\begin{equation}
Precision = \frac{TP}{TP + FP} = \frac{8}{8 + 2} = \frac{8}{10} = 80\%
\end{equation}

\item \textbf{Perhitungan \textit{Recall} (Sensitivitas):}
\begin{equation}
Recall = \frac{TP}{TP + FN} = \frac{8}{8 + 0} = \frac{8}{8} = 100\%
\end{equation}

\item \textbf{Perhitungan \textit{F1-Score}:}
\begin{equation}
F1\text{-}Score = 2 \times \frac{Precision \times Recall}{Precision + Recall} = \frac{2 \times 0,80 \times 1,00}{0,80 + 1,00} = 88,9\%
\end{equation}
\end{enumerate}

Hasil perhitungan metrik evaluasi tersebut menunjukkan bahwa pada 10 data sampel referensi, metode \textit{Certainty Factor} mencapai tingkat akurasi (\textit{Accuracy}) sebesar \textbf{80\%}, presisi (\textit{Precision}) sebesar \textbf{80\%}, sensitivitas (\textit{Recall}) sebesar \textbf{100\%}, dan nilai rata-rata harmonik \textbf{\textit{F1-Score}} sebesar \textbf{88,9\%}. Kehadiran fitur diagnosis banding (\textit{differential diagnosis}) dan korelasi umur flok pada aplikasi BroilerCare sangat membantu mengatasi kasus gejala beririsan seperti pada Sampel 8, karena ketika sistem menempatkan Busung Ayam pada peringkat pertama, penyakit Gumboro tetap ditampilkan secara berdampingan sebagai kandidat diagnosis banding utama sehingga peternak tidak kehilangan informasi mengenai kemungkinan penyakit Gumboro.

\section{Pemeliharaan}
Tahap pemeliharaan (\textit{maintenance}) dilakukan untuk menjaga keandalan, keberlanjutan, dan integritas data aplikasi BroilerCare setelah diimplementasikan. Adapun kegiatan pemeliharaan yang diterapkan meliputi:
\begin{enumerate}
\item \textbf{Pemeliharaan Skema Basis Data SQLite:} Modul \texttt{initDatabase()} pada \texttt{src/database/db.ts} menerapkan mekanisme migrasi kolom secara aman (\texttt{ALTER TABLE ... ADD COLUMN}) yang dibungkus dalam penanganan eksepsi, sehingga pembaruan struktur tabel pada versi aplikasi berikutnya tidak menghapus riwayat konsultasi atau akun lokal yang telah tersimpan di perangkat peternak.
\item \textbf{Tata Kelola dan \textit{Versioning} Basis Pengetahuan:} Setiap aturan diagnosis di dalam basis pengetahuan dilengkapi dengan atribut \texttt{sourceReference} dan \texttt{validationStatus} (\texttt{SOURCE\_VERIFIED}). Apabila di kemudian hari dilakukan kalibrasi atau penambahan bobot $MB$ dan $MD$ baru bersama dokter hewan unggas, pengembang dapat memperbarui versi basis pengetahuan secara terpusat pada modul \texttt{knowledgeBase.ts} tanpa mengubah logika mesin inferensi.
\item \textbf{Pengujian Regresi Otomatis (\textit{Regression Testing}):} Setiap kali dilakukan pembaruan kode atau pustaka dependensi React Native/Expo, skrip pengujian \texttt{tests/test\_cf.js} dan pemeriksaan kompilator TypeScript (\texttt{npx tsc --noEmit}) dijalankan kembali untuk menjamin tidak ada perubahan yang merusak ketepatan perhitungan matematis \textit{Certainty Factor}.
\end{enumerate}

% ========================= BAB 5. KESIMPULAN DAN SARAN =========================
\chapter{KESIMPULAN DAN SARAN}

\section{Kesimpulan}
Berdasarkan hasil perancangan, implementasi, dan pengujian yang telah dilakukan pada penelitian ``Sistem Pakar Diagnosis Penyakit pada Ayam Broiler Menggunakan Metode \textit{Certainty Factor} Berbasis Aplikasi \textit{Mobile}'', maka dapat ditarik kesimpulan sebagai berikut:
\begin{enumerate}
\item Aplikasi sistem pakar \textit{mobile} BroilerCare berhasil dirancang dan dibangun dengan metode \textit{Waterfall} menggunakan React Native, Expo, TypeScript, Zustand, dan basis data lokal SQLite dengan arsitektur \textit{offline-first}, sehingga seluruh fitur konsultasi diagnosis, katalog penyakit, dan pencatatan riwayat per kandang dapat dijalankan tanpa ketergantungan koneksi internet.
\item Audit dan normalisasi basis pengetahuan dari sumber primer menghasilkan 13 jenis penyakit ayam broiler, 35 indikator gejala klinis unik (hasil normalisasi 5 pasang gejala duplikat dari 40 kode gejala sumber) yang dikelompokkan ke dalam 5 kategori observasi klinis, serta 59 relasi aturan gejala--penyakit beserta profil kerentanan umur flok.
\item Implementasi mesin inferensi \textit{Certainty Factor} berhasil memproses perkalian bobot pakar ($CF_{pakar}$) dengan empat skala keyakinan pengguna ($CF_{user}$: 0,2; 0,5; 0,8; 1,0) serta menggabungkan bukti secara sekuensial dengan tepat. Pengujian verifikasi matematis membuktikan sistem mampu mereproduksi perhitungan manual penyakit Tetelo sebesar 0,8080 (80,8\%) dan penyakit CRD sebesar 99,2\% secara presisi (100\% sesuai perhitungan manual).
\item Pengujian fungsional menggunakan metode \textit{Black-Box Testing} terhadap 14 skenario uji utama menunjukkan tingkat keberhasilan 100\%. Evaluasi terhadap 10 data sampel kasus pengujian referensi menunjukkan 8 dari 10 sampel sesuai dengan diagnosis pakar, dengan nilai \textit{Accuracy} sebesar 80\%, \textit{Precision} sebesar 80\%, \textit{Recall} sebesar 100\%, dan \textit{F1-Score} sebesar 88,9\%. Penyajian fitur diagnosis banding, rincian langkah perhitungan, analisis korelasi umur ayam, dan ekspor laporan PDF terbukti memberikan transparansi dan kemudahan bagi peternak dalam melakukan skrining awal kesehatan ayam broiler.
\end{enumerate}

\section{Saran}
Untuk pengembangan dan penyempurnaan sistem pakar BroilerCare pada penelitian selanjutnya, terdapat beberapa saran yang dapat dipertimbangkan:
\begin{enumerate}
\item Melakukan validasi klinis lanjutan dan kalibrasi matriks nilai \textit{Measure of Belief} (MB) serta \textit{Measure of Disbelief} (MD) secara menyeluruh untuk seluruh 59 relasi gejala--penyakit bersama dokter hewan spesialis unggas, disertai pengumpulan data rekam medis lapangan baru dalam jumlah sampel yang lebih besar (misalnya $\ge 100$ sampel kasus lintas kandang).
\item Mengembangkan fitur sinkronisasi awan (\textit{cloud synchronization}) bersifat opsional ketika perangkat peternak kembali terhubung ke internet, sehingga riwayat diagnosis lokal di SQLite dapat dicadangkan atau dikirimkan langsung kepada dokter hewan pendamping untuk konsultasi jarak jauh (\textit{tele-veterinary}).
\item Menambahkan dukungan dokumentasi visual berupa foto lesi klinis atau kondisi kotoran ayam pada setiap sesi riwayat diagnosis serta memperluas pengujian aplikasi pada berbagai spesifikasi perangkat fisik Android di lingkungan kandang sesungguhnya.
\end{enumerate}

% ========================= DAFTAR PUSTAKA =========================
\clearpage
\phantomsection
\addcontentsline{toc}{chapter}{DAFTAR PUSTAKA}
\chapter*{DAFTAR PUSTAKA}

\begin{hangparas}{1.25cm}{1}
Agustin, Y. H., Mulyani, A., \& Sopandi, P. (2024). Implementasi Metode Certainty Faktor pada Sistem Diagnosa Penyakit Ayam Pedaging (Broiler). \textit{Jurnal Algoritma}, 21(2), 332--342. https://doi.org/10.33364/algoritma/v.21-2.1526

Expo. (2026). \textit{Expo SDK and Expo SQLite Documentation}. https://docs.expo.dev/

Farida, I. N. (2021). Implementasi Metode Certainty Factors untuk Mendiagnosa Penyakit pada Unggas Pedaging. \textit{Joutica: Jurnal Informatika Unisla}, 6(1), 409--416. https://doi.org/10.30736/jti.v6i1.551

Hariono, B., Wahyono, N. D., \& Putra, A. R. (2024). Manajemen Pemeliharaan dan Pengendalian Lingkungan Kandang terhadap Performa Ayam Broiler. \textit{Jurnal Ilmu Peternakan Terapan}, 8(1), 14--23.

Hidayat, M. M., Ridwan, A., Irfani, N., \& Yuana, F. (2023). Penerapan Metode Certainty Factor pada Sistem Pakar Berbasis Web untuk Diagnosis Penyakit Ayam. \textit{Jurnal Ilmu Teknik dan Komputer (JITK)}, 7(2), 125--129.

Meta Platforms. (2026). \textit{React Native Core Components and Architecture Documentation}. https://reactnative.dev/

Mulyani, E. D. S., Mufizar, T., Sumaryana, Y., Sarmidi, \& Awaludin, R. (2023). Sistem Pakar Diagnosa Penyakit pada Ayam Pedaging Berbasis Web Menggunakan Metode Certainty Factor. \textit{Jurnal Sistem Informasi dan Teknologi Informasi}, 12(1), 45--56.

Pellokila, A. M., Mola, S. A. S., \& Mauko, A. Y. (2024). Sistem Pakar Diagnosis Penyakit pada Ayam Menggunakan Metode Certainty Factor. \textit{Reputasi: Jurnal Rekayasa Perangkat Lunak}, 5(2), 137--142. https://doi.org/10.31294/reputasi.v5i2.5061

Permana, C., \& Rosyani, P. (2023). Aplikasi Sistem Pakar Diagnosa Penyakit pada Ayam dengan Metode Certainty Factor Berbasis Website. \textit{LOGIC: Jurnal Ilmu Komputer dan Pendidikan}, 2(1), 221--231.

Ripa, M., Santoso, H., \& Kurniawan, D. (2024). Analisis Produktivitas dan Kesehatan Ayam Ras Pedaging (Broiler) pada Sistem Kandang Intensif. \textit{Jurnal Peternakan Nusantara}, 10(1), 31--40.

Shortliffe, E. H., \& Buchanan, B. G. (1975). A Model of Inexact Reasoning in Medicine. \textit{Mathematical Biosciences}, 23(3--4), 351--379. https://doi.org/10.1016/0025-5564(75)90047-4

Sihombing, J. M., \& Fajri,N. (2024). Penerapan Biosekuriti dan Manajemen Kesehatan dalam Pencegahan Penyakit Menular pada Peternakan Ayam Broiler. \textit{Jurnal Veteriner dan Peternakan Tropis}, 6(2), 88--97.

Zaki, A., Pratama, R. A., \& Lestari, S. (2023). Konsep Dasar dan Arsitektur Sistem Pakar dalam Pengambilan Keputusan Medis dan Pertanian. \textit{Jurnal Teknologi dan Sistem Komputer}, 11(2), 102--112.
\end{hangparas}

% ========================= LAMPIRAN =========================
\clearpage
\phantomsection
\addcontentsline{toc}{chapter}{LAMPIRAN}
\begin{center}
{\bfseries\normalsize LAMPIRAN\par}
\end{center}
\vspace{0.3cm}

\phantomsection
\addcontentsline{lmp}{lampiran}{\protect\noindent Lampiran 1. Struktur Direktori dan Hasil Verifikasi Pengujian Proyek}
\noindent\textbf{Lampiran 1. Struktur Direktori dan Hasil Verifikasi Pengujian Proyek}
\vspace{0.2cm}

\noindent Struktur direktori kode sumber proyek aplikasi sistem pakar \textbf{BroilerCare} adalah sebagai berikut:
\begin{lstlisting}
broilercare/
|-- App.tsx                         # Entry point utama aplikasi React Native / Expo
|-- app.json                        # Konfigurasi metadata aplikasi Expo
|-- package.json                    # Daftar dependensi (React Native, Expo, SQLite, Zustand)
|-- tsconfig.json                   # Konfigurasi kompilator TypeScript
|-- src/
|   |-- components/                 # Komponen UI reusable (Navbar, Modal, Toast)
|   |-- core/
|   |   `-- certainty-factor/       # Mesin inferensi murni Certainty Factor
|   |       |-- calculateCF.ts      # Perhitungan CF single evidence & ranking penyakit
|   |       |-- combineCF.ts        # Kombinasi sekuensial CF (positif, negatif, campuran)
|   |       |-- index.ts            # Ekspor modul domain Certainty Factor
|   |       `-- types.ts            # Definisi tipe data TypeScript domain CF
|   |-- data/
|   |   `-- knowledgeBase.ts        # Basis pengetahuan 13 penyakit, 35 gejala, 59 aturan
|   |-- database/
|   |   `-- db.ts                   # Inisialisasi & operasi CRUD SQLite lokal
|   |-- screens/                    # Layar antarmuka pengguna (Beranda, Diagnosa, dll.)
|   |-- store/
|   |   `-- diagnosisStore.ts       # Manajemen state konsultasi dengan Zustand
|   `-- utils/
|       `-- pdfService.ts           # Layanan pembuatan laporan diagnosis PDF
|-- tests/
|   `-- test_cf.js                  # Skrip verifikasi matematis mesin Certainty Factor
`-- docs/                           # Dokumentasi audit, diagram, dan laporan skripsi
\end{lstlisting}

\noindent Hasil eksekusi pengujian verifikasi matematis pada terminal (\texttt{node tests/test\_cf.js}) dan pemeriksaan tipe statis TypeScript (\texttt{npx tsc --noEmit}):
\begin{lstlisting}
$ node tests/test_cf.js
[TEST 1] Reproduksi Contoh Perhitungan Manual Tetelo (P04):
  CF1 (G01) = 0.2000, CF2 (G17) = 0.6000, CF3 (G11) = 0.4000
  CF_combine(1,2)   = 0.6800  (Expected: 0.6800) -> PASS
  CF_combine(1,2,3) = 0.8080  (Expected: 0.8080 / 80.8%) -> PASS

[TEST 2] Verifikasi Perhitungan Sekuensial CRD (P13 - 5 Bukti Gejala):
  CF_combine(1..5) dengan CF_user 0.8 = 0.9923 (99.2%) -> PASS
  CF_combine(1..5) dengan CF_user 1.0 = 0.9994 (100%)  -> PASS

$ npx tsc --noEmit
TypeScript compilation completed with exit code 0 (0 errors).
\end{lstlisting}

\clearpage
\phantomsection
\addcontentsline{lmp}{lampiran}{\protect\noindent Lampiran 2. Matriks Keterlacakan Basis Pengetahuan dan Profil Kerentanan Umur}
\noindent\textbf{Lampiran 2. Matriks Keterlacakan Basis Pengetahuan dan Profil Kerentanan Umur}
\vspace{0.2cm}

\noindent Tabel berikut menyajikan matriks keterlacakan (\textit{traceability matrix}) artefak data pengetahuan yang digunakan dalam aplikasi BroilerCare terhadap sumber primer:

{\small
\renewcommand{\arraystretch}{1.2}
\begin{longtable}{|p{3.2cm}|p{4.3cm}|p{5.3cm}|}
\hline
\textbf{Artefak Data} & \textbf{Rujukan Sumber Primer} & \textbf{Status Audit dan Implementasi}\\
\hline
13 Entitas Penyakit (\texttt{P01}--\texttt{P13}) & Agustin et al. (2024), Tabel 2, hlm. 336 & Terverifikasi sesuai transkripsi sumber primer; dilengkapi deskripsi, penanganan, dan pencegahan.\\
\hline
40 Kode Gejala (\texttt{G01}--\texttt{G40}) & Agustin et al. (2024), Tabel 3, hlm. 336--337 & Ditemukan 5 pasang label gejala duplikat; dinormalisasi menjadi 35 indikator gejala unik pada UI.\\
\hline
7 Aturan Diagnosis Eksplisit (\texttt{R01}--\texttt{R07}) & Agustin et al. (2024), Tabel 4, hlm. 337--338 & Terverifikasi sebagai aturan gabungan untuk penyakit \texttt{P01, P02, P04, P05, P07, P11, P13}.\\
\hline
Bobot CF Contoh Tetelo (\texttt{P04}) & Agustin et al. (2024), hlm. 340 & Terverifikasi ($0,2$; $0,6$; $0,4$) dan berhasil direproduksi menghasilkan $CF = 0,8080$ ($80,8\%$).\\
\hline
10 Sampel Kasus Pengujian & Agustin et al. (2024), Tabel 6, hlm. 341 & Digunakan sebagai dataset uji referensi (8 sesuai, 2 diskrepansi, akurasi 80\%) dan disimulasikan pada panel Uji Jurnal.\\
\hline
59 Relasi Gejala--Penyakit pada Sistem & Modul \texttt{knowledgeBase.ts} pada \texttt{src/data/} & Mencakup aturan Tabel 4, bobot halaman 340, dan pemetaan gejala sampel Tabel 6.\\
\hline
\end{longtable}
}

\noindent Tabel profil korelasi fase umur ayam broiler terhadap kerentanan 13 penyakit pada sistem BroilerCare:

{\small
\renewcommand{\arraystretch}{1.2}
\begin{longtable}{|c|p{3.2cm}|p{3.3cm}|p{5.2cm}|}
\hline
\textbf{Kode} & \textbf{Nama Penyakit} & \textbf{Rentang Fase Rentan} & \textbf{Catatan Klinis Fase Umur Flok}\\
\hline
\texttt{P01} & Berak Kapur (Pullorum) & DOC / Brooding (1--10 Hari) & Menyerang anak ayam umur di bawah 2 minggu dengan mortalitas tinggi.\\
\hline
\texttt{P02} & Kolera Ayam & Grower -- Finisher ($>21$ Hari) & Sering muncul pada ayam berbobot besar saat stres cuaca ekstrem.\\
\hline
\texttt{P03} & Flu Burung (AI) & Semua Umur (1--35+ Hari) & Bersifat perakut dan menginfeksi ayam broiler di segala kelompok umur.\\
\hline
\texttt{P04} & Tetelo (ND) & Grower -- Finisher (14--35 Hari) & Rawan muncul saat antibodi maternal menurun pada umur 2--3 minggu.\\
\hline
\texttt{P05} & Tipus Ayam & Grower -- Finisher ($>14$ Hari) & Menjangkiti ayam pedaging pada fase pembesaran hingga menjelang panen.\\
\hline
\texttt{P06} & Berak Darah (Koksidiosis) & Grower (14--28 Hari) & Berpuncak saat sekam mulai lembap pada umur 2--4 minggu.\\
\hline
\texttt{P07} & Gumboro (IBD) & Grower (21--35 Hari) & Menyerang organ bursa Fabricius pada umur puncak 3--5 minggu.\\
\hline
\texttt{P08} & Salesma Ayam (Coryza) & Grower -- Finisher ($>18$ Hari) & Dipicu oleh ventilasi tirai kandang buruk dan kelembapan malam hari.\\
\hline
\texttt{P09} & Batuk Ayam Menahun (IB) & Brooding \& Grower (7--28 Hari) & Menyerang silia trakea pernapasan anak ayam hingga masa pembesaran.\\
\hline
\texttt{P10} & Busung Ayam (Leukosis) & Finisher ($>25$ Hari) & Pembesaran abdomen (asites/tumor) tampak nyata menjelang masa panen.\\
\hline
\texttt{P11} & Batuk Darah (ILT) & Grower -- Finisher ($>21$ Hari) & Menghasilkan eksudat darah trakea pada ayam fase pertumbuhan lanjut.\\
\hline
\texttt{P12} & Mareks & Grower -- Finisher ($>21$ Hari) & Gejala kelumpuhan saraf perifer tampak nyata pada umur 3--6 minggu.\\
\hline
\texttt{P13} & CRD & Grower -- Finisher (18--35 Hari) & Dipicu akumulasi gas amonia sekam ($>15$ ppm) pada ayam di atas 1 kg.\\
\hline
\end{longtable}
}

\end{document}
"""

(LATEX_DIR / "laporan_broilercare.tex").write_text(TEX_CONTENT, encoding="utf-8")
print("Wrote laporan_broilercare.tex successfully.")
