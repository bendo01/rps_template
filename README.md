# Template Dokumen Rencana Pembelajaran Semester (RPS) - LaTeX

**Institut Teknologi Kesehatan Tritunas Nasional (ITEKES Tritunas)**

Repository ini berisi template dokumen standar resmi **Rencana Pembelajaran Semester (RPS)** berbasis **LaTeX**, yang dirancang dengan tata letak lanskap presisi tinggi (*strict 3-page layout*). Template ini merupakan alternatif modern pengganti dokumen pengolah kata (*Word / .docx*) konvensional demi menjamin kerapian tabel, konsistensi tipografi, dan kemudahan kolaborasi versi perkuliahan.

---

## Daftar Berkas Utama

| Berkas | Deskripsi |
| :--- | :--- |
| **`rps_template.tex`** | Template standar generik dengan variabel yang mudah diganti untuk berbagai program studi dan mata kuliah. |
| **`rps_TTN60303_S1_Gizi.tex`** | Berkas RPS terisi lengkap untuk mata kuliah **Sistem Teknologi Informasi (TTN60303)** - **Program Studi S1 Gizi**. |
| **`logo.png`** | Logo resmi institusi dengan rasio dan resolusi yang telah disesuaikan secara presisi untuk header tabel. |
| **`RPS_TEKNOLOGI INFORMASI ITEKES TRITUNAS_1.docx`** | Dokumen Microsoft Word referensi asli. |
| **`.gitignore`** | Konfigurasi pembersihan berkas *build/auxiliary* LaTeX. |

---

## Perangkat Lunak LaTeX yang Dibutuhkan

Untuk mengompilasi berkas `.tex` menjadi `.pdf`, Anda dapat menggunakan salah satu distribusi dan compiler LaTeX berikut:

### 1. Tectonic (Sangat Direkomendasikan / *Recommended*)

