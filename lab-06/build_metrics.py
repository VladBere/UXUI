from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
wb = Workbook()
F = "Arial"; B = Font(name=F, bold=True); N = Font(name=F); BL = Font(name=F, color="0000FF"); H = Font(name=F, bold=True, color="FFFFFF")
HF = PatternFill("solid", fgColor="6D28D9"); YF = PatternFill("solid", fgColor="FFF59D"); GF = PatternFill("solid", fgColor="EDE7FE"); EX = PatternFill("solid", fgColor="E0E0E0")
th = Side(style="thin", color="BDBDBD"); BR = Border(left=th, right=th, top=th, bottom=th)
def hdr(ws, row, vals, col=1):
    for i, v in enumerate(vals):
        c = ws.cell(row, col + i, v); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, horizontal="center", vertical="center"); c.border = BR
def cell(ws, r, c, v, font=N, fill=None, fmt=None):
    x = ws.cell(r, c, v); x.font = font; x.border = BR
    if fill: x.fill = fill
    if fmt: x.number_format = fmt
    return x

# ---------------- Інструкція ----------------
ws = wb.active; ws.title = "Інструкція"
lines = [("Squadly — ПР6: метрики usability-тестування", B), ("", N),
 ("Як заповнювати:", B),
 ("1. Жовті клітинки — вводьте сюди реальні дані тестування (синім шрифтом).", N),
 ("2. Аркуш «Завдання» — успіх (1 = виконав без допомоги, 0 = ні), час у секундах, кількість помилок, оцінка SEQ (1–7) для кожного респондента.", N),
 ("3. Аркуш «SUS» — 10 відповідей кожного респондента за шкалою 1–5.", N),
 ("4. Сірий рядок «Приклад» показує формат — він НЕ враховується у формулах; можна видалити.", N),
 ("5. Аркуш «Підсумок» рахується автоматично: Completion Rate, Time on Task, 95% довірчі інтервали, SUS, SUM.", N),
 ("", N), ("Методика:", B),
 ("• Completion Rate — частка успішних спроб; 95% ДІ за методом adjusted Wald (Sauro & Lewis).", N),
 ("• Time on Task — середнє лише успішних спроб; 95% ДІ = середнє ± t(0.975; n−1)·s/√n.", N),
 ("• SUS — непарні пункти: x−1, парні: 5−x; сума × 2.5 (0–100). Середній бенчмарк ≈ 68.", N),
 ("• SUM — середнє трьох стандартизованих метрик завдання: успішність, час (частка нижче цільового), SEQ (частка вище 5.5).", N)]
for i, (t, f) in enumerate(lines, 1): ws.cell(i, 1, t).font = f
ws.column_dimensions["A"].width = 120

# ---------------- Завдання ----------------
ws = wb.create_sheet("Завдання")
tasks = [("T1", "Знайди лобі CS2 українською з голосовим чатом і приєднайся до нього", 60),
         ("T2", "Створи оголошення на гру Baldur's Gate 3 на суботу о 18:00 на 3 місця", 90),
         ("T3", "Відкрий лобі «Вечірній ранкед», перевір рейтинг хоста й повернись до списку", 40)]
ws["A1"] = "Цільовий час (специфікація) для кожного завдання, с"; ws["A1"].font = B
hdr(ws, 2, ["Завдання", "Формулювання для респондента", "Цільовий час, с"])
for i, (t, d, s) in enumerate(tasks, 3):
    cell(ws, i, 1, t, B); cell(ws, i, 2, d); cell(ws, i, 3, s, BL, YF)
