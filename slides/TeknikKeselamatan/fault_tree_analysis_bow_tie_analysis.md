---
theme: "tokyo-night"
color_accent: "#7aa2f7"
color_selection: "#292e42"
color_muted: "#414868"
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
title: "FTA, ETA dan Bow Tie Analysis"
---

# FTA, ETA & Bow Tie

```svg
<svg viewBox="0 0 900 230">
  <g stroke="var(--accent)" stroke-width="3" fill="none">
    <rect x="120" y="10" width="60" height="26" rx="4" fill="var(--accent)" stroke="none"/>
    <line x1="150" y1="36" x2="150" y2="46"/>
    <path d="M135,72 L135,62 A15,15 0 0 1 165,62 L165,72 Z"/>
    <path d="M150,72 L150,84 M115,84 L185,84 M115,84 L115,96 M185,84 L185,96"/>
    <circle cx="115" cy="108" r="12" fill="var(--green)" stroke="none"/>
    <circle cx="185" cy="108" r="12" fill="var(--green)" stroke="none"/>
  </g>
  <g stroke="var(--cyan)" stroke-width="3" fill="none">
    <path d="M379,70 H410 M410,40 V100 M410,40 H470 M410,100 H470"/>
    <path d="M470,20 V60 M470,20 H530 M470,60 H530 M470,80 V120 M470,80 H530 M470,120 H530"/>
    <circle cx="370" cy="70" r="10" fill="var(--red)" stroke="none"/>
  </g>
  <g fill="var(--cyan)">
    <circle cx="532" cy="20" r="6"/><circle cx="532" cy="60" r="6"/>
    <circle cx="532" cy="80" r="6"/><circle cx="532" cy="120" r="6"/>
  </g>
  <polygon points="660,25 750,70 660,115" fill="var(--red)" opacity="0.85"/>
  <polygon points="840,25 750,70 840,115" fill="var(--magenta)" opacity="0.85"/>
  <circle cx="750" cy="70" r="17" fill="var(--yellow)"/>
  <g font-size="22" font-weight="bold" text-anchor="middle">
    <text x="150" y="185" fill="var(--accent)">Fault Tree</text><text x="150" y="212" font-size="16" font-weight="normal">mengapa terjadi</text>
    <text x="450" y="185" fill="var(--cyan)">Event Tree</text><text x="450" y="212" font-size="16" font-weight="normal">apa dampaknya</text>
    <text x="750" y="185" fill="var(--yellow)">Bow Tie</text><text x="750" y="212" font-size="16" font-weight="normal">bagaimana mengendalikan</text>
  </g>
</svg>
```

Teknik Keselamatan — Analisis Risiko dan Kecelakaan

<!-- Pembuka: tiga metode visual untuk memahami penyebab (FTA), dampak (ETA), dan pengendalian (Bow Tie) sebuah kecelakaan. -->

---

# Tujuan Pembelajaran

1. Menjelaskan konsep dan logika *Fault Tree Analysis* (FTA)
2. Menyusun pohon kegagalan dengan gerbang AND / OR
3. Menghitung *cut set* dan probabilitas *top event*
4. Menyusun dan menghitung *Event Tree* (ETA)
5. Menjelaskan komponen *Bow Tie* dan peran *barrier*
6. Membandingkan dan memadukan FTA, ETA, dan Bow Tie

---

# Kecelakaan jarang punya satu sebab

```svg
<svg viewBox="0 0 900 340">
  <g>
    <rect x="150" y="40" width="80" height="240" rx="14" fill="var(--accent)" opacity="0.85"/>
    <rect x="300" y="40" width="80" height="240" rx="14" fill="var(--cyan)" opacity="0.85"/>
    <rect x="450" y="40" width="80" height="240" rx="14" fill="var(--yellow)" opacity="0.85"/>
    <rect x="600" y="40" width="80" height="240" rx="14" fill="var(--magenta)" opacity="0.85"/>
  </g>
  <g fill="var(--background)">
    <circle cx="190" cy="160" r="20"/><circle cx="190" cy="80" r="11"/><circle cx="195" cy="240" r="13"/>
    <circle cx="340" cy="160" r="20"/><circle cx="335" cy="95" r="14"/><circle cx="345" cy="245" r="10"/>
    <circle cx="490" cy="160" r="20"/><circle cx="485" cy="70" r="10"/><circle cx="495" cy="225" r="15"/>
    <circle cx="640" cy="160" r="20"/><circle cx="635" cy="105" r="12"/><circle cx="645" cy="250" r="11"/>
  </g>
  <line x1="40" y1="160" x2="810" y2="160" stroke="var(--red)" stroke-width="6" stroke-dasharray="14 8"/>
  <polygon points="810,142 850,160 810,178" fill="var(--red)"/>
  <g font-size="22" text-anchor="middle">
    <text x="190" y="315">Desain</text>
    <text x="340" y="315">Prosedur</text>
    <text x="490" y="315">Pelatihan</text>
    <text x="640" y="315">Pengawasan</text>
    <text x="60" y="130" fill="var(--red)">Bahaya</text>
    <text x="820" y="130" fill="var(--red)">Insiden</text>
  </g>
</svg>
```

Model *Swiss Cheese* — lapisan pertahanan yang berlubang

---

# Tiga pertanyaan, tiga alat

