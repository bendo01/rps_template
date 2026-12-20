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
title: "Pertemuan 15 — Keamanan Siber OT & Privasi Data K3"
---

# Pertemuan 15
## Keamanan Siber OT & Privasi Data K3

Sistem Teknologi Informasi · TTN60303 · 3 SKS
S1 Teknik Keselamatan · ITEKES Tritunas Nasional

<!-- Diskusi & Tugas 4 (bobot 5%). Pertemuan terakhir sebelum UAS Minggu 16. -->

---

# Sub-CPMK

Mahasiswa mampu menganalisis **keamanan siber sistem kendali industri** (*OT Security*) serta **etika dan privasi data keselamatan kerja**.

<!-- Dibaca langsung dari RPS Minggu 15. -->

---

# Indikator Penilaian

- Identifikasi ancaman siber pada sistem kendali & keselamatan industri (**SCADA / SIS**)
- Analisis keabsahan dan integritas log insiden K3 (**audit trail**)
- Analisis kepatuhan etika & privasi data medis pekerja (**UU PDP**)

---

# Agenda (3 × 50')

| Waktu | Kegiatan |
| --- | --- |
| 50' | Keamanan siber industri (IT vs OT, SCADA/SIS, ISA/IEC 62443) |
| 40' | Integritas *audit trail* K3, etika data medis & UU PDP |
| 40' | Diskusi studi kasus kelompok |
| 20' | Penjelasan Tugas 4 & persiapan UAS |

---

# Mengapa Keamanan Siber = Masalah K3?

- Di dunia IT, serangan siber mencuri data atau mematikan layanan
- Di pabrik (OT), serangan siber dapat membuka katup, menaikkan tekanan, atau menonaktifkan alarm
- **Serangan siber pada sistem kendali = ancaman langsung terhadap nyawa & lingkungan**

<!-- Hubungkan dengan pertemuan 13–14 (IIoT & AI/CCTV): makin terhubung sistem K3, makin luas permukaan serangannya. -->

---

# IT vs OT: Prioritas yang Berbeda

| Aspek | IT (Kantor / EHS) | OT (Pabrik / Kendali) |
| --- | --- | --- |
| Prioritas utama | **C-I-A** (Kerahasiaan dulu) | **Safety & A-I-C** (Ketersediaan) |
| Dampak gangguan | Kebocoran data, finansial | Cedera, ledakan, pencemaran |
| Usia perangkat | 3–5 tahun, rutin di-patch | 10–25 tahun, sulit dimatikan |
| Fokus utama | Data & pengguna | Proses fisik *real-time* |

<!-- Tanyakan: kenapa di pabrik kita tidak boleh langsung reboot PLC atau pasang patch Windows sembarangan? -->

---

# Istilah Sistem Kendali & Keselamatan

| Singkatan | Kepanjangan | Fungsi |
| --- | --- | --- |
| **PLC / DCS** | *Programmable Logic Controller* / *Distributed Control System* | Mengendalikan peralatan & proses fisik (pompa, katup, suhu) |
| **SCADA** | *Supervisory Control and Data Acquisition* | Pengawasan terpusat, pengumpulan data *real-time*, histori & alarm |
| **HMI** | *Human-Machine Interface* | Layar antarmuka operator untuk memantau & memberi perintah |
| **SIS** | *Safety Instrumented System* | Proteksi independen untuk *emergency shutdown* saat kondisi bahaya |

<!-- Tekankan: BPCS (PLC/DCS) menjaga proses normal; SIS hanya bekerja saat kondisi melewati batas aman. -->

---

