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
title: "Pertemuan 7 — Kalkulator Kebutuhan Energi & Makronutrien"
---

# Pertemuan 7
## Kalkulator Digital Kebutuhan Energi & Makronutrien

Sistem Teknologi Informasi · TTN60303 · 3 SKS
S1 Gizi · ITEKES Tritunas Nasional

<!-- Praktikum Terbimbing & Kuis 1 (bobot 10%). Pastikan mahasiswa sudah mengunduh Kalkulator_Gizi_Pertemuan_7.xlsx. -->

---

# Sub-CPMK

Mahasiswa mampu **merancang model kalkulator digital** perhitungan kebutuhan energi (BMR, TEE) dan **pembagian makronutrien** diet.

---

# Indikator Penilaian

- Ketepatan rumus **Harris-Benedict** & **Mifflin-St Jeor**
- Penerapan faktor aktivitas & faktor stres
- Pembagian makronutrien & porsi diet

---

# Agenda (3 x 50')

| Waktu | Kegiatan |
| --- | --- |
| 40' | Konsep BMR, TEE, faktor, makronutrien |
| 90' | Praktikum membangun kalkulator Excel |
| 20' | Kuis 1 |

---

# Istilah penting

| Singkatan | Kepanjangan | Arti |
| --- | --- | --- |
| BMR | *Basal Metabolic Rate* | Energi minimal saat istirahat total |
| TEE | *Total Energy Expenditure* | Total energi yang dikeluarkan per hari |
| FA / FS | Faktor Aktivitas / Stres | Pengali BMR sesuai aktivitas & kondisi klinis |
| IMT | Indeks Massa Tubuh | BB (kg) / TB (m)² |

---

# Apa itu BMR?

**Basal Metabolic Rate** (laju metabolisme basal):
energi **minimal** yang dibutuhkan tubuh untuk fungsi vital saat **istirahat total**, dalam kkal/hari

- Bernapas, detak jantung, sirkulasi darah
- Menjaga suhu tubuh
- Kerja otak, saraf, hati, ginjal
- Pembentukan & perbaikan sel

---

# Syarat pengukuran BMR

- Pagi hari, segera setelah bangun tidur
- Puasa 10–12 jam
- Berbaring diam, sadar, dan rileks
- Suhu ruang nyaman (termonetral)
- Tidak sedang sakit atau demam

<!-- Diukur dengan kalorimetri indirek: O2 yang dihirup dan CO2 yang dikeluarkan. Karena syaratnya ketat, di praktik BMR lebih sering diperkirakan dengan rumus. -->

---

# Faktor yang memengaruhi BMR

| Faktor | Pengaruh |
| --- | --- |
| Massa otot (bebas lemak) | Makin banyak otot → BMR ↑ |
| Jenis kelamin | Pria umumnya lebih tinggi |
| Umur | Bertambah umur → BMR ↓ |
| Ukuran tubuh (BB, TB) | Tubuh lebih besar → BMR ↑ |
| Tiroid, demam, hamil, tumbuh | BMR ↑ |

---

# BMR dalam energi harian

- BMR ≈ **60–70%** dari total energi harian (TEE)
- Sisanya: **aktivitas fisik** & **efek termik makanan** (±10%)

**BMR vs RMR**
RMR (*Resting Metabolic Rate*) diukur dengan syarat lebih longgar, ±10% lebih tinggi. Di praktik sering dipakai bergantian.

<!-- Mifflin-St Jeor sebenarnya memperkirakan RMR. Efek termik makanan = energi untuk mencerna, menyerap, dan menyimpan zat gizi. -->

---

# Mengapa menghitung kebutuhan energi?

- Dasar menyusun **diet & menu individu**, bukan "satu porsi untuk semua"
- Mencegah **kekurangan** (gizi kurang, otot menyusut) dan **kelebihan** (obesitas)
- Menetapkan target: **pertahankan, turunkan, atau naikkan** BB
- Pasien sakit butuh energi lebih → cegah malnutrisi rumah sakit, percepat penyembuhan

