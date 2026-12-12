"""Generator Kalkulator Kebutuhan Energi & Makronutrien - Pertemuan 7 (TTN60303 S1 Gizi).

Jalankan:  uv run --with openpyxl python build_kalkulator_p7.py [output.xlsx]
"""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.workbook.properties import CalcProperties
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "Kalkulator_Gizi_Pertemuan_7.xlsx"

GREEN_D, WHITE = "375623", "FFFFFF"
INPUT, OUTPUT, SOFT = "FFF2CC", "E2EFDA", "F2F2F2"
thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)


def fill(c):
    return PatternFill("solid", start_color=c, end_color=c)


def header(ws, row, values, col=1, color=GREEN_D):
    for i, v in enumerate(values):
        c = ws.cell(row=row, column=col + i, value=v)
        c.font = Font(bold=True, color=WHITE)
        c.fill = fill(color)
        c.alignment = CENTER
        c.border = BOX


def title(ws, ref, text, size=12):
    ws.merge_cells(ref)
    c = ws[ref.split(":")[0]]
    c.value = text
    c.font = Font(bold=True, size=size, color=WHITE)
    c.fill = fill(GREEN_D)
    c.alignment = CENTER


wb = Workbook()
wb.calculation = CalcProperties(fullCalcOnLoad=True)

# ================================================================ Referensi
wf = wb.create_sheet("Referensi")
wf.column_dimensions["A"].width = 38
for col in "BCDEF":
    wf.column_dimensions[col].width = 13
wf.column_dimensions["G"].width = 46

AKTIVITAS = [("Istirahat di tempat tidur (bed rest)", 1.2),
             ("Tidak terikat tempat tidur (ambulatory)", 1.3),
             ("Ringan (kerja kantor, olahraga 1-3x/mgg)", 1.375),
             ("Sedang (olahraga 3-5x/mgg)", 1.55),
             ("Berat (olahraga 6-7x/mgg)", 1.725),
             ("Sangat berat (atlet / kerja fisik berat)", 1.9)]
STRES = [("Tidak ada stres / sehat", 1.0),
         ("Operasi kecil / elektif", 1.1),
         ("Infeksi ringan - sedang", 1.2),
         ("Operasi besar", 1.2),
         ("Trauma / patah tulang multipel", 1.35),
         ("Sepsis / infeksi berat", 1.5),
         ("Luka bakar luas", 1.8)]
# nama, protein%, lemak%, KH%, penyesuaian kkal, catatan
DIET = [("Diet Normal (seimbang)", 15, 25, 60, 0, "Pedoman Gizi Seimbang"),
        ("Diabetes Melitus", 20, 25, 55, 0, "KH kompleks, serat tinggi, batasi gula sederhana"),
        ("Hipertensi (DASH)", 18, 27, 55, 0, "Natrium < 2.000 mg/hari, tinggi kalium"),
        ("Obesitas (penurunan BB)", 20, 25, 55, -500, "Defisit 500 kkal/hari, turun 0,5 kg/minggu"),
        ("Gizi kurang / TKTP", 20, 25, 55, 300, "Tinggi Kalori Tinggi Protein"),
        ("Penyakit Ginjal Kronik (pre-dialisis)", 10, 30, 60, 0, "Protein 0,6-0,8 g/kg BB, cek manual!")]

title(wf, "A1:G1", "TABEL REFERENSI (boleh diubah dosen/mahasiswa)")
wf["A3"] = "A. Faktor Aktivitas (FA)"
wf["A3"].font = Font(bold=True, color=GREEN_D)
header(wf, 4, ["Tingkat Aktivitas", "Faktor"])
for i, (n, v) in enumerate(AKTIVITAS, start=5):
    wf.cell(row=i, column=1, value=n).border = BOX
    wf.cell(row=i, column=2, value=v).border = BOX
FA_END = 4 + len(AKTIVITAS)

S0 = FA_END + 2
wf.cell(row=S0, column=1, value="B. Faktor Stres / Trauma (FS)").font = Font(bold=True, color=GREEN_D)
header(wf, S0 + 1, ["Kondisi Klinis", "Faktor"])
for i, (n, v) in enumerate(STRES, start=S0 + 2):
    wf.cell(row=i, column=1, value=n).border = BOX
    wf.cell(row=i, column=2, value=v).border = BOX
