---
theme: "tokyo-night"
color_accent: "#7aa2f7"
color_selection: "#292e42"
color_muted: "#414868"
color_splash_accent: "#a8cd76"
color_splash_foreground: "#c0caf5"
color_background: "#1a1b26"
color_dark_background: "#13141c"
color_darker_background: "#0e0e14"
color_lighter_background: "#24283b"
color_foreground: "#a9b1d6"
color_dark_foreground: "#565f89"
color_light_foreground: "#b4bee6"
color_bright_foreground: "#c0caf5"
color_red: "#f7768e"
color_yellow: "#e0af68"
color_orange: "#eb927b"
color_green: "#9ece6a"
color_cyan: "#449dab"
color_blue: "#7aa2f7"
color_magenta: "#ad8ee6"
color_brown: "#75493d"
color_bright_red: "#ff7a93"
color_bright_yellow: "#ff9e64"
color_bright_green: "#b9f27c"
color_bright_cyan: "#0db9d7"
color_bright_blue: "#7da6ff"
color_bright_magenta: "#bb9af7"
title: "Pertemuan 7 — Matriks Risiko & Executive Safety Dashboard"
---

# Pertemuan 7
## Visualisasi Matriks Risiko & Executive Safety Dashboard

Sistem Teknologi Informasi · TTN60303 · 3 SKS
S1 Teknik Keselamatan · ITEKES Tritunas Nasional

<!-- Praktikum Terbimbing & Kuis 1 (bobot 10%). Pastikan mahasiswa sudah mengunduh Dashboard_K3_Pertemuan_7.xlsx. -->

---

# Sub-CPMK

Mahasiswa mampu **merancang visualisasi matriks risiko** dan **dashboard interaktif** pemantauan kinerja keselamatan kerja industri.

<!-- Dibaca langsung dari RPS Minggu 7. -->

---

# Indikator Penilaian

- Grafik tren insiden yang tepat
- *Heat map* matriks risiko 5x5
- Pivot Table & Pivot Chart
- Slicer multi-kategori

---

# Agenda (3 x 50')

| Waktu | Kegiatan |
| --- | --- |
| 40' | Konsep visualisasi, KPI K3, matriks risiko |
| 90' | Praktikum dashboard (Pivot, Slicer, Heat map) |
| 20' | Kuis 1 |

---

# Kenapa visualisasi?

- Manajemen tidak membaca 1.000 baris laporan insiden
- Pola tersembunyi: bulan, shift, departemen rawan
- Dari **data** → **informasi** → **keputusan pengendalian**

<!-- Tanyakan: siapa pengguna dashboard K3? Direksi, HSE manager, supervisor. Kebutuhan tiap level berbeda. -->

---

# Leading vs Lagging Indicator

| Lagging (hasil) | Leading (pencegahan) |
| --- | --- |
| LTI, hari hilang | Laporan *near miss* |
| Medical treatment | Inspeksi K3 terlaksana |
| LTIFR, TRIR | Pelatihan & safety talk |

<!-- Dashboard yang baik menampilkan keduanya. Near miss yang banyak dilaporkan = budaya lapor yang sehat, bukan selalu buruk. -->

---

# Prinsip visualisasi data K3

- Satu grafik = satu pesan
- Warna semantik: **hijau** aman · **kuning** waspada · **merah** bahaya
- Angka paling penting di kiri atas
- Hindari grafik 3D & *pie* berlebihan
- Selalu cantumkan periode & sumber data

---

# Memilih jenis grafik

| Pertanyaan | Grafik |
| --- | --- |
| Bagaimana tren per bulan? | Line chart |
| Departemen mana terbanyak? | Bar / column |
| Komposisi jenis insiden? | Stacked bar |
| Di mana risiko terkonsentrasi? | Heat map |
| Satu angka kunci? | KPI card |

---

# Istilah KPI K3