<!-- Tanpa angka kebutuhan, ahli gizi tidak punya patokan untuk merencanakan maupun mengevaluasi diet. -->

---

# Mengapa menghitung makronutrien?

| Zat gizi | Fungsi utama | Bila tidak tepat |
| --- | --- | --- |
| Protein | Membangun & memperbaiki jaringan, imunitas | Otot menyusut, luka lama sembuh |
| Lemak | Energi padat, vitamin A-D-E-K, asam lemak esensial | Berlebih → risiko jantung |
| Karbohidrat | Sumber energi utama, bahan bakar otak | Berlebih → gula darah naik (DM) |

<!-- Energi yang sama bisa berasal dari komposisi yang sangat berbeda. Karena itu total kkal saja tidak cukup. -->

---

# Makronutrien & kondisi klinis

- **Diabetes**: jumlah & jenis karbohidrat diatur
- **Ginjal kronik**: protein dibatasi
- **Luka bakar, pasca-operasi**: protein ditingkatkan
- **Jantung, hipertensi**: lemak jenuh dibatasi
- Gram makronutrien → diterjemahkan ke **bahan makanan** (TKPI, pertemuan 6)

---

# Dasar evaluasi asupan

% kecukupan = **asupan ÷ kebutuhan × 100%**

| % kecukupan energi | Kategori |
| --- | --- |
| < 70% | Defisit berat |
| 70 – 79% | Defisit sedang |
| 80 – 89% | Defisit ringan |
| 90 – 119% | Normal |
| ≥ 120% | Lebih |

<!-- Asupan dihitung pada pertemuan 6 (TKPI + VLOOKUP), kebutuhan dihitung hari ini. Keduanya digabung menjadi dasar intervensi gizi. Kategori mengacu klasifikasi tingkat konsumsi Depkes; cocokkan dengan pedoman yang dipakai prodi. -->

---

# Kenapa kalkulator digital?

- Hitung manual lambat & rawan salah ketik
- Satu model → dipakai untuk ratusan klien
- Mudah membandingkan rumus & skenario diet
- Hasil konsisten, terdokumentasi, bisa diaudit

<!-- Hubungkan dengan pertemuan 6: TKPI + VLOOKUP menghitung ASUPAN; hari ini kita menghitung KEBUTUHAN. Selisih keduanya = dasar intervensi gizi. -->

---

# Alur perhitungan

---