ws["C3"].comment = Comment("Цільовий час — оцінка автора на основі KLM із ПР5 з запасом ×3 на читання й орієнтування; можна змінити.", "ПР6")
r0 = 8
ws.cell(r0 - 1, 1, "Результати спроб").font = B
cols = ["Респондент"] + [f"{t} {m}" for t, _, _ in tasks for m in ("успіх (0/1)", "час, с", "помилки", "SEQ 1–7")]
hdr(ws, r0, cols)
ex = ["Приклад", 1, 48, 0, 6, 0, 120, 2, 3, 1, 25, 0, 7]
for c, v in enumerate(ex, 1): cell(ws, r0 + 1, c, v, Font(name=F, italic=True, color="616161"), EX)
for k in range(5):
    r = r0 + 2 + k; cell(ws, r, 1, f"R{k+1}", B)
    for c in range(2, len(cols) + 1): cell(ws, r, c, None, BL, YF)
ws.column_dimensions["A"].width = 14; ws.column_dimensions["B"].width = 18
for col in "CDEFGHIJKLM": ws.column_dimensions[col].width = 13
ws.column_dimensions["B"].width = 70 if False else 16
ws.row_dimensions[r0].height = 34
# ширина колонки з формулюванням
ws.column_dimensions["B"].width = 16

# ---------------- SUS ----------------
ws2 = wb.create_sheet("SUS")
items = ["Я думаю, що хотів би часто користуватися цим застосунком", "Застосунок здався мені надмірно складним",
 "Застосунком було легко користуватися", "Мені знадобилася б допомога технічного спеціаліста",
 "Функції застосунку добре інтегровані між собою", "У застосунку забагато неузгодженостей",
 "Більшість людей дуже швидко навчиться ним користуватися", "Застосунок дуже незручний у використанні",
 "Я почувався впевнено, користуючись застосунком", "Мені довелося багато чого вивчити, перш ніж почати"]
ws2["A1"] = "System Usability Scale (Brooke, 1996): 1 — зовсім не погоджуюсь … 5 — повністю погоджуюсь"; ws2["A1"].font = B
hdr(ws2, 3, ["Респондент"] + [f"Q{i}" for i in range(1, 11)] + ["SUS (0–100)"])
for i, t in enumerate(items): ws2.cell(2, 2 + i, t).font = Font(name=F, size=8); ws2.cell(2, 2 + i).alignment = Alignment(wrap_text=True, vertical="top")
ws2.row_dimensions[2].height = 80
sus_ex = [4, 2, 4, 1, 4, 2, 5, 2, 4, 1]
def sus_formula(r):
    odd = "+".join(f"({c}{r}-1)" for c in "BDFHJ"); even = "+".join(f"(5-{c}{r})" for c in "CEGIK")
    return f'=IF(COUNT(B{r}:K{r})=10,({odd}+{even})*2.5,"")'
cell(ws2, 4, 1, "Приклад", Font(name=F, italic=True, color="616161"), EX)
for c, v in enumerate(sus_ex, 2): cell(ws2, 4, c, v, Font(name=F, italic=True, color="616161"), EX)
cell(ws2, 4, 12, sus_formula(4), Font(name=F, italic=True, color="616161"), EX, "0.0")
for k in range(5):
    r = 5 + k; cell(ws2, r, 1, f"R{k+1}", B)
    for c in range(2, 12): cell(ws2, r, c, None, BL, YF)
    cell(ws2, r, 12, sus_formula(r), B, GF, "0.0")
cell(ws2, 11, 1, "Середній SUS", B); cell(ws2, 11, 12, '=IFERROR(AVERAGE(L5:L9),"")', B, GF, "0.0")
cell(ws2, 12, 1, "Оцінка (Bangor)", B); cell(ws2, 12, 12, '=IF(L11="","",IF(L11>=85,"Відмінно",IF(L11>=71,"Добре",IF(L11>=51,"Задовільно","Погано"))))', B, GF)
for col in "BCDEFGHIJK": ws2.column_dimensions[col].width = 14
ws2.column_dimensions["A"].width = 16; ws2.column_dimensions["L"].width = 14