```svg
<svg viewBox="0 0 900 270">
  <g>
    <rect x="10" y="10" width="280" height="250" rx="18" fill="var(--accent)" opacity="0.18" stroke="var(--accent)" stroke-width="3"/>
    <rect x="310" y="10" width="280" height="250" rx="18" fill="var(--cyan)" opacity="0.18" stroke="var(--cyan)" stroke-width="3"/>
    <rect x="610" y="10" width="280" height="250" rx="18" fill="var(--yellow)" opacity="0.18" stroke="var(--yellow)" stroke-width="3"/>
  </g>
  <g font-size="30" font-weight="bold" text-anchor="middle">
    <text x="150" y="65" fill="var(--accent)">Fault Tree</text>
    <text x="450" y="65" fill="var(--cyan)">Event Tree</text>
    <text x="750" y="65" fill="var(--yellow)">Bow Tie</text>
  </g>
  <g font-size="22" text-anchor="middle">
    <text x="150" y="130">Mengapa</text><text x="150" y="162">kejadian puncak</text><text x="150" y="194">bisa terjadi?</text>
    <text x="450" y="130">Apa yang terjadi</text><text x="450" y="162">setelahnya?</text>
    <text x="750" y="130">Bagaimana kita</text><text x="750" y="162">mencegah dan</text><text x="750" y="194">menanggulanginya?</text>
  </g>
  <g font-size="17" text-anchor="middle" opacity="0.8">
    <text x="150" y="238">penyebab</text><text x="450" y="238">dampak</text><text x="750" y="238">pengendalian</text>
  </g>
</svg>
```

---

# Bagian 1

# Fault Tree Analysis

---

# Apa itu FTA?

- Analisis **deduktif, top-down**: dari kegagalan ke penyebab
- Menggambarkan kombinasi penyebab dengan logika Boolean
- Dikembangkan di Bell Labs (±1962) untuk sistem peluncuran rudal Minuteman
- Standar: IEC 61025, rujukan: NUREG-0492 *Fault Tree Handbook*
- Dipakai di industri nuklir, penerbangan, proses kimia, migas

---

# Simbol dasar FTA

```svg
<svg viewBox="0 0 900 400">
  <g stroke="var(--foreground)" stroke-width="3" fill="none">
    <rect x="110" y="50" width="100" height="60" rx="4"/>
    <circle cx="450" cy="80" r="32"/>
    <polygon points="740,48 780,80 740,112 700,80"/>
    <path d="M120,290 L120,250 A40,40 0 0 1 200,250 L200,290 Z"/>
    <path d="M410,290 Q450,270 490,290 Q500,250 450,212 Q400,250 410,290 Z"/>
    <polygon points="700,290 700,250 740,222 780,250 780,290"/>
  </g>
  <g font-size="21" text-anchor="middle">
    <text x="160" y="150" fill="var(--accent)" font-weight="bold">Kejadian</text>
    <text x="160" y="176">hasil kombinasi</text>
    <text x="450" y="150" fill="var(--green)" font-weight="bold">Kejadian dasar</text>
    <text x="450" y="176">penyebab awal</text>
    <text x="740" y="150" fill="var(--yellow)" font-weight="bold">Belum dikembangkan</text>
    <text x="740" y="176">data tidak cukup</text>
    <text x="160" y="340" fill="var(--red)" font-weight="bold">Gerbang AND</text>
    <text x="160" y="366">semua harus terjadi</text>
    <text x="450" y="340" fill="var(--magenta)" font-weight="bold">Gerbang OR</text>
    <text x="450" y="366">salah satu cukup</text>
    <text x="740" y="340" fill="var(--cyan)" font-weight="bold">Kejadian rumah</text>
    <text x="740" y="366">normal / diatur</text>
  </g>
</svg>
```

---

# Langkah menyusun FTA

```svg
<svg viewBox="0 0 900 260">
  <g stroke="var(--foreground)" stroke-width="2" fill="none" opacity="0.6">
    <line x1="170" y1="110" x2="215" y2="110"/><line x1="350" y1="110" x2="395" y2="110"/>
    <line x1="530" y1="110" x2="575" y2="110"/><line x1="710" y1="110" x2="755" y2="110"/>
  </g>
  <g>
    <circle cx="110" cy="110" r="52" fill="var(--accent)"/>
    <circle cx="290" cy="110" r="52" fill="var(--cyan)"/>
    <circle cx="470" cy="110" r="52" fill="var(--green)"/>
    <circle cx="650" cy="110" r="52" fill="var(--yellow)"/>
    <circle cx="830" cy="110" r="52" fill="var(--red)"/>
  </g>
  <g font-size="44" font-weight="bold" text-anchor="middle" fill="var(--background)">
    <text x="110" y="126">1</text><text x="290" y="126">2</text><text x="470" y="126">3</text>
    <text x="650" y="126">4</text><text x="830" y="126">5</text>
  </g>
  <g font-size="21" text-anchor="middle">
    <text x="110" y="205">Tetapkan</text><text x="110" y="231">top event</text>
    <text x="290" y="205">Pahami</text><text x="290" y="231">sistem</text>
    <text x="470" y="205">Bangun</text><text x="470" y="231">pohon</text>
    <text x="650" y="205">Cari</text><text x="650" y="231">cut set</text>
    <text x="830" y="205">Evaluasi &amp;</text><text x="830" y="231">rekomendasi</text>
  </g>
</svg>
```

---

# Contoh: kebakaran di area pengisian BBM

