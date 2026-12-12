"""Generator contoh Executive Safety Dashboard K3 - Pertemuan 7 (TTN60303).

Jalankan:  uv run --with openpyxl python build_dashboard_p7.py [output.xlsx]
"""
import random
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.properties import CalcProperties
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "Dashboard_K3_Pertemuan_7.xlsx"
random.seed(7)

BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
DEPT = ["Produksi", "Gudang", "Maintenance", "Utilitas", "Laboratorium"]
DEPT_W = [35, 20, 22, 13, 10]
SHIFT = ["Pagi", "Siang", "Malam"]
JENIS = ["Near Miss", "First Aid", "Medical Treatment", "LTI", "Property Damage"]
JENIS_W = [45, 25, 12, 6, 12]
PENYEBAB = ["Tidak memakai APD", "Prosedur tidak diikuti", "Kondisi lantai licin", "Peralatan rusak",
            "Kurang pelatihan", "Housekeeping buruk", "Kelelahan", "Paparan bahan kimia"]
HEADCOUNT = {"Produksi": 220, "Gudang": 90, "Maintenance": 70, "Utilitas": 40, "Laboratorium": 30}

NAVY, WHITE = "1F3864", "FFFFFF"
GREEN, YELLOW, ORANGE, RED = "70AD47", "FFD966", "F4B183", "C00000"
thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)


def fill(c):
    return PatternFill("solid", start_color=c, end_color=c)


def header(ws, row, values, col=1):
    for i, v in enumerate(values):
        c = ws.cell(row=row, column=col + i, value=v)
        c.font = Font(bold=True, color=WHITE)
        c.fill = fill(NAVY)
        c.alignment = CENTER
        c.border = BOX


def zone(score):
    if score <= 4:
        return "Rendah", GREEN
    if score <= 9:
        return "Sedang", YELLOW
    if score <= 16:
        return "Tinggi", ORANGE
    return "Ekstrem", RED


wb = Workbook()
wb.calculation = CalcProperties(fullCalcOnLoad=True)

# ---------------------------------------------------------------- Data_Insiden
ws = wb.active
ws.title = "Data_Insiden"
cols = ["ID", "Tanggal", "Bulan", "Departemen", "Shift", "Jenis Insiden", "Penyebab", "Hari Hilang"]
header(ws, 1, cols)
rows = []
start = date(2026, 1, 1)
for i in range(180):
    d = start + timedelta(days=random.randint(0, 364))
    jenis = random.choices(JENIS, JENIS_W)[0]
    hari = random.randint(2, 21) if jenis == "LTI" else 0
    rows.append([d, BULAN[d.month - 1], random.choices(DEPT, DEPT_W)[0], random.choice(SHIFT), jenis,
                 random.choice(PENYEBAB), hari])
rows.sort(key=lambda r: r[0])
for i, r in enumerate(rows, start=2):
    ws.cell(row=i, column=1, value=f"INS-{i - 1:04d}")
    ws.cell(row=i, column=2, value=r[0]).number_format = "DD-MM-YYYY"
    for j, v in enumerate(r[1:], start=3):
        ws.cell(row=i, column=j, value=v)
N_LAST = len(rows) + 1
t = Table(displayName="tblInsiden", ref=f"A1:H{N_LAST}")
t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
ws.add_table(t)
for col, w in zip("ABCDEFGH", [11, 12, 8, 15, 8, 19, 24, 12]):
    ws.column_dimensions[col].width = w
ws.freeze_panes = "A2"
R = lambda c: f"Data_Insiden!${c}$2:${c}${N_LAST}"  # noqa: E731

# ---------------------------------------------------------------- Register_Risiko
wr = wb.create_sheet("Register_Risiko")
header(wr, 1, ["No", "Aktivitas", "Bahaya", "Likelihood (1-5)", "Severity (1-5)", "Skor Risiko",
               "Kategori", "Pengendalian"])