```svg
<svg viewBox="0 0 900 470">
  <text x="450" y="28" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--accent)">Arsitektur Purdue Model: Pemisahan IT, OT &amp; SIS</text>

  <!-- IT Zone -->
  <rect x="40" y="50" width="820" height="72" rx="8" fill="none" stroke="var(--cyan)" stroke-width="2"/>
  <text x="60" y="76" font-size="15" font-weight="bold" fill="var(--cyan)">LEVEL 4–5 · ENTERPRISE IT</text>
  <text x="60" y="102" font-size="14" fill="var(--foreground)">ERP · Email · Portal EHS · Cloud Dashboard · Akses Internet</text>

  <!-- Industrial DMZ -->
  <rect x="40" y="138" width="820" height="58" rx="8" fill="none" stroke="var(--yellow)" stroke-width="2.5" stroke-dasharray="8 5"/>
  <text x="450" y="164" text-anchor="middle" font-size="16" font-weight="bold" fill="var(--yellow)">LEVEL 3.5 · INDUSTRIAL DMZ (FIREWALL / DATA DIODE / JUMP HOST)</text>
  <text x="450" y="185" text-anchor="middle" font-size="13" fill="var(--foreground)">Tidak ada koneksi langsung antara Internet / IT dengan jaringan kendali</text>

  <!-- Level 3 & 2 -->
  <rect x="40" y="212" width="540" height="66" rx="8" fill="none" stroke="var(--accent)" stroke-width="2"/>
  <text x="60" y="238" font-size="15" font-weight="bold" fill="var(--accent)">LEVEL 2–3 · OPERASI &amp; PENGAWASAN (OT)</text>
  <text x="60" y="262" font-size="14" fill="var(--foreground)">SCADA · HMI · Historian · Engineering WS</text>

  <!-- Level 1 BPCS -->
  <rect x="40" y="294" width="540" height="66" rx="8" fill="none" stroke="var(--green)" stroke-width="2"/>
  <text x="60" y="320" font-size="15" font-weight="bold" fill="var(--green)">LEVEL 1 · KENDALI PROSES (BPCS)</text>
  <text x="60" y="344" font-size="14" fill="var(--foreground)">PLC · DCS · RTU (pengaturan tekanan, aliran, suhu normal)</text>

  <!-- Independent SIS Box -->
  <rect x="610" y="212" width="250" height="148" rx="8" fill="none" stroke="var(--red)" stroke-width="3"/>
  <text x="735" y="246" text-anchor="middle" font-size="17" font-weight="bold" fill="var(--red)">SIS (TERPISAH)</text>
  <text x="735" y="274" text-anchor="middle" font-size="14" fill="var(--foreground)">Safety PLC Independen</text>
  <text x="735" y="298" text-anchor="middle" font-size="14" fill="var(--foreground)">Emergency Shutdown</text>
  <text x="735" y="322" text-anchor="middle" font-size="14" fill="var(--foreground)">Fire &amp; Gas Interlock</text>
  <text x="735" y="346" text-anchor="middle" font-size="13" fill="var(--yellow)">Isolasi fisik / key-switch</text>

  <!-- Level 0 -->
  <rect x="40" y="378" width="820" height="68" rx="8" fill="none" stroke="var(--magenta)" stroke-width="2"/>
  <text x="60" y="404" font-size="15" font-weight="bold" fill="var(--magenta)">LEVEL 0 · PROSES FISIK &amp; LAPANGAN</text>
  <text x="60" y="428" font-size="14" fill="var(--foreground)">Sensor Gas (H2S/LEL) · Transmitter Tekanan · Katup Darurat (ESD Valve) · Pompa</text>

  <!-- Connecting lines -->
  <line x1="310" y1="122" x2="310" y2="138" stroke="var(--yellow)" stroke-width="2"/>
  <line x1="310" y1="196" x2="310" y2="212" stroke="var(--yellow)" stroke-width="2"/>
  <line x1="310" y1="278" x2="310" y2="294" stroke="var(--accent)" stroke-width="2"/>
  <line x1="310" y1="360" x2="310" y2="378" stroke="var(--green)" stroke-width="2"/>
  <line x1="735" y1="360" x2="735" y2="378" stroke="var(--red)" stroke-width="3"/>
</svg>
```

<!-- Jelaskan mengapa SIS ditempatkan terpisah di sisi kanan: jika BPCS/SCADA diretas, SIS tetap mampu mematikan proses dengan aman. -->

---

# Insiden Nyata Serangan Siber Industri

| Tahun | Insiden | Dampak Keselamatan |
| --- | --- | --- |
| 2010 | **Stuxnet** | Merusak PLC sentrifugal sambil memalsukan layar HMI |
| 2017 | **TRITON / Trisis** | Menarget langsung **SIS** pabrik petrokimia |
| 2021 | **Oldsmar Water** | Akses remote dipakai menaikkan NaOH air 100× |