```svg
<svg viewBox="0 0 800 470">
  <g stroke="var(--foreground)" stroke-width="2.5" fill="none">
    <line x1="400" y1="62" x2="400" y2="76"/>
    <path d="M400,112 L400,132 L250,132 L250,152"/><line x1="400" y1="132" x2="550" y2="132"/><line x1="550" y1="132" x2="550" y2="152"/>
    <line x1="250" y1="198" x2="250" y2="216"/><line x1="550" y1="198" x2="550" y2="216"/>
    <path d="M250,256 L250,276 L150,276 L150,300"/><path d="M250,276 L350,276 L350,300"/>
    <path d="M550,256 L550,276 L450,276 L450,300"/><path d="M550,276 L650,276 L650,300"/>
  </g>
  <rect x="290" y="10" width="220" height="52" rx="6" fill="var(--red)" opacity="0.9"/>
  <rect x="150" y="152" width="200" height="46" rx="6" fill="var(--accent)" opacity="0.9"/>
  <rect x="450" y="152" width="200" height="46" rx="6" fill="var(--accent)" opacity="0.9"/>
  <g fill="var(--background)" stroke="var(--foreground)" stroke-width="3">
    <path d="M380,112 L380,96 A20,20 0 0 1 420,96 L420,112 Z"/>
    <path d="M230,256 Q250,244 270,256 Q280,236 250,218 Q220,236 230,256 Z"/>
    <path d="M530,256 Q550,244 570,256 Q580,236 550,218 Q520,236 530,256 Z"/>
  </g>
  <g fill="var(--green)">
    <circle cx="150" cy="322" r="22"/><circle cx="350" cy="322" r="22"/>
    <circle cx="450" cy="322" r="22"/><circle cx="650" cy="322" r="22"/>
  </g>
  <g font-size="17" text-anchor="middle" fill="var(--background)" font-weight="bold">
    <text x="400" y="34">Kebakaran area</text><text x="400" y="54">pengisian BBM</text>
    <text x="250" y="181">BBM bocor</text><text x="550" y="181">Sumber api ada</text>
    <text x="150" y="328">A</text><text x="350" y="328">B</text>
    <text x="450" y="328">C</text><text x="650" y="328">D</text>
  </g>
  <g font-size="16" text-anchor="middle">
    <text x="150" y="366">Selang</text><text x="150" y="386">pecah</text><text x="150" y="410" fill="var(--yellow)">P = 0,02</text>
    <text x="350" y="366">Sambungan</text><text x="350" y="386">longgar</text><text x="350" y="410" fill="var(--yellow)">P = 0,05</text>
    <text x="450" y="366">Listrik</text><text x="450" y="386">statis</text><text x="450" y="410" fill="var(--yellow)">P = 0,10</text>
    <text x="650" y="366">Merokok</text><text x="650" y="386">/ HP</text><text x="650" y="410" fill="var(--yellow)">P = 0,03</text>
  </g>
  <text x="400" y="454" font-size="15" text-anchor="middle" fill="var(--yellow)">P kejadian dasar = asumsi ilustrasi · P lainnya = hasil hitungan (slide 12)</text>
  <g font-size="18" font-weight="bold" fill="var(--red)">
    <text x="525" y="42">P = 0,0088</text>
    <text x="140" y="180" text-anchor="end">P = 0,069</text>
    <text x="660" y="180">P = 0,127</text>
  </g>
  <text x="400" y="100" font-size="14" font-weight="bold" text-anchor="middle" fill="var(--foreground)">AND</text>
  <text x="250" y="244" font-size="12" font-weight="bold" text-anchor="middle" fill="var(--foreground)">OR</text>
  <text x="550" y="244" font-size="12" font-weight="bold" text-anchor="middle" fill="var(--foreground)">OR</text>
</svg>
```

---

# Cut set: kombinasi penyebab minimal

```svg
<svg viewBox="0 0 900 300">
  <g font-size="26" font-weight="bold" text-anchor="middle" fill="var(--background)">
    <rect x="30" y="40" width="190" height="90" rx="14" fill="var(--accent)"/>
    <rect x="250" y="40" width="190" height="90" rx="14" fill="var(--accent)"/>
    <rect x="470" y="40" width="190" height="90" rx="14" fill="var(--accent)"/>
    <rect x="690" y="40" width="190" height="90" rx="14" fill="var(--accent)"/>
    <text x="125" y="95">A  +  C</text><text x="345" y="95">A  +  D</text>
    <text x="565" y="95">B  +  C</text><text x="785" y="95">B  +  D</text>
  </g>
  <g font-size="22" text-anchor="middle">
    <text x="450" y="200">4 minimal cut set, masing-masing orde 2</text>
    <text x="450" y="245" fill="var(--yellow)">Satu kebocoran + satu sumber api = kebakaran</text>
  </g>
</svg>
```

*Orde kecil = jalur kegagalan pendek = paling berbahaya*

---

# Menghitung probabilitas

```svg
<svg viewBox="0 0 900 340">
  <g font-size="30" text-anchor="middle">
    <text x="225" y="50" fill="var(--red)" font-weight="bold">Gerbang AND</text>
    <text x="225" y="120" font-size="29">P = P₁ × P₂ × … × Pₙ</text>
    <text x="225" y="170" font-size="20">semua harus gagal</text>
    <text x="675" y="50" fill="var(--magenta)" font-weight="bold">Gerbang OR</text>
    <text x="675" y="120" font-size="29">P = 1 − ∏(1 − Pᵢ)</text>
    <text x="675" y="170" font-size="20">salah satu cukup</text>
  </g>
  <line x1="450" y1="20" x2="450" y2="190" stroke="var(--dark-foreground)" stroke-width="2"/>
  <text x="450" y="260" font-size="24" text-anchor="middle">Pendekatan kejadian langka (OR): P ≈ ΣPᵢ</text>
  <text x="450" y="305" font-size="20" text-anchor="middle" fill="var(--yellow)">valid bila setiap Pᵢ kecil (&lt; 0,1)</text>
</svg>
```

---

# Hitung contoh BBM

```svg
<svg viewBox="0 0 900 440">
  <g font-size="24">
    <text x="40" y="40" fill="var(--accent)" font-weight="bold">1. BBM bocor (OR A, B)</text>
    <text x="70" y="75">1 − (0,98 × 0,95) = <tspan font-weight="bold">0,069</tspan></text>
    <text x="40" y="130" fill="var(--accent)" font-weight="bold">2. Sumber api (OR C, D)</text>
    <text x="70" y="165">1 − (0,90 × 0,97) = <tspan font-weight="bold">0,127</tspan></text>
    <text x="40" y="220" fill="var(--accent)" font-weight="bold">3. Top event (AND)</text>
    <text x="70" y="255">0,069 × 0,127 = <tspan font-weight="bold" fill="var(--red)">0,0088</tspan></text>
  </g>
  <rect x="600" y="20" width="270" height="250" rx="20" fill="none" stroke="var(--red)" stroke-width="3"/>
  <text x="735" y="90" font-size="26" text-anchor="middle">Probabilitas</text>
  <text x="735" y="160" font-size="64" text-anchor="middle" fill="var(--red)" font-weight="bold">0,9%</text>
  <text x="735" y="210" font-size="22" text-anchor="middle" fill="var(--yellow)">≈ 1 dari 114</text>
  <line x1="40" y1="300" x2="860" y2="300" stroke="var(--dark-foreground)" stroke-width="2"/>
  <g font-size="21">
    <text x="40" y="340" fill="var(--yellow)" font-weight="bold">Asal angka: asumsi ilustrasi dari slide 9 (bukan data lapangan)</text>
    <text x="40" y="378"><tspan fill="var(--green)" font-weight="bold">A</tspan> selang pecah = 0,02</text>
    <text x="440" y="378"><tspan fill="var(--green)" font-weight="bold">B</tspan> sambungan longgar = 0,05</text>
    <text x="40" y="412"><tspan fill="var(--green)" font-weight="bold">C</tspan> listrik statis = 0,10</text>
    <text x="440" y="412"><tspan fill="var(--green)" font-weight="bold">D</tspan> merokok / HP = 0,03</text>
  </g>
</svg>
```