```svg
<svg viewBox="0 0 790 486">
  <rect x="10" y="60" width="110" height="110" rx="12" fill="none" stroke="var(--foreground)" stroke-width="4"/>
  <text x="65" y="112" text-anchor="middle" font-size="20" font-weight="bold" fill="var(--foreground)">Data</text>
  <text x="65" y="142" text-anchor="middle" font-size="12">JK·U·BB·TB</text>
  <path d="M122 115 L136 115 M130 109 L137 115 L130 121" stroke="var(--dark-foreground)" stroke-width="3" fill="none"/>
  <rect x="140" y="60" width="110" height="110" rx="12" fill="none" stroke="var(--accent)" stroke-width="4"/>
  <text x="195" y="112" text-anchor="middle" font-size="20" font-weight="bold" fill="var(--accent)">BMR</text>
  <text x="195" y="142" text-anchor="middle" font-size="12">HB / Mifflin</text>
  <path d="M252 115 L266 115 M260 109 L267 115 L260 121" stroke="var(--dark-foreground)" stroke-width="3" fill="none"/>
  <rect x="270" y="60" width="110" height="110" rx="12" fill="none" stroke="var(--yellow)" stroke-width="4"/>
  <text x="325" y="112" text-anchor="middle" font-size="20" font-weight="bold" fill="var(--yellow)">Faktor</text>
  <text x="325" y="142" text-anchor="middle" font-size="12">× FA × FS</text>
  <path d="M382 115 L396 115 M390 109 L397 115 L390 121" stroke="var(--dark-foreground)" stroke-width="3" fill="none"/>
  <rect x="400" y="60" width="110" height="110" rx="12" fill="none" stroke="var(--green)" stroke-width="4"/>
  <text x="455" y="112" text-anchor="middle" font-size="20" font-weight="bold" fill="var(--green)">TEE</text>
  <text x="455" y="142" text-anchor="middle" font-size="12">kkal/hari</text>
  <path d="M512 115 L526 115 M520 109 L527 115 L520 121" stroke="var(--dark-foreground)" stroke-width="3" fill="none"/>
  <rect x="530" y="60" width="110" height="110" rx="12" fill="none" stroke="var(--magenta)" stroke-width="4"/>
  <text x="585" y="112" text-anchor="middle" font-size="20" font-weight="bold" fill="var(--magenta)">Makro</text>
  <text x="585" y="142" text-anchor="middle" font-size="12">P·L·KH (g)</text>
  <path d="M642 115 L656 115 M650 109 L657 115 L650 121" stroke="var(--dark-foreground)" stroke-width="3" fill="none"/>
  <rect x="660" y="60" width="110" height="110" rx="12" fill="none" stroke="var(--cyan)" stroke-width="4"/>
  <text x="715" y="112" text-anchor="middle" font-size="20" font-weight="bold" fill="var(--cyan)">Porsi</text>
  <text x="715" y="142" text-anchor="middle" font-size="12">3 makan+2 sel.</text>
  <text x="10" y="215" font-size="15"><tspan font-weight="bold" fill="var(--accent)">BMR</tspan> = Basal Metabolic Rate</text>
  <text x="10" y="234" font-size="12" fill="var(--dark-foreground)">Energi minimal untuk fungsi vital (napas, jantung, suhu) saat istirahat total</text>
  <text x="10" y="261" font-size="15"><tspan font-weight="bold" fill="var(--yellow)">FA</tspan> = Faktor Aktivitas</text>
  <text x="10" y="280" font-size="12" fill="var(--dark-foreground)">Pengali BMR sesuai aktivitas fisik: bed rest 1,2 · ringan 1,375 · sedang 1,55 · berat 1,725</text>
  <text x="10" y="307" font-size="15"><tspan font-weight="bold" fill="var(--yellow)">FS</tspan> = Faktor Stres</text>
  <text x="10" y="326" font-size="12" fill="var(--dark-foreground)">Pengali BMR sesuai kondisi klinis: sehat 1,0 · operasi besar 1,2 · sepsis 1,5 · luka bakar 1,8</text>
  <text x="10" y="353" font-size="15"><tspan font-weight="bold" fill="var(--green)">TEE</tspan> = Total Energy Expenditure</text>
  <text x="10" y="372" font-size="12" fill="var(--dark-foreground)">Total energi sehari = BMR × FA × FS (± koreksi diet)</text>
  <text x="10" y="399" font-size="15"><tspan font-weight="bold" fill="var(--magenta)">Makro</tspan> = Makronutrien: Protein, Lemak, Karbohidrat</text>
  <text x="10" y="418" font-size="12" fill="var(--dark-foreground)">% energi → gram: protein &amp; KH ÷ 4 kkal/g, lemak ÷ 9 kkal/g</text>
  <text x="10" y="445" font-size="15"><tspan font-weight="bold" fill="var(--cyan)">Porsi</tspan> = Pembagian energi per waktu makan</text>
  <text x="10" y="464" font-size="12" fill="var(--dark-foreground)">Pagi 20% · Selingan 10% · Siang 30% · Selingan 10% · Malam 30%</text>
</svg>
```

<!-- Inilah urutan sel pada sheet Kalkulator: input kuning di kiri, hasil hijau mengalir ke bawah. -->

---

# Status gizi dulu

**IMT (Indeks Massa Tubuh)** = BB (kg) ÷ TB (m)²

| IMT | Status (Kemenkes) |
| --- | --- |
| < 17,0 | Kurus berat |
| 17,0 – 18,4 | Kurus ringan |
| 18,5 – 25,0 | Normal |
| 25,1 – 27,0 | Gemuk |
| > 27,0 | Obesitas |

---

# Berat Badan Ideal (Broca)