risks = [
    ("Pengoperasian mesin press", "Tangan terjepit", 3, 5, "Interlock & two-hand control"),
    ("Pengangkatan manual karung", "Cedera punggung", 4, 3, "Alat bantu angkat, pelatihan ergonomi"),
    ("Pengelasan", "Luka bakar & asap las", 3, 4, "Ventilasi lokal, APD las"),
    ("Kerja di ketinggian", "Jatuh dari ketinggian", 2, 5, "Full body harness, izin kerja"),
    ("Forklift di gudang", "Tertabrak forklift", 3, 4, "Jalur pejalan kaki, rambu"),
    ("Penyimpanan B3", "Kebakaran", 2, 5, "Segregasi, APAR, SDS"),
    ("Pencampuran bahan kimia", "Paparan uap toksik", 3, 4, "Lemari asam, respirator"),
    ("Pekerjaan listrik panel", "Sengatan listrik", 2, 5, "LOTO, petugas K3 listrik"),
    ("Pembersihan lantai produksi", "Terpeleset", 4, 2, "Rambu basah, sepatu anti-slip"),
    ("Operasi boiler", "Ledakan bejana tekan", 1, 5, "Inspeksi berkala, safety valve"),
    ("Kebisingan area kompresor", "Gangguan pendengaran", 4, 3, "Earmuff, rotasi kerja"),
    ("Pemotongan dengan gerinda", "Serpihan mengenai mata", 3, 3, "Pelindung mata, guard"),
    ("Ruang terbatas (tangki)", "Kekurangan oksigen", 2, 5, "Gas test, izin ruang terbatas"),
    ("Penanganan sampel lab", "Infeksi/tertusuk jarum", 2, 3, "Sharps container, sarung tangan"),
    ("Kerja shift malam", "Kelelahan", 4, 2, "Pengaturan jam kerja, istirahat"),
    ("Penumpukan palet", "Tertimpa barang", 3, 3, "Batas tinggi tumpukan"),
    ("Penggunaan tangga portabel", "Jatuh", 3, 2, "Inspeksi tangga, 3 titik tumpu"),
    ("Pengisian solar genset", "Tumpahan & kebakaran", 2, 4, "Spill kit, larangan merokok"),
    ("Pekerjaan kantor", "Gangguan muskuloskeletal", 3, 1, "Kursi ergonomis"),
    ("Pemeliharaan conveyor", "Tertarik bagian berputar", 2, 4, "LOTO, machine guarding"),
    ("Bongkar muat truk", "Tertabrak kendaraan", 3, 4, "Pengatur lalu lintas, wheel chock"),
    ("Pemakaian pisau cutter", "Luka sayat", 4, 1, "Sarung tangan anti-potong"),
    ("Pengujian tekanan pipa", "Pecahan pipa", 1, 4, "Barikade area uji"),
    ("Kerja panas di area B3", "Kebakaran/ledakan", 4, 5, "Hot work permit, fire watch"),
    ("Penyimpanan tabung gas", "Tabung roboh/bocor", 5, 4, "Rantai pengaman, deteksi gas"),
]
for i, (akt, bhy, l, s, pg) in enumerate(risks, start=2):
    vals = [i - 1, akt, bhy, l, s, f"=D{i}*E{i}",
            f'=IF(F{i}<=4,"Rendah",IF(F{i}<=9,"Sedang",IF(F{i}<=16,"Tinggi","Ekstrem")))', pg]
    for j, v in enumerate(vals, start=1):
        c = wr.cell(row=i, column=j, value=v)
        c.border = BOX
        if j in (1, 4, 5, 6, 7):
            c.alignment = CENTER
R_LAST = len(risks) + 1
t = Table(displayName="tblRisiko", ref=f"A1:H{R_LAST}")
t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=False)
wr.add_table(t)
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", showErrorMessage=True,
                    errorTitle="Nilai tidak valid", error="Isi angka 1 sampai 5")