Kira-kira 1 dari 114 kejadian — cukup tinggi untuk memerlukan barrier tambahan

---

# FTA: kekuatan dan batasan

| Kekuatan | Batasan |
| --- | --- |
| Visual, logis, mudah dikomunikasikan | Hanya satu top event per pohon |
| Menemukan kombinasi penyebab tersembunyi | Pohon besar cepat rumit |
| Dapat dikuantifikasi | Butuh data laju kegagalan yang baik |
| Mengarah ke *single point of failure* | Statis, kurang cocok untuk urutan waktu |

---

# Bagian 2

# Event Tree Analysis

---

# Apa itu ETA?

- Analisis **induktif, forward**: dari kejadian awal ke semua kemungkinan hasil
- Setiap barrier punya dua cabang: **berhasil** atau **gagal**
- Menjawab: *apa yang terjadi setelah* kejadian awal?
- Dipakai luas sejak studi keselamatan reaktor WASH-1400 (1975)
- Standar: IEC 62502 — *Event tree analysis*

---

# Contoh ETA: kebocoran LPG

```svg
<svg viewBox="0 0 900 400">
  <g font-size="17" font-weight="bold" text-anchor="middle">
    <text x="330" y="28" fill="var(--green)">B1 Detektor gas</text><text x="330" y="48" fill="var(--green)">&amp; alarm bekerja</text>
    <text x="530" y="28" fill="var(--cyan)">B2 Tidak ada</text><text x="530" y="48" fill="var(--cyan)">penyalaan</text>
    <text x="750" y="38" fill="var(--yellow)">Hasil (per tahun)</text>
  </g>
  <rect x="10" y="165" width="150" height="70" rx="8" fill="var(--red)" opacity="0.9"/>
  <g font-size="16" font-weight="bold" text-anchor="middle" fill="var(--background)">
    <text x="85" y="192">Kebocoran LPG</text><text x="85" y="214" font-size="14">f = 0,1 / tahun</text>
  </g>
  <g stroke="var(--foreground)" stroke-width="2.5" fill="none">
    <line x1="160" y1="200" x2="260" y2="200"/>
    <polyline points="400,120 260,120 260,280 400,280"/>
    <polyline points="640,80 400,80 400,160 640,160"/>
    <polyline points="640,240 400,240 400,320 640,320"/>
    <line x1="400" y1="120" x2="400" y2="120"/>
  </g>
  <g font-size="15" text-anchor="middle">
    <text x="330" y="112">Ya 0,9</text><text x="330" y="304">Tidak 0,1</text>
    <text x="520" y="72">Ya 0,8</text><text x="520" y="152">Tidak 0,2</text>
    <text x="520" y="232">Ya 0,8</text><text x="520" y="312">Tidak 0,2</text>
  </g>
  <g font-size="18" font-weight="bold">
    <text x="660" y="78" fill="var(--green)">Aman</text>
    <text x="660" y="158" fill="var(--yellow)">Kebakaran terkendali</text>
    <text x="660" y="238" fill="var(--cyan)">Kebocoran tak terdeteksi</text>
    <text x="660" y="318" fill="var(--red)">Kebakaran / ledakan besar</text>
  </g>
  <g font-size="16">
    <text x="660" y="100">f = 0,072</text><text x="660" y="180">f = 0,018</text>
    <text x="660" y="260">f = 0,008</text><text x="660" y="340">f = 0,002</text>
  </g>
  <text x="450" y="385" font-size="15" text-anchor="middle" fill="var(--yellow)">Angka = asumsi ilustrasi, bukan data lapangan</text>
</svg>
```

---

# Menghitung frekuensi hasil

Frekuensi hasil = frekuensi kejadian awal × probabilitas tiap cabang

| Hasil | Perhitungan | f / tahun |
| --- | --- | ---: |
| Aman | 0,1 × 0,9 × 0,8 | 0,072 |
| Kebakaran terkendali | 0,1 × 0,9 × 0,2 | 0,018 |
| Tak terdeteksi | 0,1 × 0,1 × 0,8 | 0,008 |
| Ledakan besar | 0,1 × 0,1 × 0,2 | 0,002 |

Total = 0,1 — sama dengan frekuensi kejadian awal

---

# ETA: kekuatan dan batasan

| Kekuatan | Batasan |
| --- | --- |
| Menunjukkan urutan kejadian dan hasilnya | Satu kejadian awal per pohon |
| Menilai efektivitas barrier mitigasi | Jumlah cabang bertambah cepat |
| Dapat dikuantifikasi (frekuensi) | Barrier dianggap independen |
| Melengkapi sisi konsekuensi Bow Tie | Tidak menggali penyebab kejadian awal |

---

# Bagian 3

# Bow Tie Analysis

---

# Apa itu Bow Tie?

- Diagram risiko tunggal: **ancaman → kejadian puncak → konsekuensi**
- Bentuknya menyerupai dasi kupu-kupu
- Fokus pada **barrier** (pengendalian) di kedua sisi
- Berkembang di industri migas setelah Piper Alpha (1988)
- Terdaftar dalam ISO 31010 sebagai teknik penilaian risiko