FS_START, FS_END = S0 + 2, S0 + 1 + len(STRES)

D0 = FS_END + 2
wf.cell(row=D0, column=1, value="C. Jenis Diet & Distribusi Makronutrien").font = Font(bold=True, color=GREEN_D)
header(wf, D0 + 1, ["Jenis Diet", "Protein %", "Lemak %", "KH %", "Koreksi kkal", "Total %", "Catatan"])
for i, d in enumerate(DIET, start=D0 + 2):
    for j, v in enumerate(d[:5], start=1):
        wf.cell(row=i, column=j, value=v).border = BOX
    c = wf.cell(row=i, column=6, value=f"=B{i}+C{i}+D{i}")
    c.border = BOX
    wf.cell(row=i, column=7, value=d[5]).border = BOX
DT_START, DT_END = D0 + 2, D0 + 1 + len(DIET)
wf.conditional_formatting.add(f"F{DT_START}:F{DT_END}",
                              CellIsRule(operator="notEqual", formula=["100"], fill=fill("F8CBAD")))

M0 = DT_END + 2
wf.cell(row=M0, column=1, value="D. Pembagian Waktu Makan (3x makan + 2x selingan)").font = Font(bold=True, color=GREEN_D)
header(wf, M0 + 1, ["Waktu Makan", "% Energi"])
MEALS = [("Makan Pagi", 0.20), ("Selingan Pagi", 0.10), ("Makan Siang", 0.30),
         ("Selingan Sore", 0.10), ("Makan Malam", 0.30)]
for i, (n, v) in enumerate(MEALS, start=M0 + 2):
    wf.cell(row=i, column=1, value=n).border = BOX
    c = wf.cell(row=i, column=2, value=v)
    c.number_format = "0%"
    c.border = BOX
ML_START, ML_END = M0 + 2, M0 + 1 + len(MEALS)
wf.cell(row=ML_END + 1, column=1, value="Total").font = Font(bold=True)
c = wf.cell(row=ML_END + 1, column=2, value=f"=SUM(B{ML_START}:B{ML_END})")
c.number_format = "0%"
c.font = Font(bold=True)

K0 = ML_END + 3
wf.cell(row=K0, column=1, value="E. Klasifikasi IMT (Kemenkes RI, dewasa)").font = Font(bold=True, color=GREEN_D)
header(wf, K0 + 1, ["Batas bawah IMT", "Status"])
IMT = [(0, "Kurus berat"), (17, "Kurus ringan"), (18.5, "Normal"), (25.1, "Gemuk (overweight)"), (27.1, "Obesitas")]
for i, (b, s) in enumerate(IMT, start=K0 + 2):
    wf.cell(row=i, column=1, value=b).border = BOX
    wf.cell(row=i, column=2, value=s).border = BOX
IMT_START, IMT_END = K0 + 2, K0 + 1 + len(IMT)
wf.cell(row=IMT_END + 1, column=1,
        value="Kurus berat <17,0 | Kurus ringan 17,0-18,4 | Normal 18,5-25,0 | Gemuk 25,1-27,0 | Obesitas >27,0").font = Font(italic=True, size=9)

FA_RNG = f"Referensi!$A$5:$B${FA_END}"
FS_RNG = f"Referensi!$A${FS_START}:$B${FS_END}"
DT_RNG = f"Referensi!$A${DT_START}:$E${DT_END}"
IMT_RNG = f"Referensi!$A${IMT_START}:$B${IMT_END}"

# ================================================================ Kalkulator
ws = wb.active
ws.title = "Kalkulator"
ws.sheet_view.showGridLines = False
for col, w in zip("ABCDEFGHIJ", [2, 30, 26, 4, 22, 14, 14, 14, 14, 3]):
    ws.column_dimensions[col].width = w
title(ws, "B1:I1", "KALKULATOR KEBUTUHAN ENERGI & MAKRONUTRIEN INDIVIDU", size=16)
ws.row_dimensions[1].height = 30
ws["B2"] = "Isi sel kuning. Sel hijau terhitung otomatis. Tabel faktor dapat diubah di sheet Referensi."
ws["B2"].font = Font(italic=True, color="7F7F7F")