wr.add_data_validation(dv)
dv.add(f"D2:E{R_LAST}")
for text, color in [("Rendah", GREEN), ("Sedang", YELLOW), ("Tinggi", ORANGE), ("Ekstrem", RED)]:
    wr.conditional_formatting.add(f"G2:G{R_LAST}", CellIsRule(operator="equal", formula=[f'"{text}"'],
                                                              fill=fill(color), font=Font(bold=True)))
for col, w in zip("ABCDEFGH", [5, 30, 26, 15, 14, 11, 11, 34]):
    wr.column_dimensions[col].width = w
wr.freeze_panes = "A2"

# ---------------------------------------------------------------- Jam_Kerja
wj = wb.create_sheet("Jam_Kerja")
header(wj, 1, ["Bulan"] + DEPT + ["Total"])
for m, b in enumerate(BULAN, start=2):
    wj.cell(row=m, column=1, value=b).border = BOX
    for j, d in enumerate(DEPT, start=2):
        jam = HEADCOUNT[d] * 8 * random.randint(20, 23)
        c = wj.cell(row=m, column=j, value=jam)
        c.number_format = "#,##0"
        c.border = BOX
    c = wj.cell(row=m, column=7, value=f"=SUM(B{m}:F{m})")
    c.number_format = "#,##0"
    c.font = Font(bold=True)
    c.border = BOX
wj.cell(row=15, column=1, value="Total").font = Font(bold=True)
for j in range(2, 8):
    col = get_column_letter(j)
    c = wj.cell(row=15, column=j, value=f"=SUM({col}2:{col}13)")
    c.number_format = "#,##0"
    c.font = Font(bold=True)
wj.cell(row=17, column=1, value="Jam kerja = jumlah pekerja x 8 jam x hari kerja (data dummy).").font = Font(italic=True)
for j in range(1, 8):
    wj.column_dimensions[get_column_letter(j)].width = 14

# ---------------------------------------------------------------- Lists (hidden helper)
wl = wb.create_sheet("Daftar")
wl["A1"] = "Departemen"
for i, d in enumerate(["Semua"] + DEPT, start=2):
    wl.cell(row=i, column=1, value=d)
wl.sheet_state = "hidden"

# ---------------------------------------------------------------- Dashboard
wd = wb.create_sheet("Dashboard", 0)
wb.active = 0
wd.sheet_view.showGridLines = False
for j, w in enumerate([2, 14, 12, 12, 12, 12, 12, 3, 14, 9, 9, 9, 9, 9, 3, 16, 10], start=1):
    wd.column_dimensions[get_column_letter(j)].width = w

wd.merge_cells("B1:Q1")
wd["B1"] = "EXECUTIVE SAFETY DASHBOARD - PT CONTOH INDUSTRI (2026)"
wd["B1"].font = Font(bold=True, size=18, color=WHITE)
wd["B1"].fill = fill(NAVY)
wd["B1"].alignment = CENTER
wd.row_dimensions[1].height = 32

wd["B3"] = "Filter Departemen:"
wd["B3"].font = Font(bold=True)
wd["C3"] = "Semua"
wd["C3"].fill = fill("FFF2CC")
wd["C3"].font = Font(bold=True, color=NAVY)
wd["C3"].border = BOX
wd.merge_cells("C3:D3")
dvd = DataValidation(type="list", formula1="=Daftar!$A$2:$A$7", allow_blank=False)
wd.add_data_validation(dvd)
dvd.add("C3")
wd["E3"] = "<- pilih dari dropdown, seluruh angka & grafik ikut berubah"
wd["E3"].font = Font(italic=True, color="7F7F7F")
# helper: kriteria COUNTIFS ("*" = semua teks)
wd["Q3"] = '=IF($C$3="Semua","*",$C$3)'
wd["Q3"].font = Font(color=WHITE)
CRIT = "$Q$3"
JAM_ALL = "SUMPRODUCT(((($C$3=\"Semua\")+(Jam_Kerja!$B$1:$F$1=$C$3))>0)*Jam_Kerja!$B$2:$F$13)"