---

# Anatomi Bow Tie

```svg
<svg viewBox="0 0 900 460">
  <g stroke="var(--foreground)" stroke-width="2.5" fill="none" opacity="0.7">
    <line x1="170" y1="120" x2="400" y2="230"/>
    <line x1="170" y1="230" x2="400" y2="230"/>
    <line x1="170" y1="340" x2="400" y2="230"/>
    <line x1="500" y1="230" x2="730" y2="120"/>
    <line x1="500" y1="230" x2="730" y2="230"/>
    <line x1="500" y1="230" x2="730" y2="340"/>
  </g>
  <g fill="var(--red)" opacity="0.9">
    <rect x="20" y="90" width="150" height="60" rx="8"/>
    <rect x="20" y="200" width="150" height="60" rx="8"/>
    <rect x="20" y="310" width="150" height="60" rx="8"/>
  </g>
  <g fill="var(--magenta)" opacity="0.9">
    <rect x="730" y="90" width="150" height="60" rx="8"/>
    <rect x="730" y="200" width="150" height="60" rx="8"/>
    <rect x="730" y="310" width="150" height="60" rx="8"/>
  </g>
  <g fill="var(--green)">
    <rect x="213" y="126" width="14" height="36" rx="3"/><rect x="293" y="164" width="14" height="36" rx="3"/>
    <rect x="213" y="212" width="14" height="36" rx="3"/><rect x="293" y="212" width="14" height="36" rx="3"/>
    <rect x="213" y="298" width="14" height="36" rx="3"/><rect x="293" y="260" width="14" height="36" rx="3"/>
  </g>
  <g fill="var(--cyan)">
    <rect x="593" y="164" width="14" height="36" rx="3"/><rect x="673" y="126" width="14" height="36" rx="3"/>
    <rect x="593" y="212" width="14" height="36" rx="3"/><rect x="673" y="212" width="14" height="36" rx="3"/>
    <rect x="593" y="260" width="14" height="36" rx="3"/><rect x="673" y="298" width="14" height="36" rx="3"/>
  </g>
  <circle cx="450" cy="230" r="62" fill="var(--yellow)"/>
  <g font-size="19" font-weight="bold" text-anchor="middle" fill="var(--background)">
    <text x="450" y="225">Top</text><text x="450" y="248">Event</text>
    <text x="95" y="126">Ancaman 1</text><text x="95" y="236">Ancaman 2</text><text x="95" y="346">Ancaman 3</text>
    <text x="805" y="126">Dampak 1</text><text x="805" y="236">Dampak 2</text><text x="805" y="346">Dampak 3</text>
  </g>
  <g font-size="20" text-anchor="middle">
    <text x="450" y="60" fill="var(--yellow)" font-weight="bold">BAHAYA (Hazard)</text>
    <line x1="450" y1="72" x2="450" y2="160" stroke="var(--yellow)" stroke-width="2" stroke-dasharray="6 5"/>
    <text x="260" y="420" fill="var(--green)" font-weight="bold">Barrier pencegahan</text>
    <text x="640" y="420" fill="var(--cyan)" font-weight="bold">Barrier mitigasi</text>
  </g>
</svg>
```

---

# Komponen utama

- **Hazard** — sumber potensi bahaya (BBM, tekanan, tegangan)
- **Top event** — hilangnya kendali atas hazard
- **Threat** — penyebab yang memicu top event
- **Consequence** — dampak ke manusia, lingkungan, aset
- **Barrier** — pengendalian pencegah dan pemulih
- **Escalation factor** — hal yang melemahkan barrier

---

# Contoh: kebocoran gas LPG

```svg
<svg viewBox="0 0 900 400">
  <g stroke="var(--foreground)" stroke-width="2.5" fill="none" opacity="0.7">
    <line x1="170" y1="110" x2="380" y2="200"/><line x1="170" y1="290" x2="380" y2="200"/>
    <line x1="520" y1="200" x2="730" y2="110"/><line x1="520" y1="200" x2="730" y2="290"/>
  </g>
  <g fill="var(--red)"><rect x="20" y="80" width="150" height="60" rx="8"/><rect x="20" y="260" width="150" height="60" rx="8"/></g>
  <g fill="var(--magenta)"><rect x="730" y="80" width="150" height="60" rx="8"/><rect x="730" y="260" width="150" height="60" rx="8"/></g>
  <circle cx="450" cy="200" r="70" fill="var(--yellow)"/>
  <g fill="var(--green)">
    <rect x="253" y="129" width="14" height="42" rx="3"/><rect x="253" y="229" width="14" height="42" rx="3"/>
  </g>
  <g fill="var(--cyan)">
    <rect x="633" y="129" width="14" height="42" rx="3"/><rect x="633" y="229" width="14" height="42" rx="3"/>
  </g>
  <g font-size="17" font-weight="bold" text-anchor="middle" fill="var(--background)">
    <text x="95" y="116">Selang</text><text x="95" y="136" font-size="15">retak</text>
    <text x="95" y="296">Regulator</text><text x="95" y="316" font-size="15">rusak</text>
    <text x="805" y="116">Kebakaran</text><text x="805" y="136" font-size="15">dapur</text>
    <text x="805" y="296">Ledakan</text><text x="805" y="316" font-size="15">ruangan</text>
    <text x="450" y="195" font-size="20">Gas LPG</text><text x="450" y="220" font-size="20">bocor</text>
  </g>
  <g font-size="16" text-anchor="middle">
    <text x="260" y="95" fill="var(--green)">Inspeksi berkala</text>
    <text x="260" y="320" fill="var(--green)">Katup pengaman</text>
    <text x="640" y="95" fill="var(--cyan)">Detektor gas</text>
    <text x="640" y="320" fill="var(--cyan)">Ventilasi &amp; APAR</text>
    <text x="450" y="370" fill="var(--yellow)" font-weight="bold">Hazard: LPG bertekanan</text>
  </g>
</svg>
```