<!-- TRITON sangat relevan bagi Teknik Keselamatan: penyerang sengaja menyasar lapisan proteksi terakhir (Triconex SIS) yang seharusnya mencegah ledakan. -->

---

# Celah Ancaman pada SCADA & SIS

- Jaringan datar (*flat network*): IT dan OT terhubung tanpa sekat
- Akses *remote* vendor/operator tanpa **MFA** atau kata sandi default
- USB / laptop pemeliharaan terinfeksi masuk ruang kontrol
- *Ransomware* melumpuhkan HMI dan visibilitas alarm
- Perubahan *setpoint* atau penonaktifan *interlock* SIS tanpa otorisasi

---

# Standar ISA/IEC 62443

Standar internasional keamanan siber untuk **IACS** (*Industrial Automation & Control Systems*)

- **Zones** — mengelompokkan aset dengan tingkat risiko & kebutuhan keamanan setara
- **Conduits** — jalur komunikasi terkontrol yang menghubungkan antar-zona
- **Defense-in-Depth** — pertahanan berlapis (fisik, jaringan, perangkat, prosedur)

<!-- ISA/IEC 62443 juga mendefinisikan Security Level (SL 1–SL 4), dari kesalahan tak sengaja hingga penyerang tingkat lanjut dengan sumber daya tinggi. -->

---

```svg
<svg viewBox="0 0 960 400">
  <text x="480" y="34" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--accent)">ISA/IEC 62443 · Zones, Conduits &amp; Defense-in-Depth</text>

  <!-- Zone 1: Enterprise -->
  <rect x="30" y="95" width="190" height="205" rx="10" fill="none" stroke="var(--cyan)" stroke-width="2.5"/>
  <text x="125" y="130" text-anchor="middle" font-size="16" font-weight="bold" fill="var(--cyan)">ZONE IT</text>
  <text x="125" y="166" text-anchor="middle" font-size="14" fill="var(--foreground)">Kantor &amp; EHS</text>
  <text x="125" y="193" text-anchor="middle" font-size="14" fill="var(--foreground)">Dashboard K3</text>
  <text x="125" y="220" text-anchor="middle" font-size="14" fill="var(--foreground)">Akses Internet</text>
  <text x="125" y="270" text-anchor="middle" font-size="13" fill="var(--yellow)">SL-1 / SL-2</text>

  <!-- Conduit 1 -->
  <line x1="220" y1="197" x2="350" y2="197" stroke="var(--yellow)" stroke-width="4"/>
  <rect x="245" y="150" width="80" height="32" rx="6" fill="var(--yellow)"/>
  <text x="285" y="171" text-anchor="middle" font-size="13" font-weight="bold" fill="var(--background)">DMZ</text>
  <text x="285" y="223" text-anchor="middle" font-size="12" font-weight="bold" fill="var(--yellow)">Conduit 1</text>
  <text x="285" y="242" text-anchor="middle" font-size="11" fill="var(--foreground)">Firewall + MFA</text>

  <!-- Zone 2: Control -->
  <rect x="350" y="95" width="230" height="205" rx="10" fill="none" stroke="var(--green)" stroke-width="2.5"/>
  <text x="465" y="130" text-anchor="middle" font-size="16" font-weight="bold" fill="var(--green)">ZONE KENDALI (OT)</text>
  <text x="465" y="166" text-anchor="middle" font-size="14" fill="var(--foreground)">SCADA &amp; HMI</text>
  <text x="465" y="193" text-anchor="middle" font-size="14" fill="var(--foreground)">PLC / DCS Proses</text>
  <text x="465" y="220" text-anchor="middle" font-size="14" fill="var(--foreground)">Alarm &amp; Historian</text>
  <text x="465" y="270" text-anchor="middle" font-size="13" fill="var(--yellow)">SL-3</text>

  <!-- Conduit 2 -->
  <line x1="580" y1="197" x2="710" y2="197" stroke="var(--red)" stroke-width="4" stroke-dasharray="7 5"/>
  <rect x="598" y="150" width="94" height="32" rx="6" fill="var(--red)"/>
  <text x="645" y="171" text-anchor="middle" font-size="12" font-weight="bold" fill="var(--background)">READ-ONLY</text>
  <text x="645" y="223" text-anchor="middle" font-size="12" font-weight="bold" fill="var(--red)">Conduit 2</text>
  <text x="645" y="242" text-anchor="middle" font-size="11" fill="var(--foreground)">Data Diode 1-Arah</text>

  <!-- Zone 3: Safety -->
  <rect x="710" y="95" width="220" height="205" rx="10" fill="none" stroke="var(--red)" stroke-width="3"/>
  <text x="820" y="130" text-anchor="middle" font-size="16" font-weight="bold" fill="var(--red)">ZONE SAFETY (SIS)</text>
  <text x="820" y="166" text-anchor="middle" font-size="14" fill="var(--foreground)">Safety PLC (ESD)</text>
  <text x="820" y="193" text-anchor="middle" font-size="14" fill="var(--foreground)">Katup &amp; Trip Fisik</text>
  <text x="820" y="220" text-anchor="middle" font-size="14" fill="var(--foreground)">Key-Switch di RUN</text>
  <text x="820" y="270" text-anchor="middle" font-size="13" fill="var(--yellow)">SL-4 (Isolasi Ketat)</text>

  <!-- Footer bar -->
  <rect x="30" y="330" width="900" height="44" rx="8" fill="none" stroke="var(--magenta)" stroke-width="1.5"/>
  <text x="480" y="357" text-anchor="middle" font-size="13" fill="var(--foreground)">Defense-in-Depth: Fisik · Segmentasi Jaringan · Kontrol Akses · Monitoring · Tanggap Darurat</text>
</svg>
```