# KPI cards: row 5 label, row 6 value
kpis = [
    ("Total Insiden", f"=COUNTIFS({R('D')},{CRIT})", "0"),
    ("Lost Time Injury", f"=COUNTIFS({R('D')},{CRIT},{R('F')},\"LTI\")", "0"),
    ("Near Miss", f"=COUNTIFS({R('D')},{CRIT},{R('F')},\"Near Miss\")", "0"),
    ("Hari Hilang", f"=SUMIFS({R('H')},{R('D')},{CRIT})", "0"),
    ("LTIFR", f"=IFERROR(C6*1000000/{JAM_ALL},0)", "0.00"),
    ("TRIR", f"=IFERROR((C6+COUNTIFS({R('D')},{CRIT},{R('F')},\"Medical Treatment\"))*1000000/{JAM_ALL},0)", "0.00"),
    ("Severity Rate", f"=IFERROR(E6*1000000/{JAM_ALL},0)", "0.0"),
]
card_cols = ["B", "C", "D", "E", "F", "G", "I"]
# B=Total, C=LTI, D=Near Miss, E=Hari Hilang, F=LTIFR, G=TRIR, I=Severity Rate
card_colors = [NAVY, RED, "2E75B6", "7030A0", "C55A11", "C55A11", "C55A11"]
for col, (label, formula, fmt), colr in zip(card_cols, kpis, card_colors):
    lab = wd[f"{col}5"]
    lab.value = label
    lab.font = Font(bold=True, color=WHITE, size=9)
    lab.fill = fill(colr)
    lab.alignment = CENTER
    val = wd[f"{col}6"]
    val.value = formula
    val.number_format = fmt
    val.font = Font(bold=True, size=20, color=colr)
    val.alignment = CENTER
    val.border = Border(left=thin, right=thin, bottom=Side(style="thick", color=colr))
wd.row_dimensions[5].height = 26
wd.row_dimensions[6].height = 38
wd["B7"] = "LTIFR, TRIR & Severity Rate dihitung per 1.000.000 jam kerja (TRIR = LTI + Medical Treatment)."
wd["B7"].font = Font(italic=True, size=8, color="7F7F7F")

# Tren bulanan (B9:F21)
header(wd, 9, ["Bulan", "Total", "Near Miss", "LTI", "Hari Hilang"], col=2)
for k, b in enumerate(BULAN):
    r = 10 + k
    vals = [b,
            f"=COUNTIFS({R('C')},B{r},{R('D')},{CRIT})",
            f"=COUNTIFS({R('C')},B{r},{R('D')},{CRIT},{R('F')},\"Near Miss\")",
            f"=COUNTIFS({R('C')},B{r},{R('D')},{CRIT},{R('F')},\"LTI\")",
            f"=SUMIFS({R('H')},{R('C')},B{r},{R('D')},{CRIT})"]
    for j, v in enumerate(vals):
        c = wd.cell(row=r, column=2 + j, value=v)
        c.border = BOX
        c.alignment = CENTER

# Per jenis insiden (I9:J14)
header(wd, 9, ["Jenis Insiden", "Jumlah"], col=9)
wd.merge_cells("J9:K9")
for k, j_name in enumerate(JENIS):
    r = 10 + k
    wd.cell(row=r, column=9, value=j_name).border = BOX
    c = wd.cell(row=r, column=10, value=f"=COUNTIFS({R('F')},I{r},{R('D')},{CRIT})")
    c.border = BOX
    c.alignment = CENTER

# Per departemen (P9:Q14) - tidak terpengaruh filter (perbandingan antar departemen)
header(wd, 9, ["Departemen", "Insiden"], col=16)
for k, d in enumerate(DEPT):
    r = 10 + k
    wd.cell(row=r, column=16, value=d).border = BOX
    c = wd.cell(row=r, column=17, value=f"=COUNTIFS({R('D')},P{r})")
    c.border = BOX
    c.alignment = CENTER
wd["P15"] = "(semua departemen)"
wd["P15"].font = Font(italic=True, size=8, color="7F7F7F")