BBI = (TB − 100) − 10% × (TB − 100)
atau ringkasnya **BBI = 0,9 × (TB − 100)**

- TB = tinggi badan (cm), BBI dalam kg
- **Tanpa** pengurangan 10% bila pria TB < 160 cm atau wanita TB < 150 cm

<!-- Rumus dasar dari Paul Broca (dokter Prancis, abad ke-19): BBI = TB - 100. Modifikasi -10% dipakai luas di Indonesia, termasuk pada konsensus PERKENI untuk diabetes. -->

---

# Memahami BBI

- **Berat Badan Ideal**: berat acuan yang sehat untuk tinggi badan tertentu
- Dipakai sebagai **target** berat badan klien
- Dasar hitung energi bila BB aktual tidak mewakili
- Keterbatasan: tidak melihat massa otot, kerangka, dan umur

---

# Status gizi berdasarkan % BBI

% BBI = BB aktual ÷ BBI × 100%

| % BBI | Status |
| --- | --- |
| < 90% | BB kurang |
| 90 – 110% | BB normal |
| 110 – 120% | BB lebih |
| > 120% | Gemuk / obesitas |

<!-- Klasifikasi yang dipakai pada perhitungan kebutuhan energi diabetes (PERKENI). Sebagai pelengkap IMT. -->

---

# Contoh BBI

| Klien | TB | Hitung BBI | BBI | BB | % BBI |
| --- | ---: | --- | ---: | ---: | ---: |
| Tn. A | 170 | 0,9 × 70 | 63,0 | 70 | 111% |
| Ny. B | 155 | 0,9 × 55 | 49,5 | 78 | 158% |
| Ny. H | 150 | 0,9 × 50 | 45,0 | 55 | 122% |
| Wanita X | 148 | 148 − 100 | 48,0 | – | – |

<!-- Wanita X: TB < 150 cm sehingga tidak dikurangi 10%. Ny. H tepat 150 cm, jadi tetap dikurangi. Tn. A BB lebih (111%), Ny. B gemuk (158%). -->

---

# Kapan memakai BBI?

| Kondisi klien | Dasar berat |
| --- | --- |
| Status gizi normal | BB aktual |
| Obesitas / BB lebih | **BBI** (hindari kebutuhan berlebih) |
| Edema / asites | **BBI** (BB aktual tertambah cairan) |
| Gizi kurang | BB aktual, target naik bertahap |

Di Excel: pilih **Dasar berat badan** → *BB Aktual* / *BB Ideal*

<!-- Demo: ubah sel C14 pada sheet Kalkulator menjadi "BB Ideal" untuk Ny. B dan lihat perubahan BMR serta target energi. -->

---

# Rumus Harris-Benedict

**Laki-laki**
BMR = 66,47 + 13,75·BB + 5,003·TB − 6,755·U

**Perempuan**
BMR = 655,1 + 9,563·BB + 1,850·TB − 4,676·U

BB = berat badan (kg) · TB = tinggi badan (cm) · U = umur (tahun)

<!-- Tunjukkan: tiap variabel punya koefisien berbeda untuk pria dan wanita, termasuk konstanta awal. -->

---

# Dari mana angka-angka itu?

Hasil **regresi linear berganda** dari data pengukuran nyata

1. BMR 239 orang diukur dengan **kalorimetri** (O₂ masuk, CO₂ keluar)
2. Dicatat juga BB, TB, dan umur tiap orang
3. Dicari persamaan yang paling cocok dengan data
4. Dihitung terpisah untuk pria & wanita

BMR = **a** + **b**·BB + **c**·TB − **d**·U

<!-- Angka asli publikasi 1919 lebih panjang: pria 66,4730 + 13,7516·BB + 5,0033·TB − 6,7550·U; wanita 655,0955 + 9,5634·BB + 1,8496·TB − 4,6756·U. Yang kita pakai adalah pembulatannya. -->

---

# Arti setiap angka