<!-- Tekankan: aliran data dari SIS ke SCADA idealnya satu arah (read-only) agar gangguan SCADA tidak dapat memprogram ulang SIS. -->

---

# Proteksi Praktis SCADA & SIS

- **Isolasi SIS** secara fisik & logis dari jaringan proses (BPCS)
- **Segmentasi & DMZ** — hentikan koneksi langsung internet ↔ PLC
- **Kontrol akses** — *least privilege*, akun unik, MFA untuk akses remote
- **Kunci fisik (*key-switch*)** PLC/SIS dikunci di posisi **RUN**
- **Prosedur USB & vendor** — scan malware + pendampingan + izin kerja
- **Backup teruji** — cadangan program PLC & rencana pemulihan insiden siber

---

# Integritas Log & Audit Trail K3

Data insiden, inspeksi, dan e-PTW bukan sekadar arsip biasa

- Dasar investigasi akar penyebab kecelakaan (*root cause*)
- Bukti kepatuhan audit **SMK3 (PP 50/2012)** & **ISO 45001**
- Alat bukti hukum bila terjadi kecelakaan fatal atau sengketa klaim

**Log yang bisa diubah diam-diam = kehilangan keabsahan hukum**

<!-- Tanyakan ke kelas: apa jadinya jika data near-miss atau izin kerja panas bisa diedit mundur setelah terjadi kebakaran? -->

---

# Prinsip Integritas Data (ALCOA+)

| Prinsip | Implementasi pada Sistem K3 |
| --- | --- |
| **Attributable** | Akun pengguna unik (tanpa *shared login*) |
| **Contemporaneous** | *Timestamp* otomatis tersinkronisasi (NTP) |
| **Original** | Rekam data asli & lampiran foto/bukti awal |
| **Accurate** | Koreksi dibuat sebagai entri baru, bukan menimpa |
| **Enduring** | Log tak dapat dihapus (*immutable / append-only*) |

---