---

# Jenis barrier

```svg
<svg viewBox="0 0 900 300">
  <g>
    <rect x="30" y="40" width="250" height="150" rx="16" fill="var(--accent)" opacity="0.9"/>
    <rect x="325" y="40" width="250" height="150" rx="16" fill="var(--green)" opacity="0.9"/>
    <rect x="620" y="40" width="250" height="150" rx="16" fill="var(--yellow)" opacity="0.9"/>
  </g>
  <g text-anchor="middle" fill="var(--background)" font-weight="bold">
    <text x="155" y="95" font-size="28">Teknis</text>
    <text x="155" y="130" font-size="19" font-weight="normal">katup, alarm, sekat,</text>
    <text x="155" y="155" font-size="19" font-weight="normal">interlock</text>
    <text x="450" y="95" font-size="28">Prosedural</text>
    <text x="450" y="130" font-size="19" font-weight="normal">SOP, izin kerja,</text>
    <text x="450" y="155" font-size="19" font-weight="normal">inspeksi, JSA</text>
    <text x="745" y="95" font-size="28">Manusia</text>
    <text x="745" y="130" font-size="19" font-weight="normal">kompetensi, respons</text>
    <text x="745" y="155" font-size="19" font-weight="normal">darurat, kepatuhan</text>
  </g>
  <text x="450" y="250" font-size="22" text-anchor="middle">Semakin teknis, semakin andal. Semakin bergantung manusia, semakin rentan.</text>
</svg>
```

---

# Faktor eskalasi

Barrier juga bisa gagal. Bow Tie mencatat *mengapa*:

- Perawatan tertunda
- Pelatihan tidak memadai
- Alarm dinonaktifkan
- Komunikasi shift buruk

Setiap faktor diberi **kendali pendukung** dan **pemilik** yang jelas

---

# Cara menyusun Bow Tie

1. Pilih hazard dan top event
2. Identifikasi ancaman (bisa dari FTA)
3. Identifikasi konsekuensi (bisa dari ETA)
4. Pasang barrier pencegah dan mitigasi
5. Cari faktor eskalasi
6. Tetapkan pemilik dan jadwal verifikasi barrier

---

# FTA, ETA, dan Bow Tie saling melengkapi

```svg
<svg viewBox="0 40 900 240">
  <g stroke="var(--foreground)" stroke-width="3" fill="none">
    <line x1="270" y1="120" x2="320" y2="120"/><polygon points="320,108 340,120 320,132" fill="var(--foreground)"/>
    <line x1="580" y1="120" x2="630" y2="120"/>
    <polygon points="580,108 560,120 580,132" fill="var(--foreground)"/>
  </g>
  <rect x="20" y="60" width="250" height="120" rx="14" fill="var(--accent)"/>
  <rect x="340" y="60" width="220" height="120" rx="60" fill="var(--yellow)"/>
  <rect x="630" y="60" width="250" height="120" rx="14" fill="var(--magenta)"/>
  <g text-anchor="middle" fill="var(--background)" font-weight="bold">
    <text x="145" y="112" font-size="30">FTA</text><text x="145" y="145" font-size="18" font-weight="normal">penyebab &amp; logika</text>
    <text x="450" y="112" font-size="26">Bow Tie</text><text x="450" y="145" font-size="18" font-weight="normal">barrier &amp; kontrol</text>
    <text x="755" y="112" font-size="30">ETA</text><text x="755" y="145" font-size="18" font-weight="normal">skenario dampak</text>
  </g>
  <text x="450" y="250" font-size="22" text-anchor="middle">FTA memperkaya sisi kiri, ETA memperkaya sisi kanan</text>
</svg>
```

---

# Perbandingan

| Aspek | FTA | ETA | Bow Tie |
| --- | --- | --- | --- |
| Arah | Ke penyebab | Ke dampak | Penyebab ke dampak |
| Pertanyaan | Mengapa? | Lalu apa? | Bagaimana kendali? |
| Titik awal | Top event | Kejadian awal | Hazard + top event |
| Fokus | Logika gagal | Barrier mitigasi | Semua barrier |
| Hasil | Cut set, P | Frekuensi hasil | Peta kontrol |
| Kuantitatif | Kuat | Kuat | Umumnya kualitatif |

---

# Contoh Soal 1

```svg
<svg viewBox="0 0 800 400">
  <g stroke="var(--foreground)" stroke-width="2.5" fill="none">
    <line x1="400" y1="62" x2="400" y2="76"/>
    <path d="M400,112 L400,130 L230,130 L230,150"/><line x1="400" y1="130" x2="570" y2="130"/><line x1="570" y1="130" x2="570" y2="150"/>
    <path d="M230,196 L230,212 L140,212 L140,240"/><path d="M230,212 L320,212 L320,240"/>
    <path d="M570,196 L570,212 L480,212 L480,240"/><path d="M570,212 L660,212 L660,240"/>
  </g>
  <rect x="290" y="10" width="220" height="52" rx="6" fill="var(--red)" opacity="0.9"/>
  <rect x="130" y="150" width="200" height="46" rx="6" fill="var(--accent)" opacity="0.9"/>
  <rect x="470" y="150" width="200" height="46" rx="6" fill="var(--accent)" opacity="0.9"/>
  <path d="M380,112 L380,96 A20,20 0 0 1 420,96 L420,112 Z" fill="var(--background)" stroke="var(--foreground)" stroke-width="3"/>
  <g fill="var(--green)"><circle cx="140" cy="262" r="22"/><circle cx="320" cy="262" r="22"/><circle cx="480" cy="262" r="22"/><circle cx="660" cy="262" r="22"/></g>
  <g font-size="16" text-anchor="middle" fill="var(--background)" font-weight="bold">
    <text x="400" y="34">Pekerja jatuh</text><text x="400" y="54">dari perancah</text>
    <text x="230" y="178">G1 Pijakan buruk</text><text x="570" y="178">G2 Tak terlindungi</text>
    <text x="140" y="268">A</text><text x="320" y="268">B</text><text x="480" y="268">C</text><text x="660" y="268">D</text>
  </g>
  <g font-size="15" text-anchor="middle">
    <text x="140" y="302">Papan lapuk</text><text x="140" y="322" fill="var(--yellow)">0,04</text>
    <text x="320" y="302">Salah pasang</text><text x="320" y="322" fill="var(--yellow)">0,06</text>
    <text x="480" y="302">Tanpa harness</text><text x="480" y="322" fill="var(--yellow)">0,20</text>
    <text x="660" y="302">Angkur gagal</text><text x="660" y="322" fill="var(--yellow)">0,10</text>
  </g>
  <text x="400" y="100" font-size="14" font-weight="bold" text-anchor="middle" fill="var(--foreground)">AND</text>
  <text x="230" y="226" font-size="12" text-anchor="middle" fill="var(--foreground)">OR</text>
  <text x="570" y="226" font-size="12" text-anchor="middle" fill="var(--foreground)">OR</text>
  <text x="400" y="365" font-size="19" text-anchor="middle" fill="var(--yellow)" font-weight="bold">Hitung P(top event) dan sebutkan semua minimal cut set</text>
  <text x="400" y="392" font-size="15" text-anchor="middle" opacity="0.8">Top event = G1 AND G2 · P dasar = asumsi ilustrasi</text>
</svg>
```