# --- Input B4:C13
header(ws, 4, ["DATA PASIEN / KLIEN", "Input"], col=2)
inputs = [("Nama", "Tn. A"),
          ("Jenis Kelamin", "Laki-laki"),
          ("Umur (tahun)", 30),
          ("Berat Badan aktual (kg)", 70),
          ("Tinggi Badan (cm)", 170),
          ("Faktor Aktivitas", AKTIVITAS[2][0]),
          ("Faktor Stres", STRES[0][0]),
          ("Jenis Diet", DIET[0][0]),
          ("Rumus BMR yang dipakai", "Mifflin-St Jeor"),
          ("Dasar berat badan", "BB Aktual")]
for i, (lab, val) in enumerate(inputs, start=5):
    a = ws.cell(row=i, column=2, value=lab)
    a.border = BOX
    a.font = Font(bold=True)
    b = ws.cell(row=i, column=3, value=val)
    b.fill = fill(INPUT)
    b.border = BOX
    b.alignment = LEFT
# C5 nama, C6 JK, C7 umur, C8 BB, C9 TB, C10 FA, C11 FS, C12 diet, C13 rumus, C14 dasar BB


def dv_list(formula, cell):
    dv = DataValidation(type="list", formula1=formula, allow_blank=False)
    ws.add_data_validation(dv)
    dv.add(cell)


dv_list('"Laki-laki,Perempuan"', "C6")
dv_list(f"=Referensi!$A$5:$A${FA_END}", "C10")
dv_list(f"=Referensi!$A${FS_START}:$A${FS_END}", "C11")
dv_list(f"=Referensi!$A${DT_START}:$A${DT_END}", "C12")
dv_list('"Harris-Benedict,Mifflin-St Jeor"', "C13")
dv_list('"BB Aktual,BB Ideal"', "C14")
for cell, lo, hi in [("C7", 18, 100), ("C8", 20, 250), ("C9", 100, 220)]:
    dv = DataValidation(type="decimal", operator="between", formula1=str(lo), formula2=str(hi),
                        showErrorMessage=True, errorTitle="Di luar rentang", error=f"Isi antara {lo} dan {hi}")
    ws.add_data_validation(dv)
    dv.add(cell)

# --- Status gizi E4:F9
header(ws, 4, ["STATUS GIZI", "Hasil"], col=5)
status = [("IMT (kg/m²)", "=ROUND(C8/(C9/100)^2,1)", "0.0"),
          ("Status IMT", f"=VLOOKUP(F5,{IMT_RNG},2,TRUE)", "@"),
          ("BB Ideal - Broca (kg)",
           '=IF(OR(AND(C6="Laki-laki",C9<160),AND(C6="Perempuan",C9<150)),C9-100,(C9-100)*0.9)', "0.0"),
          ("% BB aktual thd BBI", "=C8/F7", "0%"),
          ("BB dipakai hitung (kg)", '=IF(C14="BB Ideal",F7,C8)', "0.0")]
for i, (lab, f, fmt) in enumerate(status, start=5):
    a = ws.cell(row=i, column=5, value=lab)
    a.border = BOX
    a.font = Font(bold=True)
    b = ws.cell(row=i, column=6, value=f)
    b.fill = fill(OUTPUT)
    b.border = BOX
    b.number_format = fmt
    b.alignment = CENTER
# F9 = BB dipakai

# --- Energi E11:F19
header(ws, 11, ["KEBUTUHAN ENERGI", "kkal/hari"], col=5)
energi = [("BMR Harris-Benedict",
           '=IF(C6="Laki-laki",66.47+13.75*F9+5.003*C9-6.755*C7,655.1+9.563*F9+1.85*C9-4.676*C7)', "#,##0"),
          ("BMR Mifflin-St Jeor",
           '=10*F9+6.25*C9-5*C7+IF(C6="Laki-laki",5,-161)', "#,##0"),
          ("Selisih HB vs Mifflin", "=F12-F13", "#,##0"),
          ("BMR dipakai", '=IF(C13="Harris-Benedict",F12,F13)', "#,##0"),
          ("Faktor Aktivitas", f"=VLOOKUP(C10,{FA_RNG},2,FALSE)", "0.000"),
          ("Faktor Stres", f"=VLOOKUP(C11,{FS_RNG},2,FALSE)", "0.00"),
          ("TEE = BMR x FA x FS", "=F15*F16*F17", "#,##0"),
          ("Koreksi diet (kkal)", f"=VLOOKUP(C12,{DT_RNG},5,FALSE)", "+#,##0;-#,##0;0"),
          ("TARGET ENERGI", "=ROUND(MAX(F18+F19,0),0)", "#,##0")]