| Singkatan | Kepanjangan | Arti |
| --- | --- | --- |
| LTI | *Lost Time Injury* | Cedera yang membuat pekerja tidak bisa masuk kerja ≥ 1 hari/shift |
| LTIFR | *Lost Time Injury Frequency Rate* | Frekuensi LTI per 1.000.000 jam kerja |
| TRIR | *Total Recordable Incident Rate* | Laju seluruh insiden yang wajib dicatat (LTI + perawatan medis) |

<!-- First Aid dan Near Miss tidak termasuk recordable. Medical Treatment = butuh penanganan tenaga medis di luar P3K. -->

---

# KPI Kinerja K3

| Indikator | Rumus |
| --- | --- |
| LTIFR | LTI × 1.000.000 / jam kerja |
| TRIR | (LTI + Medical Treatment) × 1.000.000 / jam kerja |
| Severity Rate | Hari hilang × 1.000.000 / jam kerja |

<!-- OSHA memakai 200.000 jam kerja untuk TRIR; di sini kita konsisten pakai 1.000.000 agar mudah dibandingkan. -->

---

# Contoh hitung

5 LTI · 932.080 jam kerja

LTIFR = 5 × 1.000.000 / 932.080 = **5,36**

Artinya ±5 kecelakaan hilang waktu kerja per sejuta jam kerja.

<!-- Angka ini sama dengan KPI di sheet Dashboard (filter: Semua). -->

---

# Matriks Risiko 5x5

Skor Risiko = **Likelihood × Severity** (1–25)

- Likelihood: 1 hampir tidak mungkin … 5 hampir pasti
- Severity: 1 tidak signifikan … 5 fatal

---