[Tectonic](https://tectonic-typesetting.github.io/) adalah modern LaTeX engine berbasis Rust yang mandiri (*self-contained*). Keunggulannya:

- Mengunduh paket-paket CTAN yang dibutuhkan secara otomatis pada saat kompilasi pertama.
- Tidak memerlukan instalasi TeX Live berukuran gigabyte.
- Kompilasi multi-pass otomatis untuk menyelesaikan referensi tabel dan halaman.

**Cara Instalasi Tectonic:**

- **Linux / macOS**:

  ```bash
  curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh
  # atau via Homebrew:
  brew install tectonic
  # atau via Cargo:
  cargo install tectonic
  ```

- **Windows**:

  ```powershell
  # Menggunakan Scoop:
  scoop install tectonic
  # atau menggunakan WinGet:
  winget install tectonic
  ```

---

### 2. TeX Live (Standar Linux & Lintas Platform)

Jika menggunakan distribusi TeX Live:

- **Arch Linux / Manjaro / EndeavourOS:**

  ```bash
  sudo pacman -S texlive-meta texlive-binextra biber
  ```

- **Ubuntu / Debian / Linux Mint:**

  ```bash
  sudo apt-get update
  sudo apt-get install -y texlive-latex-base texlive-latex-extra texlive-fonts-recommended texlive-lang-other
  ```

  *(Atau instal `texlive-full` jika ingin seluruh koleksi paket terpasang).*

- **macOS (MacTeX):**
  Unduh dan instal paket installer dari [tug.org/mactex](https://www.tug.org/mactex/).

- **Windows (MiKTeX):**
  Unduh installer dari [miktex.org](https://miktex.org/). Pastikan opsi *"Install missing packages on-the-fly"* diatur ke **Yes**.

---

## Paket-Paket LaTeX yang Digunakan (*Required Packages*)

Berkas template menggunakan pustaka standar LaTeX yang umumnya tersedia pada distribusi standar:

- `geometry`: Mengatur margin kertas lanskap A4 (`left=1.0cm, right=1.0cm, top=0.8cm, bottom=1.4cm, footskip=0.6cm`).
- `graphicx`: Pemuatan logo institusi (`logo.png`).
- `xcolor`, `colortbl`: Pewarnaan sel tabel, baris header, dan aksen warna resmi (`rpsblue`, `rpslightblue`, `rpsdarkblue`).
- `tabularx`, `xltabular`: Tabel multi-halaman responsif dengan lebar kolom fleksibel (`X`).
- `multirow`, `array`: Penggabungan sel vertikal dan perataan teks tingkat lanjut.
- `enumitem`: Penataan daftar bernomor/bullet yang ringkas (`nosep`, `leftmargin=*`).
- `fancyhdr`: Pengaturan header dan footer dokumen resmi.
- `mathptmx`, `fontenc`, `inputenc`: Tipografi standar Times New Roman UTF-8.
- `hyperref`: Tautan dokumen dan navigasi internal.

---

## Editor & Ekstensi yang Disarankan

### Visual Studio Code / VSCodium / Antigravity IDE

Gunakan ekstensi resmi **LaTeX Workshop** (`James-Yu.latex-workshop`).

#### Konfigurasi Root File

Setiap berkas `.tex` di repositori ini telah dilengkapi dengan *magic comment* pada baris pertama:

```latex
% !TEX root = rps_template.tex
% !TEX program = pdflatex
```

Hal ini mencegah timbulnya galat `Cannot find LaTeX root file`.

#### Pengaturan `settings.json` (Opsional untuk Tectonic di VS Code)

Jika Anda ingin LaTeX Workshop menggunakan `tectonic` alih-alih `pdflatex`, tambahkan konfigurasi berikut ke `.vscode/settings.json`:

```json
{
  "latex-workshop.latex.tools": [
    {
      "name": "tectonic",
      "command": "tectonic",
      "args": [
        "-X",
        "compile",
        "%DOC%.tex",
        "--synctex",
        "--keep-logs"
      ],
      "env": {}
    }
  ],
  "latex-workshop.latex.recipes": [
    {
      "name": "tectonic",
      "tools": ["tectonic"]
    }
  ]
}
```

---

## Cara Kompilasi (Build Guide)

### Menggunakan Tectonic (Terminal / CLI)

Untuk mengompilasi dokumen generik:

```bash
tectonic rps_template.tex
```

Untuk mengompilasi dokumen S1 Gizi:

```bash
tectonic rps_TTN60303_S1_Gizi.tex
```

### Menggunakan pdfLaTeX (Terminal / CLI)

Jalankan kompilasi sebanyak 2 kali agar kalkulasi lebar tabel `xltabular` dan penomoran halaman sinkron sempurna:

```bash
pdflatex rps_template.tex
pdflatex rps_template.tex
```

Atau untuk S1 Gizi:

```bash
pdflatex rps_TTN60303_S1_Gizi.tex
pdflatex rps_TTN60303_S1_Gizi.tex
```

### Melalui VS Code / LaTeX Workshop

1. Buka berkas `.tex` yang ingin dikompilasi.
2. Tekan pintasan `Ctrl + Alt + B` (atau klik menu **LaTeX** di sidebar lalu klik **Build LaTeX project**).
3. Untuk melihat pratinjau hasil PDF, tekan `Ctrl + Alt + V` (atau klik ikon kaca pembesar / *View LaTeX PDF*).

---

## Struktur & Tata Letak Dokumen (3 Halaman Pas)

Dokumen ini dikalibrasi secara ketat untuk menghasilkan dokumen PDF tepat **3 Halaman**:

1. **Halaman 1 — Informasi Umum & Rencana Mata Kuliah:**
   - Kop & Identitas Institusi serta Mata Kuliah.
   - Kolom Otorisasi / Pengesahan: Terdiri dari 3 kolom simetris (Dosen Pengembang RPS, Koordinator RMK, Ketua Program Studi) tanpa teks atau warna latar yang meluber keluar batas tabel.
   - Capaian Pembelajaran Lulusan (CPL-Prodi) dan Capaian Pembelajaran Mata Kuliah (CP-MK).
   - Deskripsi Singkat Mata Kuliah.
   - Pokok Bahasan / Bahan Kajian (10 topik utama).
   - Daftar Pustaka (Utama & Pendukung).
   - Media Pembelajaran (Perangkat Lunak & Perangkat Keras) dan Tim Pengajar.

2. **Halaman 2 — Matriks Rencana Pembelajaran Minggu 1 s.d. 8:**
   - Tabel perkuliahan sesi awal (Minggu ke-1 hingga ke-7).
   - Diakhiri dengan evaluasi **Minggu ke-8: Evaluasi Tengah Semester (UTS)** berbobot 30%.

3. **Halaman 3 — Matriks Rencana Pembelajaran Minggu 9 s.d. 16:**
   - Tabel perkuliahan sesi lanjutan (Minggu ke-9 hingga ke-15).
   - Diakhiri dengan evaluasi **Minggu ke-16: Evaluasi Akhir Semester (UAS)** berbobot 30%.

---

## Panduan Penyesuaian untuk Mata Kuliah / Prodi Lain

Untuk membuat RPS bagi mata kuliah atau prodi baru:

1. Salin `rps_template.tex` menjadi nama berkas baru (misal: `rps_MKXXXXX_NamaProdi.tex`).
2. Perbarui baris pertama *magic comment*:

   ```latex
   % !TEX root = rps_MKXXXXX_NamaProdi.tex
   ```

3. Sesuaikan blok variabel pada baris 32--50:

   ```latex
   \newcommand{\namaInstitusi}{INSTITUT TEKNOLOGI KESEHATAN TRITUNAS NASIONAL}
   \newcommand{\namaProdi}{PROGRAM STUDI S1 GIZI}
   \newcommand{\namaMK}{Nama Mata Kuliah}
   \newcommand{\kodeMK}{KODE1234}
   \newcommand{\rumpunMK}{Mata Kuliah Keahlian Berkarya}
   \newcommand{\bobotSKS}{2 SKS (1 Teori, 1 Praktik)}
   \newcommand{\semester}{Ganjil / Genap}
   \newcommand{\tglPenyusunan}{Tanggal Bulan Tahun}
   \newcommand{\pengembangRPS}{Nama Dosen, Gelar}
   \newcommand{\koordinatorRMK}{Nama Koordinator, Gelar}
   \newcommand{\ketuaProdi}{Nama Kaprodi, Gelar}
   ```

4. Sesuaikan uraian CPL, CP-MK, Deskripsi, Pustaka, dan isi tabel mingguan.
5. **Penting:** Pastikan total bobot penilaian pada kolom terakhir tabel mingguan berjumlah tepat **100%**:
   - Total Tugas/Kuis: 40%
   - UTS: 30%
   - UAS: 30%
   - Total = 100%
6. Periksa kerapian hasil kompilasi agar panjang baris tidak mendorong evaluasi minggu ke-8 atau ke-16 berpindah halaman. Jika diperlukan, atur nilai `\renewcommand{\arraystretch}{1.18}` di atas tabel rencana pembelajaran.

---

## Pemecahan Masalah (Troubleshooting)

- **Galat: `Cannot find LaTeX root file`**
  Pastikan baris paling atas dokumen memiliki `% !TEX root = <nama_file>.tex`.
- **Halaman Meluap Menjadi 4 Halaman:**
  Kurangi sedikit spasi vertikal antar baris dengan menurunkan `\renewcommand{\arraystretch}{1.18}` menjadi `1.15` atau `1.12`, atau gunakan format teks yang lebih ringkas dan padat pada kolom deskripsi mingguan.
- **Karakter Garis Miring atau Simbol Khusus:**
  Gunakan *escape character* standar LaTeX: `\%` untuk tanda persen, `\&` untuk ampersand, dan `\_` untuk garis bawah.