for i, (lab, f, fmt) in enumerate(energi, start=12):
    a = ws.cell(row=i, column=5, value=lab)
    a.border = BOX
    a.font = Font(bold=True)
    b = ws.cell(row=i, column=6, value=f)
    b.fill = fill(OUTPUT)
    b.border = BOX
    b.number_format = fmt
    b.alignment = CENTER
for c in ("E20", "F20"):
    ws[c].font = Font(bold=True, size=14, color=WHITE)
    ws[c].fill = fill("C00000")
ws.row_dimensions[20].height = 26

# --- Makronutrien H4:I? -> use B22 table
header(ws, 22, ["MAKRONUTRIEN", "% Energi", "", "kkal", "gram", "g/kg BB", "kkal/gram"], col=2)
ws.merge_cells("C22:D22")
macros = [("Protein", 2, 4), ("Lemak", 3, 9), ("Karbohidrat", 4, 4)]
for k, (n, colidx, kpg) in enumerate(macros):
    r = 23 + k
    ws.cell(row=r, column=2, value=n).font = Font(bold=True)
    c = ws.cell(row=r, column=3, value=f"=VLOOKUP($C$12,{DT_RNG},{colidx},FALSE)/100")
    c.number_format = "0%"
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=4)
    ws.cell(row=r, column=5, value=f"=ROUND($F$20*C{r},0)").number_format = "#,##0"
    ws.cell(row=r, column=6, value=f"=ROUND(E{r}/H{r},1)").number_format = "0.0"
    ws.cell(row=r, column=7, value=f"=ROUND(F{r}/$F$9,2)").number_format = "0.00"
    ws.cell(row=r, column=8, value=kpg)
    for col in range(2, 9):
        cell = ws.cell(row=r, column=col)
        cell.border = BOX
        if col > 2:
            cell.alignment = CENTER
            if col < 8:
                cell.fill = fill(OUTPUT)
ws["B26"] = "Total"
ws["B26"].font = Font(bold=True)
ws["C26"] = "=SUM(C23:C25)"
ws["C26"].number_format = "0%"
ws["E26"] = "=SUM(E23:E25)"
ws["E26"].number_format = "#,##0"
ws.merge_cells("C26:D26")
for col in "CE":
    ws[f"{col}26"].font = Font(bold=True)
    ws[f"{col}26"].alignment = CENTER
ws.conditional_formatting.add("C26", CellIsRule(operator="notEqual", formula=["1"], fill=fill("F8CBAD")))
ws["B27"] = '=IF(ROUND(C26,4)<>1,"PERINGATAN: total % makronutrien tidak 100%","Cek: total makronutrien = 100%")'
ws["B27"].font = Font(italic=True, color="7F7F7F")

# --- Pembagian porsi B29
header(ws, 29, ["PEMBAGIAN PORSI", "% Energi", "", "Energi (kkal)", "Protein (g)", "Lemak (g)", "KH (g)"], col=2)
ws.merge_cells("C29:D29")
for k in range(len(MEALS)):
    r = 30 + k
    ref = ML_START + k
    ws.cell(row=r, column=2, value=f"=Referensi!A{ref}")
    c = ws.cell(row=r, column=3, value=f"=Referensi!B{ref}")
    c.number_format = "0%"
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=4)
    ws.cell(row=r, column=5, value=f"=ROUND($F$20*C{r},0)").number_format = "#,##0"
    ws.cell(row=r, column=6, value=f"=ROUND($F$23*C{r},1)").number_format = "0.0"
    ws.cell(row=r, column=7, value=f"=ROUND($F$24*C{r},1)").number_format = "0.0"
    ws.cell(row=r, column=8, value=f"=ROUND($F$25*C{r},1)").number_format = "0.0"
    for col in range(2, 9):
        cell = ws.cell(row=r, column=col)
        cell.border = BOX
        if col > 2:
            cell.alignment = CENTER
            cell.fill = fill(OUTPUT)