---

# Pembahasan Soal 1

```svg
<svg viewBox="0 0 900 340">
  <g font-size="24">
    <text x="40" y="45" fill="var(--accent)" font-weight="bold">P(G1) = 1 − (0,96 × 0,94)</text>
    <text x="40" y="82">= 0,0976</text>
    <text x="40" y="135" fill="var(--accent)" font-weight="bold">P(G2) = 1 − (0,80 × 0,90)</text>
    <text x="40" y="172">= 0,28</text>
    <text x="40" y="225" fill="var(--accent)" font-weight="bold">P(top) = 0,0976 × 0,28</text>
    <text x="40" y="262" fill="var(--red)" font-weight="bold">= 0,0273 (±2,7%)</text>
  </g>
  <line x1="520" y1="20" x2="520" y2="300" stroke="var(--dark-foreground)" stroke-width="2"/>
  <g font-size="24" text-anchor="middle">
    <text x="710" y="45" fill="var(--yellow)" font-weight="bold">Minimal cut set</text>
    <text x="710" y="100">{A, C}   {A, D}</text>
    <text x="710" y="145">{B, C}   {B, D}</text>
    <text x="710" y="205" font-size="20">Orde 2, jumlah = 4</text>
    <text x="710" y="245" font-size="20">Estimasi ΣP = 0,030</text>
  </g>
</svg>
```

---

# Contoh Soal 2

Sebuah mesin berhenti bila:

**A** (sensor suhu rusak) **ATAU** gabungan **B** (pompa utama mati) **DAN** **C** (pompa cadangan mati)

P(A) = 0,01 · P(B) = 0,10 · P(C) = 0,20

1. Gambar pohon kegagalannya
2. Tentukan minimal cut set dan *single point of failure*
3. Hitung P(top event)

---

# Pembahasan Soal 2

```svg
<svg viewBox="0 0 900 330">
  <g font-size="24">
    <text x="40" y="45" fill="var(--accent)" font-weight="bold">Struktur: Top = A OR (B AND C)</text>
    <text x="40" y="100" fill="var(--yellow)" font-weight="bold">Minimal cut set</text>
    <text x="40" y="138">{A}   dan   {B, C}</text>
    <text x="40" y="190" fill="var(--red)" font-weight="bold">Single point of failure: A</text>
    <text x="40" y="226" font-size="19">satu kegagalan saja sudah cukup (orde 1)</text>
  </g>
  <g font-size="24">
    <text x="560" y="100" fill="var(--accent)" font-weight="bold">P(B,C) = 0,10 × 0,20</text>
    <text x="560" y="138" fill="var(--accent)" font-weight="bold">= 0,02</text>
    <text x="560" y="205" font-weight="bold" fill="var(--red)">P(top) = 1 − 0,99 × 0,98</text>
    <text x="560" y="243" font-weight="bold" fill="var(--red)">= 0,0298</text>
  </g>
</svg>
```

---

# Contoh Soal 3

Kebakaran di gudang bahan kimia, f = **0,2 / tahun**

- **B1** Detektor asap dan alarm bekerja: 0,95
- **B2** Sprinkler otomatis aktif: 0,90

1. Gambar *event tree* (kejadian awal, B1, B2)
2. Hitung frekuensi tiap hasil akhir
3. Bila sprinkler ditingkatkan menjadi 0,99, berapa frekuensi kebakaran besar sekarang?

---

# Pembahasan Soal 3: pohon kejadian

```svg
<svg viewBox="0 0 900 400">
  <g font-size="17" font-weight="bold" text-anchor="middle">
    <text x="330" y="28" fill="var(--green)">B1 Detektor asap</text><text x="330" y="48" fill="var(--green)">&amp; alarm bekerja</text>
    <text x="530" y="28" fill="var(--cyan)">B2 Sprinkler</text><text x="530" y="48" fill="var(--cyan)">aktif</text>
    <text x="750" y="38" fill="var(--yellow)">Hasil (per tahun)</text>
  </g>
  <rect x="10" y="165" width="150" height="70" rx="8" fill="var(--red)" opacity="0.9"/>
  <g font-size="16" font-weight="bold" text-anchor="middle" fill="var(--background)">
    <text x="85" y="192">Kebakaran</text><text x="85" y="214" font-size="14">f = 0,2 / tahun</text>
  </g>
  <g stroke="var(--foreground)" stroke-width="2.5" fill="none">
    <line x1="160" y1="200" x2="260" y2="200"/>
    <polyline points="400,120 260,120 260,280 400,280"/>
    <polyline points="640,80 400,80 400,160 640,160"/>
    <polyline points="640,240 400,240 400,320 640,320"/>
  </g>
  <g font-size="15" text-anchor="middle">
    <text x="330" y="112">Ya 0,95</text><text x="330" y="304">Tidak 0,05</text>
    <text x="520" y="72">Ya 0,90</text><text x="520" y="152">Tidak 0,10</text>
    <text x="520" y="232">Ya 0,90</text><text x="520" y="312">Tidak 0,10</text>
  </g>
  <g font-size="18" font-weight="bold">
    <text x="660" y="78" fill="var(--green)">Padam dini</text>
    <text x="660" y="158" fill="var(--yellow)">Padam oleh regu</text>
    <text x="660" y="238" fill="var(--cyan)">Padam tanpa alarm</text>
    <text x="660" y="318" fill="var(--red)">Kebakaran besar</text>
  </g>
  <g font-size="16">
    <text x="660" y="100">f = 0,171</text><text x="660" y="180">f = 0,019</text>
    <text x="660" y="260">f = 0,009</text><text x="660" y="340">f = 0,001</text>
  </g>
</svg>
```