| Angka | Pria | Wanita | Artinya |
| --- | ---: | ---: | --- |
| **a** konstanta | 66,47 | 655,1 | Titik awal persamaan (*intercept*) |
| **b** × BB | 13,75 | 9,563 | +kkal untuk setiap 1 kg |
| **c** × TB | 5,003 | 1,850 | +kkal untuk setiap 1 cm |
| **d** × U | 6,755 | 4,676 | −kkal untuk setiap 1 tahun |

<!-- Konstanta bukan BMR orang dengan BB/TB/U = 0, melainkan angka penyeimbang hasil regresi. Pada wanita konstanta besar tetapi koefisiennya kecil, sehingga pengaruh BB, TB, dan umur lebih landai. -->

---

# Membaca koefisien

**BMR** (*Basal Metabolic Rate*) = laju metabolisme basal

Tn. A naik **1 kg** → BMR naik **13,75 kkal**
Tn. A tambah **1 tahun** → BMR turun **6,755 kkal**

- Tiap kg lebih berpengaruh pada pria (13,75) daripada wanita (9,563)
- Umur menurunkan BMR karena massa otot berkurang
- Di Excel, koefisien sejenis bisa dicari sendiri dengan fungsi `LINEST`

<!-- Tantangan opsional: beri data BMR terukur 20 orang, minta mahasiswa memakai =LINEST(BMR, BB:U) untuk menemukan koefisien regresi mereka sendiri. Ini menghubungkan gizi dengan sistem teknologi informasi. -->

---

# Memahami Harris-Benedict

- Disusun **J. A. Harris & F. G. Benedict (1919)**
- Data 239 orang dewasa sehat (136 pria, 103 wanita)
- BB & TB **menambah** BMR, umur **mengurangi** BMR
- Konstanta wanita besar (655,1), koefisien BB lebih kecil
- Cenderung **overestimate 5–15%** pada populasi masa kini
- Masih banyak dipakai di rumah sakit & buku ajar

<!-- Penyebab overestimate: subjek 1919 lebih aktif & komposisi tubuh berbeda. Ada versi revisi Roza & Shizgal (1984) dengan koefisien sedikit berbeda. -->

---

# Contoh Harris-Benedict: Tn. A

Laki-laki · 30 th · 70 kg · 170 cm

| Komponen | Hitung | Hasil |
| --- | --- | ---: |
| Konstanta | 66,47 | 66,47 |
| Berat | 13,75 × 70 | + 962,50 |
| Tinggi | 5,003 × 170 | + 850,51 |
| Umur | 6,755 × 30 | − 202,65 |
| **BMR** | | **1.676,83 ≈ 1.677 kkal** |

---

# Rumus Mifflin-St Jeor

**Laki-laki**
BMR = 10·BB + 6,25·TB − 5·U **+ 5**

**Perempuan**
BMR = 10·BB + 6,25·TB − 5·U **− 161**

Koefisien sama untuk pria & wanita, yang berbeda **hanya konstanta akhir**

<!-- Selisih konstanta 166 kkal mencerminkan massa otot pria yang umumnya lebih besar. -->

---

# Memahami Mifflin-St Jeor

- Disusun **M. D. Mifflin, S. T. St Jeor dkk. (1990)**
- Data 498 orang dewasa usia 19–78 th, termasuk **obesitas**
- Koefisien bulat → mudah dihitung & diingat
- Prediksi lebih dekat ke kalorimetri dibanding Harris-Benedict
- Direkomendasikan *Academy of Nutrition and Dietetics* untuk dewasa sehat & obesitas

<!-- Kajian Frankenfield dkk. (2005): Mifflin paling sering berada dalam ±10% dari BMR terukur. Tetap merupakan estimasi; pada pasien kritis idealnya kalorimetri indirek. -->

---

# Contoh Mifflin-St Jeor: Tn. A

Laki-laki · 30 th · 70 kg · 170 cm

| Komponen | Hitung | Hasil |
| --- | --- | ---: |
| Berat | 10 × 70 | 700,0 |
| Tinggi | 6,25 × 170 | + 1.062,5 |
| Umur | 5 × 30 | − 150,0 |
| Konstanta pria | | + 5,0 |
| **BMR** | | **1.617,5 ≈ 1.618 kkal** |