```svg
<svg viewBox="0 0 780 350">
  <text x="20" y="160" font-size="18" transform="rotate(-90 20 160)" text-anchor="middle" fill="var(--accent)">Severity</text>
  <rect x="90" y="20" width="76" height="52" rx="6" fill="var(--yellow)"/>
  <text x="128" y="54" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">5</text>
  <rect x="170" y="20" width="76" height="52" rx="6" fill="#eb927b"/>
  <text x="208" y="54" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">10</text>
  <rect x="250" y="20" width="76" height="52" rx="6" fill="#eb927b"/>
  <text x="288" y="54" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">15</text>
  <rect x="330" y="20" width="76" height="52" rx="6" fill="var(--red)"/>
  <text x="368" y="54" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">20</text>
  <rect x="410" y="20" width="76" height="52" rx="6" fill="var(--red)"/>
  <text x="448" y="54" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">25</text>
  <text x="70" y="54" text-anchor="middle" font-size="20">5</text>
  <rect x="90" y="76" width="76" height="52" rx="6" fill="var(--green)"/>
  <text x="128" y="110" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">4</text>
  <rect x="170" y="76" width="76" height="52" rx="6" fill="var(--yellow)"/>
  <text x="208" y="110" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">8</text>
  <rect x="250" y="76" width="76" height="52" rx="6" fill="#eb927b"/>
  <text x="288" y="110" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">12</text>
  <rect x="330" y="76" width="76" height="52" rx="6" fill="#eb927b"/>
  <text x="368" y="110" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">16</text>
  <rect x="410" y="76" width="76" height="52" rx="6" fill="var(--red)"/>
  <text x="448" y="110" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">20</text>
  <text x="70" y="110" text-anchor="middle" font-size="20">4</text>
  <rect x="90" y="132" width="76" height="52" rx="6" fill="var(--green)"/>
  <text x="128" y="166" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">3</text>
  <rect x="170" y="132" width="76" height="52" rx="6" fill="var(--yellow)"/>
  <text x="208" y="166" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">6</text>
  <rect x="250" y="132" width="76" height="52" rx="6" fill="var(--yellow)"/>
  <text x="288" y="166" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">9</text>
  <rect x="330" y="132" width="76" height="52" rx="6" fill="#eb927b"/>
  <text x="368" y="166" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">12</text>
  <rect x="410" y="132" width="76" height="52" rx="6" fill="#eb927b"/>
  <text x="448" y="166" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">15</text>
  <text x="70" y="166" text-anchor="middle" font-size="20">3</text>
  <rect x="90" y="188" width="76" height="52" rx="6" fill="var(--green)"/>
  <text x="128" y="222" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">2</text>
  <rect x="170" y="188" width="76" height="52" rx="6" fill="var(--green)"/>
  <text x="208" y="222" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">4</text>
  <rect x="250" y="188" width="76" height="52" rx="6" fill="var(--yellow)"/>
  <text x="288" y="222" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">6</text>
  <rect x="330" y="188" width="76" height="52" rx="6" fill="var(--yellow)"/>
  <text x="368" y="222" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">8</text>
  <rect x="410" y="188" width="76" height="52" rx="6" fill="#eb927b"/>
  <text x="448" y="222" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">10</text>
  <text x="70" y="222" text-anchor="middle" font-size="20">2</text>
  <rect x="90" y="244" width="76" height="52" rx="6" fill="var(--green)"/>
  <text x="128" y="278" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">1</text>
  <rect x="170" y="244" width="76" height="52" rx="6" fill="var(--green)"/>
  <text x="208" y="278" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">2</text>
  <rect x="250" y="244" width="76" height="52" rx="6" fill="var(--green)"/>
  <text x="288" y="278" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">3</text>
  <rect x="330" y="244" width="76" height="52" rx="6" fill="var(--green)"/>
  <text x="368" y="278" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">4</text>
  <rect x="410" y="244" width="76" height="52" rx="6" fill="var(--yellow)"/>
  <text x="448" y="278" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--background)">5</text>
  <text x="70" y="278" text-anchor="middle" font-size="20">1</text>
  <text x="128" y="318" text-anchor="middle" font-size="20">1</text>
  <text x="208" y="318" text-anchor="middle" font-size="20">2</text>
  <text x="288" y="318" text-anchor="middle" font-size="20">3</text>
  <text x="368" y="318" text-anchor="middle" font-size="20">4</text>
  <text x="448" y="318" text-anchor="middle" font-size="20">5</text>
  <rect x="530" y="60" width="34" height="34" rx="6" fill="var(--green)"/>
  <text x="578" y="84" font-size="20">Rendah 1–4</text>
  <rect x="530" y="115" width="34" height="34" rx="6" fill="var(--yellow)"/>
  <text x="578" y="139" font-size="20">Sedang 5–9</text>
  <rect x="530" y="170" width="34" height="34" rx="6" fill="#eb927b"/>
  <text x="578" y="194" font-size="20">Tinggi 10–16</text>
  <rect x="530" y="225" width="34" height="34" rx="6" fill="var(--red)"/>
  <text x="578" y="249" font-size="20">Ekstrem 17–25</text>
  <text x="290" y="345" text-anchor="middle" font-size="18" fill="var(--accent)">Likelihood</text>
</svg>
```

<!-- Baris = severity (5 di atas), kolom = likelihood. Tanyakan: kenapa sel 4x5 lebih gawat dari 5x3? -->

---

# Rumus di Excel

```excel
Skor     =D2*E2
Kategori =IF(F2<=4,"Rendah",IF(F2<=9,"Sedang",IF(F2<=16,"Tinggi","Ekstrem")))
Sel heat =COUNTIFS(Register_Risiko!$D$2:$D$26,3,Register_Risiko!$E$2:$E$26,4)
```

Warna: **Conditional Formatting** → *Highlight Cell Rules* / *Color Scale*

<!-- Excel 2019+ boleh pakai IFS; IF bertingkat dipakai agar kompatibel. -->

---

# Pivot Table

Meringkas ribuan baris tanpa rumus

- **Rows**: Bulan / Departemen
- **Columns**: Jenis Insiden
- **Values**: Count of ID, Sum of Hari Hilang
- **Filters**: Shift

<!-- Syarat: data rapi, satu baris = satu kejadian, header tunggal, dijadikan Table (Ctrl+T). -->

---

# Pivot Chart

- Dibuat langsung dari Pivot Table
- Ikut berubah saat pivot difilter
- Tren bulanan → **Line**
- Per departemen → **Clustered Column**

---

# Slicer & Timeline