```svg
<svg viewBox="0 0 900 340">
  <text x="450" y="32" text-anchor="middle" font-size="22" font-weight="bold" fill="var(--accent)">Alur Audit Trail Log Insiden K3 yang Sah</text>

  <!-- Step 1 -->
  <rect x="30" y="105" width="180" height="125" rx="8" fill="none" stroke="var(--cyan)" stroke-width="2"/>
  <text x="120" y="138" text-anchor="middle" font-size="15" font-weight="bold" fill="var(--cyan)">1. Pelaporan</text>
  <text x="120" y="168" text-anchor="middle" font-size="13" fill="var(--foreground)">User ID unik</text>
  <text x="120" y="190" text-anchor="middle" font-size="13" fill="var(--foreground)">Waktu NTP otomatis</text>
  <text x="120" y="212" text-anchor="middle" font-size="13" fill="var(--foreground)">Foto &amp; lokasi</text>

  <line x1="210" y1="168" x2="255" y2="168" stroke="var(--foreground)" stroke-width="2.5"/>
  <polygon points="255,162 267,168 255,174" fill="var(--foreground)"/>

  <!-- Step 2 -->
  <rect x="268" y="105" width="180" height="125" rx="8" fill="none" stroke="var(--green)" stroke-width="2"/>
  <text x="358" y="138" text-anchor="middle" font-size="15" font-weight="bold" fill="var(--green)">2. Penyimpanan</text>
  <text x="358" y="168" text-anchor="middle" font-size="13" fill="var(--foreground)">Append-only / WORM</text>
  <text x="358" y="190" text-anchor="middle" font-size="13" fill="var(--foreground)">Hash integritas</text>
  <text x="358" y="212" text-anchor="middle" font-size="13" fill="var(--foreground)">Enkripsi &amp; backup</text>

  <line x1="448" y1="168" x2="493" y2="168" stroke="var(--foreground)" stroke-width="2.5"/>
  <polygon points="493,162 505,168 493,174" fill="var(--foreground)"/>

  <!-- Step 3 -->
  <rect x="506" y="105" width="180" height="125" rx="8" fill="none" stroke="var(--yellow)" stroke-width="2"/>
  <text x="596" y="138" text-anchor="middle" font-size="15" font-weight="bold" fill="var(--yellow)">3. Koreksi Sah</text>
  <text x="596" y="168" text-anchor="middle" font-size="13" fill="var(--foreground)">Revisi v1 → v2</text>
  <text x="596" y="190" text-anchor="middle" font-size="13" fill="var(--foreground)">Alasan perubahan</text>
  <text x="596" y="212" text-anchor="middle" font-size="13" fill="var(--foreground)">Riwayat lama utuh</text>

  <line x1="686" y1="168" x2="731" y2="168" stroke="var(--foreground)" stroke-width="2.5"/>
  <polygon points="731,162 743,168 731,174" fill="var(--foreground)"/>

  <!-- Step 4 -->
  <rect x="744" y="105" width="130" height="125" rx="8" fill="none" stroke="var(--magenta)" stroke-width="2"/>
  <text x="809" y="138" text-anchor="middle" font-size="15" font-weight="bold" fill="var(--magenta)">4. Audit</text>
  <text x="809" y="168" text-anchor="middle" font-size="13" fill="var(--foreground)">SMK3 / ISO</text>
  <text x="809" y="190" text-anchor="middle" font-size="13" fill="var(--foreground)">Investigasi</text>
  <text x="809" y="212" text-anchor="middle" font-size="13" fill="var(--foreground)">Bukti sah</text>

  <!-- Warning note -->
  <rect x="30" y="265" width="844" height="44" rx="8" fill="none" stroke="var(--red)" stroke-width="1.5"/>
  <text x="452" y="292" text-anchor="middle" font-size="14" fill="var(--red)">Hindari: file Excel tanpa proteksi, akun admin bersama, atau fitur hapus permanen tanpa jejak</text>
</svg>
```

<!-- Jelaskan WORM = Write Once Read Many; bahkan administrator IT tidak boleh bisa menghapus jejak audit tanpa tercatat. -->

---

# Etika Data Medis & Pemantauan Pekerja

Data K3 banyak mengandung informasi sangat sensitif:

- Hasil *Medical Check-Up* (MCU), diagnosis penyakit akibat kerja, riwayat cedera
- Data biometrik *smart wearable* (detak jantung, kelelahan, lokasi pekerja)
- Rekaman CCTV berbasis AI untuk pengawasan APD & perilaku kerja

**Risiko etis**: diskriminasi kerja, stigma medis, dan pengawasan berlebihan (*surveillance creep*)

---

# Prinsip Etika Pengelolaan Data K3

- **Transparansi**: pekerja tahu data apa yang dikumpulkan dan tujuannya
- **Minimasi data**: kumpulkan hanya data yang benar-benar diperlukan bagi K3
- **Pemisahan data medis**: diagnosis klinis hanya dipegang tenaga medis
- **Anonimisasi**: hapus identitas pribadi sebelum ditampilkan di dashboard manajemen