<!-- Bandingkan dengan HB 1.677 kkal: selisih 59 kkal (±3,7%). -->

---

# Contoh: Tn. A

30 th · 70 kg · 170 cm · aktivitas ringan

| | BMR |
| --- | ---: |
| Harris-Benedict | 1.677 kkal |
| Mifflin-St Jeor | 1.618 kkal |

TEE = 1.618 × 1,375 × 1,0 = **2.225 kkal/hari**

---

# Faktor Aktivitas & Stres

| Aktivitas | FA | Kondisi | FS |
| --- | :---: | --- | :---: |
| Bed rest | 1,2 | Sehat | 1,0 |
| Ambulatory | 1,3 | Operasi kecil | 1,1 |
| Ringan | 1,375 | Operasi besar | 1,2 |
| Sedang | 1,55 | Sepsis | 1,5 |
| Berat | 1,725 | Luka bakar luas | 1,8 |

<!-- Nilai pembelajaran; semua bisa diubah di sheet Referensi. -->

---

# Pembagian makronutrien

| Zat gizi | % energi | kkal/gram |
| --- | :---: | :---: |
| Protein | 10 – 20% | 4 |
| Lemak | 20 – 30% | 9 |
| Karbohidrat | 45 – 65% | 4 |

gram = (target kkal × %) ÷ kkal/gram

---

# Contoh: Tn. A (2.225 kkal)

| Zat gizi | % | kkal | gram |
| --- | :---: | ---: | ---: |
| Protein | 15% | 334 | 83,4 |
| Lemak | 25% | 556 | 61,8 |
| Karbohidrat | 60% | 1.335 | 333,8 |

---

# Penyesuaian kondisi klinis

| Diet | P / L / KH % | Koreksi |
| --- | :---: | :---: |
| Diabetes Melitus | 20 / 25 / 55 | – |
| Hipertensi (DASH) | 18 / 27 / 55 | Na < 2 g |
| Obesitas | 20 / 25 / 55 | −500 kkal |
| Gizi kurang (TKTP) | 20 / 25 / 55 | +300 kkal |
| Ginjal kronik | 10 / 30 / 60 | P 0,6–0,8 g/kg |

<!-- Tekankan: kalkulator membantu, keputusan klinis tetap pada ahli gizi & pedoman terbaru (PERKENI, PERNEFRI). -->

---

# Pembagian porsi harian

---

```svg
<svg viewBox="0 0 780 380">
  <rect x="40" y="150" width="100" height="180" rx="8" fill="var(--accent)"/>
  <text x="90" y="116" text-anchor="middle" font-size="22" font-weight="bold">20%</text>
  <text x="90" y="140" text-anchor="middle" font-size="16" fill="var(--dark-foreground)">445 kkal</text>
  <text x="90" y="362" text-anchor="middle" font-size="18">Pagi</text>
  <rect x="190" y="240" width="100" height="90" rx="8" fill="var(--yellow)"/>
  <text x="240" y="206" text-anchor="middle" font-size="22" font-weight="bold">10%</text>
  <text x="240" y="230" text-anchor="middle" font-size="16" fill="var(--dark-foreground)">223 kkal</text>
  <text x="240" y="362" text-anchor="middle" font-size="18">Selingan</text>
  <rect x="340" y="60" width="100" height="270" rx="8" fill="var(--accent)"/>
  <text x="390" y="26" text-anchor="middle" font-size="22" font-weight="bold">30%</text>
  <text x="390" y="50" text-anchor="middle" font-size="16" fill="var(--dark-foreground)">668 kkal</text>
  <text x="390" y="362" text-anchor="middle" font-size="18">Siang</text>
  <rect x="490" y="240" width="100" height="90" rx="8" fill="var(--yellow)"/>
  <text x="540" y="206" text-anchor="middle" font-size="22" font-weight="bold">10%</text>
  <text x="540" y="230" text-anchor="middle" font-size="16" fill="var(--dark-foreground)">223 kkal</text>
  <text x="540" y="362" text-anchor="middle" font-size="18">Selingan</text>
  <rect x="640" y="60" width="100" height="270" rx="8" fill="var(--accent)"/>
  <text x="690" y="26" text-anchor="middle" font-size="22" font-weight="bold">30%</text>
  <text x="690" y="50" text-anchor="middle" font-size="16" fill="var(--dark-foreground)">668 kkal</text>
  <text x="690" y="362" text-anchor="middle" font-size="18">Malam</text>
</svg>
```