- Tombol filter visual: Departemen, Jenis Insiden, Shift
- Timeline: filter periode dari kolom Tanggal
- **Report Connections**: satu slicer → semua pivot

<!-- Demo: klik kanan slicer > Report Connections > centang semua pivot. Ini kunci dashboard 'interaktif'. -->

---

# Layout Executive Safety Dashboard

---

```svg
<svg viewBox="0 0 800 420">
  <rect x="0" y="0" width="800" height="40" rx="6" fill="var(--accent)"/>
  <text x="400" y="27" text-anchor="middle" font-size="20" font-weight="bold" fill="var(--background)">EXECUTIVE SAFETY DASHBOARD</text>
  <rect x="0" y="52" width="150" height="70" rx="6" fill="none" stroke="var(--foreground)"/>
  <text x="75" y="80" text-anchor="middle" font-size="14">Total Insiden</text>
  <text x="75" y="108" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--cyan)">180</text>
  <rect x="160" y="52" width="150" height="70" rx="6" fill="none" stroke="var(--foreground)"/>
  <text x="235" y="80" text-anchor="middle" font-size="14">LTI</text>
  <text x="235" y="108" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--red)">5</text>
  <rect x="320" y="52" width="150" height="70" rx="6" fill="none" stroke="var(--foreground)"/>
  <text x="395" y="80" text-anchor="middle" font-size="14">Near Miss</text>
  <text x="395" y="108" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--yellow)">83</text>
  <rect x="480" y="52" width="150" height="70" rx="6" fill="none" stroke="var(--foreground)"/>
  <text x="555" y="80" text-anchor="middle" font-size="14">LTIFR</text>
  <text x="555" y="108" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--magenta)">5,36</text>
  <rect x="640" y="52" width="160" height="368" rx="6" fill="none" stroke="var(--dark-foreground)" stroke-dasharray="6 4"/>
  <text x="720" y="80" text-anchor="middle" font-size="16" fill="var(--accent)">SLICER</text>
  <rect x="655" y="95" width="130" height="30" rx="4" fill="var(--dark-foreground)"/>
  <text x="720" y="116" text-anchor="middle" font-size="13">Departemen</text>
  <rect x="655" y="135" width="130" height="30" rx="4" fill="var(--dark-foreground)"/>
  <text x="720" y="156" text-anchor="middle" font-size="13">Jenis Insiden</text>
  <rect x="655" y="175" width="130" height="30" rx="4" fill="var(--dark-foreground)"/>
  <text x="720" y="196" text-anchor="middle" font-size="13">Shift</text>
  <rect x="655" y="215" width="130" height="30" rx="4" fill="var(--dark-foreground)"/>
  <text x="720" y="236" text-anchor="middle" font-size="13">Timeline</text>
  <rect x="0" y="134" width="390" height="286" rx="6" fill="none" stroke="var(--foreground)"/>
  <text x="195" y="160" text-anchor="middle" font-size="15">Tren Insiden Bulanan (Pivot Chart)</text>
  <polyline points="20,380 60,340 100,360 140,300 180,320 220,270 260,290 300,240 340,260 370,220" fill="none" stroke="var(--accent)" stroke-width="4"/>
  <polyline points="20,400 60,390 100,395 140,380 180,385 220,370 260,375 300,360 340,370 370,355" fill="none" stroke="var(--red)" stroke-width="3"/>
  <rect x="400" y="134" width="230" height="286" rx="6" fill="none" stroke="var(--foreground)"/>
  <text x="515" y="160" text-anchor="middle" font-size="15">Heat Map Risiko 5x5</text>
  <rect x="425" y="180" width="36" height="36" fill="var(--yellow)"/><rect x="461" y="180" width="36" height="36" fill="#eb927b"/><rect x="497" y="180" width="36" height="36" fill="#eb927b"/><rect x="533" y="180" width="36" height="36" fill="var(--red)"/><rect x="569" y="180" width="36" height="36" fill="var(--red)"/>
  <rect x="425" y="216" width="36" height="36" fill="var(--green)"/><rect x="461" y="216" width="36" height="36" fill="var(--yellow)"/><rect x="497" y="216" width="36" height="36" fill="#eb927b"/><rect x="533" y="216" width="36" height="36" fill="#eb927b"/><rect x="569" y="216" width="36" height="36" fill="var(--red)"/>
  <rect x="425" y="252" width="36" height="36" fill="var(--green)"/><rect x="461" y="252" width="36" height="36" fill="var(--yellow)"/><rect x="497" y="252" width="36" height="36" fill="var(--yellow)"/><rect x="533" y="252" width="36" height="36" fill="#eb927b"/><rect x="569" y="252" width="36" height="36" fill="#eb927b"/>
  <rect x="425" y="288" width="36" height="36" fill="var(--green)"/><rect x="461" y="288" width="36" height="36" fill="var(--green)"/><rect x="497" y="288" width="36" height="36" fill="var(--yellow)"/><rect x="533" y="288" width="36" height="36" fill="var(--yellow)"/><rect x="569" y="288" width="36" height="36" fill="var(--yellow)"/>
  <rect x="425" y="324" width="36" height="36" fill="var(--green)"/><rect x="461" y="324" width="36" height="36" fill="var(--green)"/><rect x="497" y="324" width="36" height="36" fill="var(--green)"/><rect x="533" y="324" width="36" height="36" fill="var(--green)"/><rect x="569" y="324" width="36" height="36" fill="var(--yellow)"/>
</svg>
```