<!-- Ingat kembali Pertemuan 7 & 14: dashboard KPI dan analitik AI cukup memakai data agregat/anonim, bukan mempermalukan nama pekerja di layar publik. -->

---

# Regulasi Privasi: UU No. 27 Tahun 2022 (UU PDP)

- Data kesehatan & biometrik = **Data Pribadi Bersifat Spesifik**
- Dasar hukum pemrosesan: kewajiban regulasi K3 (UU 1/1970, PP 50/2012) & persetujuan sah
- Wajib batas tujuan (*purpose limitation*), enkripsi, dan batas masa simpan (*retensi*)
- Kebocoran data wajib dinotifikasi maksimal **3 × 24 jam** ke subjek data & lembaga pengawas

<!-- Pelanggaran privasi data pribadi dapat dikenai sanksi administratif (denda hingga 2% pendapatan tahunan) maupun sanksi pidana sesuai UU PDP. -->

---

# Matriks Hak Akses Data K3

| Peran | Boleh Diakses | Dibatasi / Dilarang |
| --- | --- | --- |
| **Dokter / Paramedis** | Rekam MCU lengkap & diagnosis | Terikat kerahasiaan medis |
| **Ahli K3 / HSE** | Log insiden, status *fit-to-work*, data anonim | Diagnosis medis rinci |
| **Supervisor / HR** | Status kelayakan (*fit / restricted / unfit*) | Hasil lab & riwayat penyakit |
| **Manajemen** | KPI agregat (LTIFR, SR, tren) | Identitas & catatan medis individu |

---

# Diskusi Kasus Kelas (40')

**Skenario — PT Kimia Nusantara:**
1. Jaringan SCADA proses dihubungkan ke Wi-Fi kantor agar supervisor bisa memantau dari ponsel pribadi.
2. Vendor PLC masuk lewat akun `admin` bersama tanpa MFA.
3. Log insiden K3 dan hasil MCU pekerja disimpan dalam satu file Excel di folder bersama tanpa kata sandi.

**Tugas diskusi kelompok (3–4 orang):**
- Identifikasi celah **OT Security** & dampak keselamatan prosesnya
- Identifikasi pelanggaran **audit trail** & **UU PDP**
- Susun **3 langkah perbaikan prioritas** (teknis + tata kelola)

<!-- Beri 25 menit diskusi kelompok, lalu 15 menit presentasi singkat 2–3 kelompok dan umpan balik dosen. -->

---

# Tugas 4 (Bobot 5%)

**Audit Mini Keamanan Siber OT & Privasi Data K3**

- Kelompok 2–3 mahasiswa · laporan 3–4 halaman (PDF)
- Pilih satu sektor industri (kimia, migas, manufaktur, atau rumah sakit)
- Isi wajib:
  1. Pemetaan zona & ancaman SCADA/SIS mengacu **ISA/IEC 62443**
  2. Rancangan kontrol integritas **audit trail** log insiden K3
  3. Matriks hak akses & kepatuhan **UU PDP** untuk data medis pekerja
- Unggah ke LMS sebelum **UAS Minggu 16**

---

# Rubrik Penilaian Tugas 4

| Komponen | Bobot | Fokus Penilaian |
| --- | --- | --- |
| Keamanan OT (SCADA/SIS) | 40% | Pemetaan zona/conduit ISA/IEC 62443 & proteksi SIS |
| Integritas *Audit Trail* K3 | 30% | Kontrol ALCOA+, RBAC, pencegahan manipulasi log |
| Etika & Kepatuhan UU PDP | 30% | Klasifikasi data spesifik, matriks akses, respons insiden |

---

# Rangkuman

- **OT Security = Safety** — melindungi SCADA & SIS berarti melindungi nyawa manusia
- **ISA/IEC 62443** — pisahkan IT, OT, dan SIS melalui *zones*, *conduits*, dan *defense-in-depth*
- **Audit trail utuh** menjaga keabsahan investigasi kecelakaan & audit SMK3
- **UU PDP** melindungi data medis pekerja sebagai data pribadi spesifik

**Minggu 16: UAS (30%)** — evaluasi komprehensif materi Minggu 9–15