<!-- Contoh Tn. A 2.225 kkal: pola 3x makan + 2x selingan (20-10-30-10-30). -->

---

# Fungsi Excel yang dipakai

```excel
IMT      =ROUND(C8/(C9/100)^2,1)
Status   =VLOOKUP(F5,TabelIMT,2,TRUE)
BMR      =IF(C6="Laki-laki", rumus_pria, rumus_wanita)
Faktor   =VLOOKUP(C10,TabelFA,2,FALSE)
Gram     =ROUND(E23/H23,1)
```

+ **Data Validation** (dropdown & batas nilai) · **Conditional Formatting** (peringatan total ≠ 100%)

---

# File: Kalkulator_Gizi_Pertemuan_7.xlsx

| Sheet | Isi |
| --- | --- |
| Kalkulator | Input kuning → hasil hijau, grafik |
| Kasus_Latihan | 8 kasus klien + grafik HB vs Mifflin |
| Referensi | Tabel FA, FS, diet, porsi, IMT |
| Panduan_Praktikum | Langkah 1–10 |

---

# Praktikum (1/2)

1. Buat sheet **Kalkulator_Saya**
2. Input + Data Validation (JK, umur, BB, TB)
3. IMT & status dengan `VLOOKUP(...,TRUE)`
4. BMR HB & Mifflin dengan `IF` jenis kelamin
5. FA & FS dengan `VLOOKUP(...,FALSE)` → TEE

---

# Praktikum (2/2)

6. Pilih diet → % P/L/KH → gram
7. Bagi ke 3x makan + 2x selingan
8. Peringatan bila total ≠ 100%
9. Kerjakan sheet **Kasus_Latihan**
10. Grafik pie makronutrien & bar porsi

---

# Evaluasi hasil komputasi

- Selisih HB vs Mifflin > 10%? Diskusikan
- Target < 1.200 kkal → perlu pengawasan
- Klien obesitas: BB aktual atau BBI?
- Bandingkan dengan **asupan** (hasil pertemuan 6)

<!-- Contoh dari Kasus_Latihan: Ny. F selisih HB vs Mifflin ±13%. Tn. E obesitas (IMT 33,1) dengan koreksi −500 kkal. -->

---

# Output praktikum

- File: `NIM_Nama_Kalkulator_Gizi.xlsx`
- Kalkulator berfungsi untuk L/P & semua jenis diet
- Interpretasi singkat **3 kasus** dari Kasus_Latihan
- Unggah ke LMS sebelum pertemuan berikutnya

---

# Kuis 1

1. Apa beda BMR dan TEE?
2. Hitung BMR Mifflin: perempuan, 25 th, 55 kg, 160 cm.
3. BMR 1.400 kkal, FA 1,55, FS 1,0. Berapa TEE?
4. Target 2.000 kkal, lemak 25%. Berapa gram lemak?
5. Mengapa `VLOOKUP` status IMT memakai argumen `TRUE`?

<!-- Kunci: (1) BMR = energi basal istirahat total; TEE = BMR x aktivitas x stres (total harian). (2) 550+1000-125-161 = 1.264 kkal. (3) 2.170 kkal. (4) 500/9 = 55,6 g. (5) TRUE = pencocokan rentang (approximate), mencari batas bawah terdekat; tabel harus urut naik. -->

---

# Rangkuman

- BMR → × FA × FS → TEE → makronutrien → porsi
- Mifflin-St Jeor umumnya lebih akurat dari Harris-Benedict
- Kalkulator Excel = cepat, konsisten, mudah dievaluasi

**Minggu 8: UTS** — praktik analisis data gizi (materi Minggu 1–7)