R_TOT = 30 + len(MEALS)
ws.cell(row=R_TOT, column=2, value="Total").font = Font(bold=True)
ws.merge_cells(start_row=R_TOT, start_column=3, end_row=R_TOT, end_column=4)
c = ws.cell(row=R_TOT, column=3, value=f"=SUM(C30:C{R_TOT - 1})")
c.number_format = "0%"
for col, fmt in zip("EFGH", ["#,##0", "0.0", "0.0", "0.0"]):
    c = ws[f"{col}{R_TOT}"]
    c.value = f"=SUM({col}30:{col}{R_TOT - 1})"
    c.number_format = fmt
    c.font = Font(bold=True)
    c.alignment = CENTER

# --- Evaluasi
ws["B37"] = "EVALUASI HASIL"
ws["B37"].font = Font(bold=True, color=GREEN_D)
ws["B38"] = ('=IF(F5<18.5,"Status gizi kurang: pertimbangkan diet TKTP.",'
             'IF(F5>25,"Status gizi lebih: pertimbangkan diet penurunan BB / dasar BB Ideal.",'
             '"Status gizi normal: pertahankan diet seimbang."))')
ws["B39"] = ('=IF(ABS(F14)/F15>0.1,"Selisih HB vs Mifflin >10%: diskusikan rumus mana yang lebih sesuai.",'
             '"Selisih HB vs Mifflin <=10%: kedua rumus relatif konsisten.")')
ws["B40"] = '=IF(F20<1200,"Target energi <1.200 kkal: perlu pengawasan ahli gizi/dokter.","Target energi dalam rentang aman.")'
for r in (38, 39, 40):
    ws.merge_cells(f"B{r}:I{r}")
    ws[f"B{r}"].alignment = LEFT

# --- Charts
pie = PieChart()
pie.title = "Distribusi Energi Makronutrien"
pie.add_data(Reference(ws, min_col=5, min_row=23, max_row=25))
pie.set_categories(Reference(ws, min_col=2, min_row=23, max_row=25))
pie.dataLabels = DataLabelList()
pie.dataLabels.showPercent = True
pie.height, pie.width = 7, 10
ws.add_chart(pie, "K4")

bar = BarChart()
bar.title = "Energi per Waktu Makan (kkal)"
bar.legend = None
bar.add_data(Reference(ws, min_col=5, min_row=29, max_row=34), titles_from_data=True)
bar.set_categories(Reference(ws, min_col=2, min_row=30, max_row=34))
bar.height, bar.width = 7, 10
ws.add_chart(bar, "K19")

# ================================================================ Kasus_Latihan
wk = wb.create_sheet("Kasus_Latihan")
cols = ["No", "Nama", "JK", "Umur", "BB (kg)", "TB (cm)", "Aktivitas", "Stres", "Diet",
        "IMT", "Status", "BMR HB", "BMR Mifflin", "Selisih %", "FA", "FS", "TEE (Mifflin)",
        "Koreksi", "Target kkal", "Protein g", "Lemak g", "KH g"]
header(wk, 1, cols)
cases = [("Tn. A", "Laki-laki", 30, 70, 170, AKTIVITAS[2][0], STRES[0][0], DIET[0][0]),
         ("Ny. B", "Perempuan", 52, 78, 155, AKTIVITAS[1][0], STRES[0][0], DIET[1][0]),
         ("Tn. C", "Laki-laki", 61, 68, 165, AKTIVITAS[0][0], STRES[3][0], DIET[0][0]),
         ("Nn. D", "Perempuan", 21, 42, 158, AKTIVITAS[3][0], STRES[0][0], DIET[4][0]),
         ("Tn. E", "Laki-laki", 45, 98, 172, AKTIVITAS[2][0], STRES[0][0], DIET[3][0]),
         ("Ny. F", "Perempuan", 58, 60, 152, AKTIVITAS[1][0], STRES[0][0], DIET[2][0]),
         ("Tn. G", "Laki-laki", 35, 65, 168, AKTIVITAS[0][0], STRES[5][0], DIET[4][0]),
         ("Ny. H", "Perempuan", 66, 55, 150, AKTIVITAS[1][0], STRES[0][0], DIET[5][0])]