---

# Pembahasan Soal 3: perhitungan

| Hasil | Perhitungan | f / tahun |
| --- | --- | ---: |
| Padam dini | 0,2 × 0,95 × 0,90 | 0,171 |
| Padam oleh regu | 0,2 × 0,95 × 0,10 | 0,019 |
| Padam tanpa alarm | 0,2 × 0,05 × 0,90 | 0,009 |
| Kebakaran besar | 0,2 × 0,05 × 0,10 | 0,001 |

Total = 0,2. Dengan sprinkler 0,99: 0,2 × 0,05 × **0,01** = **0,0001** — turun 10 kali lipat

---

# Contoh Soal 4

Kebocoran **amonia** dari sistem pendingin pabrik es

Susun Bow Tie yang memuat:

- Hazard dan top event
- 2 ancaman, masing-masing 1 barrier pencegah
- 2 konsekuensi, masing-masing 1 barrier mitigasi
- Jenis tiap barrier (teknis / prosedural / manusia)

---

# Pembahasan Soal 4 (contoh jawaban)

```svg
<svg viewBox="0 0 900 400">
  <g stroke="var(--foreground)" stroke-width="2.5" fill="none" opacity="0.7">
    <line x1="190" y1="110" x2="380" y2="200"/><line x1="190" y1="290" x2="380" y2="200"/>
    <line x1="520" y1="200" x2="710" y2="110"/><line x1="520" y1="200" x2="710" y2="290"/>
  </g>
  <g fill="var(--red)"><rect x="10" y="80" width="180" height="60" rx="8"/><rect x="10" y="260" width="180" height="60" rx="8"/></g>
  <g fill="var(--magenta)"><rect x="710" y="80" width="180" height="60" rx="8"/><rect x="710" y="260" width="180" height="60" rx="8"/></g>
  <circle cx="450" cy="200" r="70" fill="var(--yellow)"/>
  <g fill="var(--green)"><rect x="263" y="130" width="14" height="40" rx="3"/><rect x="263" y="230" width="14" height="40" rx="3"/></g>
  <g fill="var(--cyan)"><rect x="623" y="130" width="14" height="40" rx="3"/><rect x="623" y="230" width="14" height="40" rx="3"/></g>
  <g font-size="16" font-weight="bold" text-anchor="middle" fill="var(--background)">
    <text x="100" y="116">Korosi pipa</text>
    <text x="100" y="296">Salah operasi</text>
    <text x="800" y="116">Keracunan</text>
    <text x="800" y="296">Cemar lingkungan</text>
    <text x="450" y="195" font-size="19">Amonia</text><text x="450" y="218" font-size="19">terlepas</text>
  </g>
  <g font-size="15" text-anchor="middle">
    <text x="270" y="30" fill="var(--green)">Inspeksi ketebalan</text><text x="270" y="48" fill="var(--green)">(prosedural)</text>
    <text x="270" y="345" fill="var(--green)">Interlock tekanan</text><text x="270" y="363" fill="var(--green)">(teknis)</text>
    <text x="630" y="30" fill="var(--cyan)">Detektor + SCBA</text><text x="630" y="48" fill="var(--cyan)">(teknis/manusia)</text>
    <text x="630" y="345" fill="var(--cyan)">Tanggul penahan</text><text x="630" y="363" fill="var(--cyan)">(teknis)</text>
    <text x="450" y="395" fill="var(--yellow)" font-weight="bold">Hazard: amonia bertekanan</text>
  </g>
</svg>
```

---

# Latihan

Pilih satu skenario:

- Kebakaran pada ruang laboratorium kimia
- Pekerja jatuh dari ketinggian
- Kebocoran amonia pada pabrik es

**Tugas:** buat FTA (min. 2 level), ETA (2 barrier), lalu Bow Tie dengan 2 barrier per sisi

<!-- Waktu pengerjaan 40 menit, berkelompok 3-4 orang. Presentasikan 5 menit per kelompok. -->

---

# Ringkasan

- **FTA**: mengurai *mengapa* — logika AND/OR, cut set, probabilitas
- **ETA**: menelusuri *apa yang terjadi setelahnya* — cabang barrier dan frekuensi hasil
- **Bow Tie**: memetakan *bagaimana* — ancaman, barrier, konsekuensi
- Keduanya divisualkan, mudah dikomunikasikan
- Kombinasikan: FTA mengisi sisi ancaman Bow Tie
- Barrier hanya berguna bila **dirawat dan diverifikasi**

---

# Referensi

- IEC 61025 — *Fault Tree Analysis (FTA)*
- IEC 62502 — *Event Tree Analysis (ETA)*
- ISO/IEC 31010 — *Risk assessment techniques*
- NUREG-0492 — *Fault Tree Handbook*, US NRC (1981)
- CCPS & Energy Institute — *Bow Ties in Risk Management* (2018)
- Reason, J. — *Human Error* (1990)

---

# Terima kasih

Ada pertanyaan?