# Heat map 5x5 (I17:N23)
wd.merge_cells("I17:N17")
wd["I17"] = "HEAT MAP MATRIKS RISIKO 5x5 (jumlah bahaya dari Register_Risiko)"
wd["I17"].font = Font(bold=True, color=WHITE)
wd["I17"].fill = fill(NAVY)
wd["I17"].alignment = CENTER
wd["I18"] = "Severity \\ Likelihood"
wd["I18"].font = Font(bold=True, size=8)
wd["I18"].alignment = CENTER
for l in range(1, 6):
    c = wd.cell(row=18, column=9 + l, value=l)
    c.font = Font(bold=True)
    c.alignment = CENTER
    c.border = BOX
for k, s in enumerate(range(5, 0, -1)):
    r = 19 + k
    c = wd.cell(row=r, column=9, value=s)
    c.font = Font(bold=True)
    c.alignment = CENTER
    c.border = BOX
    wd.row_dimensions[r].height = 30
    for l in range(1, 6):
        _, colr = zone(l * s)
        c = wd.cell(row=r, column=9 + l,
                    value=f"=COUNTIFS(Register_Risiko!$D$2:$D${R_LAST},{l},Register_Risiko!$E$2:$E${R_LAST},{s})")
        c.fill = fill(colr)
        c.alignment = CENTER
        c.border = Border(left=Side(style="medium", color=WHITE), right=Side(style="medium", color=WHITE),
                          top=Side(style="medium", color=WHITE), bottom=Side(style="medium", color=WHITE))
        c.font = Font(bold=True, size=14, color=WHITE if colr == RED else "000000")
        c.number_format = '0;-0;""'  # sembunyikan angka 0
for k, (txt, colr) in enumerate([("Rendah 1-4", GREEN), ("Sedang 5-9", YELLOW),
                                  ("Tinggi 10-16", ORANGE), ("Ekstrem 17-25", RED)]):
    c = wd.cell(row=25 + k, column=10, value=txt)
    c.fill = fill(colr)
    c.font = Font(bold=True, size=9, color=WHITE if colr == RED else "000000")
    wd.merge_cells(start_row=25 + k, start_column=10, end_row=25 + k, end_column=11)

# Charts
lc = LineChart()
lc.title = "Tren Insiden Bulanan"
lc.y_axis.title = "Jumlah"
lc.height, lc.width = 8, 13.5
lc.add_data(Reference(wd, min_col=3, max_col=5, min_row=9, max_row=21), titles_from_data=True)
lc.set_categories(Reference(wd, min_col=2, min_row=10, max_row=21))
wd.add_chart(lc, "B23")

bc = BarChart()
bc.type = "bar"
bc.title = "Insiden per Jenis"
bc.legend = None
bc.height, bc.width = 7.5, 12
bc.add_data(Reference(wd, min_col=10, min_row=9, max_row=14), titles_from_data=True)
bc.set_categories(Reference(wd, min_col=9, min_row=10, max_row=14))
wd.add_chart(bc, "P17")

bd = BarChart()
bd.title = "Insiden per Departemen"
bd.legend = None
bd.height, bd.width = 7.5, 12
bd.add_data(Reference(wd, min_col=17, min_row=9, max_row=14), titles_from_data=True)
bd.set_categories(Reference(wd, min_col=16, min_row=10, max_row=14))
wd.add_chart(bd, "P33")