for i, cs in enumerate(cases, start=2):
    row = [i - 1, *cs,
           f"=ROUND(E{i}/(F{i}/100)^2,1)",
           f"=VLOOKUP(J{i},{IMT_RNG},2,TRUE)",
           f'=ROUND(IF(C{i}="Laki-laki",66.47+13.75*E{i}+5.003*F{i}-6.755*D{i},655.1+9.563*E{i}+1.85*F{i}-4.676*D{i}),0)',
           f'=ROUND(10*E{i}+6.25*F{i}-5*D{i}+IF(C{i}="Laki-laki",5,-161),0)',
           f"=(L{i}-M{i})/M{i}",
           f"=VLOOKUP(G{i},{FA_RNG},2,FALSE)",
           f"=VLOOKUP(H{i},{FS_RNG},2,FALSE)",
           f"=ROUND(M{i}*O{i}*P{i},0)",
           f"=VLOOKUP(I{i},{DT_RNG},5,FALSE)",
           f"=MAX(Q{i}+R{i},0)",
           f"=ROUND(S{i}*VLOOKUP(I{i},{DT_RNG},2,FALSE)/100/4,1)",
           f"=ROUND(S{i}*VLOOKUP(I{i},{DT_RNG},3,FALSE)/100/9,1)",
           f"=ROUND(S{i}*VLOOKUP(I{i},{DT_RNG},4,FALSE)/100/4,1)"]
    for j, v in enumerate(row, start=1):
        c = wk.cell(row=i, column=j, value=v)
        c.border = BOX
        if j >= 10:
            c.fill = fill(OUTPUT)
            c.alignment = CENTER
        elif j >= 2:
            c.fill = fill(INPUT)
    wk.cell(row=i, column=14).number_format = "0.0%"
    for j in (12, 13, 17, 19):
        wk.cell(row=i, column=j).number_format = "#,##0"
K_LAST = len(cases) + 1
t = Table(displayName="tblKasus", ref=f"A1:V{K_LAST}")
t.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
wk.add_table(t)
for j, w in enumerate([4, 9, 11, 6, 8, 8, 36, 30, 34, 7, 16, 9, 11, 9, 6, 6, 12, 8, 11, 10, 9, 9], start=1):
    wk.column_dimensions[wk.cell(row=1, column=j).column_letter].width = w
wk.freeze_panes = "C2"
dvk = DataValidation(type="list", formula1=f"=Referensi!$A$5:$A${FA_END}")
wk.add_data_validation(dvk)
dvk.add(f"G2:G{K_LAST}")
dvk2 = DataValidation(type="list", formula1=f"=Referensi!$A${FS_START}:$A${FS_END}")
wk.add_data_validation(dvk2)
dvk2.add(f"H2:H{K_LAST}")
dvk3 = DataValidation(type="list", formula1=f"=Referensi!$A${DT_START}:$A${DT_END}")
wk.add_data_validation(dvk3)
dvk3.add(f"I2:I{K_LAST}")

cmp_chart = BarChart()
cmp_chart.title = "Perbandingan BMR: Harris-Benedict vs Mifflin-St Jeor"
cmp_chart.y_axis.title = "kkal/hari"
cmp_chart.add_data(Reference(wk, min_col=12, max_col=13, min_row=1, max_row=K_LAST), titles_from_data=True)
cmp_chart.set_categories(Reference(wk, min_col=2, min_row=2, max_row=K_LAST))
cmp_chart.height, cmp_chart.width = 8, 18
wk.add_chart(cmp_chart, f"B{K_LAST + 3}")