# ---------------- Підсумок ----------------
ws3 = wb.create_sheet("Підсумок")
ws3["A1"] = "Зведені метрики (рахуються автоматично з аркушів «Завдання» і «SUS»)"; ws3["A1"].font = B
hdr(ws3, 3, ["Завдання", "n спроб", "Успішних", "Completion Rate", "CR: 95% ДІ від", "CR: 95% ДІ до", "Середній час (успішні), с", "SD часу", "Час: 95% ДІ ±", "Цільовий час, с", "Помилок у середньому", "Середній SEQ", "SUM"])
D = "Завдання"; rows = "$10:$14"
for i, (t, _, _) in enumerate(tasks):
    r = 4 + i; base = 2 + i * 4
    from openpyxl.utils import get_column_letter as L
    s, tm, er, sq = (L(base + j) for j in range(4))
    rng = lambda c: f"{D}!{c}10:{c}14"
    cell(ws3, r, 1, t, B)
    cell(ws3, r, 2, f"=COUNT({rng(s)})")
    cell(ws3, r, 3, f"=SUM({rng(s)})")
    cell(ws3, r, 4, f'=IF(B{r}=0,"",C{r}/B{r})', fmt="0%")
    # adjusted Wald: p' = (x+z²/2)/(n+z²), z=1.96
    pa = f"((C{r}+1.92)/(B{r}+3.84))"; se = f"SQRT({pa}*(1-{pa})/(B{r}+3.84))"
    cell(ws3, r, 5, f'=IF(B{r}=0,"",MAX(0,{pa}-1.96*{se}))', fmt="0%")
    cell(ws3, r, 6, f'=IF(B{r}=0,"",MIN(1,{pa}+1.96*{se}))', fmt="0%")
    cell(ws3, r, 7, f'=IFERROR(SUMPRODUCT(({rng(s)}=1)*{rng(tm)})/C{r},"")', fmt="0.0")
    sd = f'SQRT(SUMPRODUCT(({rng(s)}=1)*({rng(tm)}-G{r})^2)/(C{r}-1))'
    cell(ws3, r, 8, f'=IF(C{r}<2,"",{sd})', fmt="0.0")
    cell(ws3, r, 9, f'=IF(C{r}<2,"",TINV(0.05,C{r}-1)*H{r}/SQRT(C{r}))', fmt="0.0")
    cell(ws3, r, 10, f"=Завдання!C{3+i}", Font(name=F, color="008000"))
    cell(ws3, r, 11, f'=IFERROR(AVERAGE({rng(er)}),"")', fmt="0.0")
    cell(ws3, r, 12, f'=IFERROR(AVERAGE({rng(sq)}),"")', fmt="0.0")
    # SUM = середнє(CR, P(час<ціль), P(SEQ>5.5)) з нормальною апроксимацією
    pt = f"NORMSDIST((J{r}-G{r})/H{r})"
    psq = f"NORMSDIST((L{r}-5.5)/MAX(0.5,STDEV({rng(sq)})))"
    cell(ws3, r, 13, f'=IFERROR(AVERAGE(D{r},{pt},{psq}),"")', B, GF, "0%")
cell(ws3, 8, 1, "Загальний SUM", B); cell(ws3, 8, 13, '=IFERROR(AVERAGE(M4:M6),"")', B, GF, "0%")
cell(ws3, 9, 1, "Середній SUS", B); cell(ws3, 9, 13, "=SUS!L11", Font(name=F, bold=True, color="008000"), GF, "0.0")
ws3["A11"] = "Примітка: для 3 респондентів довірчі інтервали дуже широкі — це нормально для якісного тесту Think Aloud; їх подають як орієнтир."; ws3["A11"].font = Font(name=F, italic=True)
ws3.column_dimensions["A"].width = 16
for col in "BCDEFGHIJKLM": ws3.column_dimensions[col].width = 14
ws3.row_dimensions[3].height = 46
wb.save("/home/claude/lab-06/testing/usability-metrics.xlsx")