<!-- KPI di atas, tren di kiri, heat map di kanan, slicer di samping. Angka sesuai file contoh. -->

---

# File contoh: Dashboard_K3_Pertemuan_7.xlsx

| Sheet | Isi |
| --- | --- |
| Dashboard | KPI, tren, heat map, dropdown filter |
| Data_Insiden | 180 insiden 2026 (tblInsiden) |
| Register_Risiko | 25 bahaya, skor & kategori |
| Jam_Kerja | Jam kerja per departemen |
| Panduan_Praktikum | Langkah 1–11 |

---

# Praktikum (1/2)

1. Data_Insiden → *Insert › PivotTable*
2. Rows: Bulan · Columns: Jenis · Values: Count of ID
3. *PivotChart › Line* untuk tren
4. Pivot kedua: per Departemen + Hari Hilang

---

# Praktikum (2/2)

5. *Insert Slicer*: Departemen, Jenis Insiden, Shift
6. *Insert Timeline*: Tanggal
7. *Report Connections* → semua pivot
8. Ubah Likelihood/Severity di Register_Risiko → amati heat map
9. Susun di sheet **Dashboard_Saya**

---

# Output praktikum

- File: `NIM_Nama_Dashboard_K3.xlsx`
- Minimal: 4 KPI, 2 Pivot Chart, heat map, 3 slicer
- Tulis **3 insight** dari dashboard Anda
- Unggah ke LMS sebelum pertemuan berikutnya

---

# Kuis 1

1. Bedakan *leading* dan *lagging indicator*, beri contoh masing-masing.
2. 3 LTI dalam 600.000 jam kerja. Hitung LTIFR.
3. Likelihood 4, Severity 4. Berapa skor dan kategorinya?
4. Grafik apa yang tepat untuk tren insiden bulanan? Mengapa?
5. Apa fungsi *Report Connections* pada slicer?

<!-- Kunci: (1) leading: near miss, inspeksi; lagging: LTI, LTIFR. (2) 3x1.000.000/600.000 = 5,0. (3) 16 = Tinggi. (4) Line chart, menunjukkan perubahan berurutan terhadap waktu. (5) Menghubungkan satu slicer ke beberapa pivot table/chart sehingga semua terfilter bersamaan. -->

---

# Rangkuman

- Visualisasi mengubah data insiden menjadi keputusan
- Matriks 5x5 + heat map = peta prioritas pengendalian
- Pivot + Slicer = dashboard interaktif tanpa coding

**Minggu 8: UTS** — praktik analisis data K3 (materi Minggu 1–7)