# ================================================================ Panduan
wp = wb.create_sheet("Panduan_Praktikum")
wp.column_dimensions["A"].width = 10
wp.column_dimensions["B"].width = 110
steps = [
    ("PANDUAN PRAKTIKUM PERTEMUAN 7 - Kalkulator Kebutuhan Energi & Makronutrien", None),
    ("Tujuan: merancang kalkulator BMR/TEE (Harris-Benedict & Mifflin-St Jeor), faktor aktivitas/stres, dan pembagian makronutrien serta porsi diet.", None),
    ("1", "Pelajari sheet Kalkulator: sel kuning = input, sel hijau = rumus. Klik setiap sel hijau dan baca rumusnya di Formula Bar."),
    ("2", "Buat sheet baru 'Kalkulator_Saya'. Susun ulang input: Jenis Kelamin, Umur, BB, TB (pakai Data Validation untuk dropdown & batas nilai)."),
    ("3", "Hitung IMT =BB/(TB/100)^2 dan status gizi memakai VLOOKUP dengan range_lookup TRUE ke tabel Klasifikasi IMT."),
    ("4", "Hitung BMR dengan IF berdasarkan jenis kelamin: Harris-Benedict dan Mifflin-St Jeor. Bandingkan selisihnya."),
    ("5", "Ambil Faktor Aktivitas & Faktor Stres dengan VLOOKUP (range_lookup FALSE), lalu TEE = BMR x FA x FS."),
    ("6", "Pilih jenis diet -> ambil % protein, lemak, KH. Gram = kkal / 4 (protein, KH) atau / 9 (lemak)."),
    ("7", "Bagi energi ke 3x makan + 2x selingan (20-10-30-10-30%). Pastikan total = 100% (gunakan Conditional Formatting untuk peringatan)."),
    ("8", "Isi sheet Kasus_Latihan: ubah kasus Ny. B s/d Ny. H, catat target energi & makronutrien tiap kasus."),
    ("9", "Evaluasi: kasus mana yang selisih HB vs Mifflin >10%? Kasus mana yang sebaiknya memakai BB Ideal? Mengapa?"),
    ("10", "Tambahkan grafik pie distribusi makronutrien dan grafik batang energi per waktu makan."),
    ("OUTPUT", "Simpan sebagai NIM_Nama_Kalkulator_Gizi.xlsx, unggah ke LMS, sertakan interpretasi singkat 3 kasus."),
    ("RUMUS", "HB Laki-laki = 66,47 + 13,75BB + 5,003TB - 6,755U;  HB Perempuan = 655,1 + 9,563BB + 1,850TB - 4,676U"),
    ("RUMUS", "Mifflin Laki-laki = 10BB + 6,25TB - 5U + 5;  Mifflin Perempuan = 10BB + 6,25TB - 5U - 161  (BB kg, TB cm, U tahun)"),
    ("ISTILAH", "BMR = Basal Metabolic Rate (energi basal saat istirahat total);  TEE = Total Energy Expenditure (total pengeluaran energi harian);  IMT = Indeks Massa Tubuh;  BBI = Berat Badan Ideal;  TKTP = Tinggi Kalori Tinggi Protein."),
    ("CATATAN", "Nilai faktor & distribusi diet di sheet Referensi adalah nilai pembelajaran; untuk praktik klinis ikuti pedoman/konsensus terbaru (PERKENI, PERNEFRI, dll.) dan penilaian ahli gizi."),
]
for i, (a, b) in enumerate(steps, start=1):
    if b is None:
        wp.merge_cells(start_row=i, start_column=1, end_row=i, end_column=2)
        c = wp.cell(row=i, column=1, value=a)
        c.font = Font(bold=True, size=14 if i == 1 else 11, color=WHITE if i == 1 else GREEN_D)
        if i == 1:
            c.fill = fill(GREEN_D)
        continue
    ca = wp.cell(row=i, column=1, value=a)
    ca.font = Font(bold=True, color=WHITE)
    ca.fill = fill("548235")
    ca.alignment = CENTER
    cb = wp.cell(row=i, column=2, value=b)
    cb.alignment = LEFT
    cb.border = BOX
    wp.row_dimensions[i].height = 32

wb.move_sheet("Referensi", offset=2)
wb.active = 0
wb.save(OUT)

# ================================================================ cek silang (Python)
print(f"Tersimpan: {OUT}")
fa = dict(AKTIVITAS)
fs = dict(STRES)
dt = {d[0]: d for d in DIET}
for n, jk, u, bb, tb, a, s, d in cases:
    hb = 66.47 + 13.75 * bb + 5.003 * tb - 6.755 * u if jk == "Laki-laki" else 655.1 + 9.563 * bb + 1.85 * tb - 4.676 * u
    mf = 10 * bb + 6.25 * tb - 5 * u + (5 if jk == "Laki-laki" else -161)
    tee = round(round(mf) * fa[a] * fs[s])
    tgt = max(tee + dt[d][4], 0)
    print(f"{n:6} IMT={bb / (tb / 100) ** 2:5.1f} HB={hb:6.0f} MF={mf:6.0f} TEE={tee:5} Target={tgt:5} "
          f"P={tgt * dt[d][1] / 400:5.1f}g L={tgt * dt[d][2] / 900:5.1f}g KH={tgt * dt[d][3] / 400:5.1f}g")