# ---------------------------------------------------------------- Panduan_Praktikum
wp = wb.create_sheet("Panduan_Praktikum")
wp.column_dimensions["A"].width = 6
wp.column_dimensions["B"].width = 110
steps = [
    ("PANDUAN PRAKTIKUM PERTEMUAN 7 - Executive Safety Dashboard", None),
    ("Tujuan: membuat Pivot Table, Pivot Chart, Slicer & Timeline dari tblInsiden, lalu menyusunnya menjadi dashboard.", None),
    ("1", "Buka sheet Data_Insiden. Klik sel mana saja di tabel tblInsiden."),
    ("2", "Insert > PivotTable > New Worksheet. Beri nama sheet baru 'Pivot_Tren'."),
    ("3", "Rows: Bulan  |  Columns: Jenis Insiden  |  Values: Count of ID. Urutkan bulan Jan-Des (klik kanan > Sort > More Sort Options atau gunakan kolom Tanggal + Group by Months)."),
    ("4", "PivotTable Analyze > PivotChart > Line. Ini menjadi grafik tren insiden bulanan."),
    ("5", "Buat Pivot kedua (Pivot_Dept): Rows: Departemen | Values: Count of ID dan Sum of Hari Hilang. Tambahkan PivotChart Clustered Column."),
    ("6", "Klik salah satu pivot > PivotTable Analyze > Insert Slicer > centang Departemen, Jenis Insiden, Shift."),
    ("7", "Insert Timeline > Tanggal untuk menyaring periode (bulan/kuartal)."),
    ("8", "Klik kanan setiap slicer > Report Connections > centang SEMUA pivot agar satu slicer mengendalikan seluruh dashboard."),
    ("9", "Sheet Register_Risiko: ubah nilai Likelihood/Severity, amati Skor, Kategori, dan heat map di Dashboard ikut berubah."),
    ("10", "Pindahkan Pivot Chart + slicer ke sheet baru 'Dashboard_Saya'. Susun: KPI di atas, tren di kiri, heat map di kanan, slicer di samping."),
    ("11", "Hilangkan gridlines (View > Gridlines), samakan warna tema, beri judul dan sumber data."),
    ("OUTPUT", "Simpan sebagai NIM_Nama_Dashboard_K3.xlsx dan unggah ke LMS. Sertakan 3 insight singkat dari dashboard Anda."),
    ("RUMUS", "LTIFR = LTI x 1.000.000 / jam kerja;  TRIR = (LTI + Medical Treatment) x 1.000.000 / jam kerja;  Severity Rate = hari hilang x 1.000.000 / jam kerja."),
    ("ISTILAH", "LTI = Lost Time Injury (cedera yang menyebabkan hilang hari kerja);  LTIFR = Lost Time Injury Frequency Rate;  TRIR = Total Recordable Incident Rate (LTI + Medical Treatment)."),
    ("CATATAN", "Sheet Dashboard pada file ini dibuat dengan rumus (COUNTIFS/SUMIFS) + dropdown, sebagai pembanding dashboard berbasis Pivot + Slicer yang Anda buat."),
]
for i, (a, b) in enumerate(steps, start=1):
    if b is None:
        wp.merge_cells(start_row=i, start_column=1, end_row=i, end_column=2)
        c = wp.cell(row=i, column=1, value=a)
        c.font = Font(bold=True, size=14 if i == 1 else 11, color=WHITE if i == 1 else NAVY)
        if i == 1:
            c.fill = fill(NAVY)
        continue
    ca = wp.cell(row=i, column=1, value=a)
    ca.font = Font(bold=True, color=WHITE)
    ca.fill = fill("2E75B6")
    ca.alignment = CENTER
    cb = wp.cell(row=i, column=2, value=b)
    cb.alignment = Alignment(wrap_text=True, vertical="center")
    cb.border = BOX
    wp.row_dimensions[i].height = 32

wb.save(OUT)

# ---------------------------------------------------------------- ringkasan (cek silang)
cnt = Counter(r[4] for r in rows)
jam_total = sum(wj.cell(row=m, column=j).value for m in range(2, 14) for j in range(2, 7))
lti = cnt["LTI"]
mt = cnt["Medical Treatment"]
hari = sum(r[6] for r in rows)
print(f"Tersimpan: {OUT}")
print(f"Total insiden={len(rows)} LTI={lti} NearMiss={cnt['Near Miss']} HariHilang={hari} JamKerja={jam_total:,}")
print(f"LTIFR={lti * 1e6 / jam_total:.2f} TRIR={(lti + mt) * 1e6 / jam_total:.2f} SR={hari * 1e6 / jam_total:.1f}")
print("Heat map:", Counter((l, s) for _, _, l, s, _ in risks))
