"""Squadly — ПР5: розрахунок KLM (до/після), закону Фіттса та контрасту WCAG 2.1.

Нормативи операторів KLM (Card, Moran, Newell, 1983; як у методичці):
K = 0.28 с, P = 1.10 с, B = 0.10 с, H = 0.40 с, M = 1.35 с, R = 0.50 с.
"""
import csv, json, math, os
OUT = os.path.join(os.path.dirname(__file__), "..", "calc"); os.makedirs(OUT, exist_ok=True)
T = dict(K=0.28, P=1.10, B=0.10, H=0.40, M=1.35, R=0.50)

def seq(s):
    """'M PB H K*4' -> сума часу та підрахунок операторів"""
    total, cnt = 0.0, {}
    for tok in s.split():
        op, n = (tok.split("*") + ["1"])[:2]; n = int(n)
        for ch in op:
            total += T[ch] * n; cnt[ch] = cnt.get(ch, 0) + n
    return round(total, 2), cnt

TASKS = {
 "T1": {
  "title": "Знайти лобі CS2 (Gold Nova, українська, голос, зараз) і приєднатися",
  "before": [
   ("Вирішити почати пошук", "M"), ("Клік у поле пошуку", "PB"), ("Рука на клавіатуру", "H"),
   ("Ввести «CS2» + Enter", "K*4"), ("Рука на мишу", "H"), ("Завантаження результатів", "R"),
   ("Вирішити уточнити фільтри", "M"), ("Відкрити окремий екран «Фільтри»", "PB R"),
   ("Знайти потрібні групи фільтрів", "M"), ("Позначити ранг, мову, голос", "PB*3"),
   ("Натиснути «Застосувати»", "PB R"), ("Переглянути список", "M"),
   ("Відкрити картку лобі", "PB R"), ("Перевірити учасників", "M"), ("«Приєднатися»", "PB R")],
  "after": [
   ("Переглянути рекомендації (фільтри з профілю вже застосовано)", "M"),
   ("«Приєднатися» прямо на картці", "PB R"), ("Прочитати діалог підтвердження", "M"), ("«Так»", "PB R")],
  "after_alt": [
   ("Вирішити почати пошук", "M"), ("Клік у пошуковий рядок", "PB"), ("Рука на клавіатуру", "H"),
   ("Ввести «CS2» + Enter", "K*4"), ("Рука на мишу", "H"), ("Завантаження результатів", "R"),
   ("Вибрати чип «Голос»", "M PB R"), ("Переглянути список (відсоток збігу)", "M"),
   ("«+» на рядку лобі", "PB R"), ("«Так» у діалозі", "PB R")],
 },
 "T2": {
  "title": "Створити оголошення: Baldur's Gate 3, субота 18:00, 3 місця, 25+, спокійний темп",
  "before": [
   ("Вирішити створити оголошення", "M"), ("Відкрити меню → «Створити оголошення»", "PB PB R"),
   ("Клік у поле «Гра»", "PB"), ("Рука на клавіатуру", "H"), ("Ввести «Baldur's Gate 3»", "K*15"),
   ("Tab + ввести дату «05.12.2026»", "K*11"), ("Tab + ввести час «18:00»", "K*6"), ("Рука на мишу", "H"),
   ("Вирішити заповнити обмеження", "M"), ("Список «Місця» → «3»", "PB R PB"),
   ("Список «Вік» → «25+»", "PB R PB"), ("Позначити «Спокійний темп»", "PB"),
   ("Перевірити форму", "M"), ("«Опублікувати»", "PB R")],
  "after": [
   ("Вирішити створити оголошення", "M"), ("«+» у шапці", "PB R"),
   ("Клік у поле «Гра»", "PB"), ("Рука на клавіатуру", "H"), ("Ввести «Bal»", "K*3"), ("Рука на мишу", "H"),
   ("Вибрати гру з автодоповнення", "PB"), ("Дата: швидкий вибір «Сб»", "PB"), ("Час: пресет «18:00»", "PB"),
   ("Лічильник «+» (2 → 3)", "PB"), ("Чипи «25+» і «Спокійний темп»", "PB*2"),
   ("Перевірити форму", "M"), ("«Опублікувати»", "PB R")],
 },
}

res = {}
rows = []
for tid, t in TASKS.items():
    res[tid] = {"title": t["title"]}
    for var in ("before", "after", "after_alt"):
        if var not in t: continue
        total, ops = 0.0, {}
        for step, code in t[var]:
            s, c = seq(code); total += s
            for k, v in c.items(): ops[k] = ops.get(k, 0) + v
            rows.append([tid, var, step, code.replace("PB", "P+B"), f"{s:.2f}"])
        res[tid][var] = {"time": round(total, 2), "ops": ops}
    b, a = res[tid]["before"]["time"], res[tid]["after"]["time"]
    res[tid]["gain_pct"] = round((b - a) / b * 100, 1); res[tid]["ratio"] = round(b / a, 2)

with open(os.path.join(OUT, "klm.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["task", "variant", "step", "operators", "time_s"]); w.writerows(rows)

# ---- Закон Фіттса: MT = a + b·log2(2D/W + 1), a = 0.05 с, b = 0.21 с/біт (миша) ----
a, b = 0.05, 0.21
def fitts(D, W):
    ID = math.log2(2 * D / W + 1); return round(ID, 2), round(a + b * ID, 3)
# desktop D1/D2 (1440×1024). Старт курсора — центр поля пошуку (699, 148).
targets = [
 ("Посилання «Фільтри» (було, ПР3)", 1360, 112, 64, 20),
 ("Чип «Голос» (стало)", 524, 216, 72, 32),
 ("Текстове посилання «приєднатися» у списку (було)", 1300, 200, 90, 20),
 ("Кнопка «Приєднатися» на картці (стало)", 560, 412, 128, 40),
 ("Кнопка «Знайти загін»", 1263, 148, 258, 56),
]
fit = []
for name, x, y, w, h in targets:
    D = round(math.dist((699, 148), (x, y))); W = min(w, h)  # консервативно: менший розмір цілі
    ID, MT = fitts(D, W); fit.append(dict(target=name, D=D, W=W, ID=ID, MT=MT))
res["fitts"] = fit

# ---- WCAG 2.1 контраст ----
def L(hx):
    c = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def cr(f, bg):
    l1, l2 = sorted([L(f), L(bg)], reverse=True); return round((l1 + 0.05) / (l2 + 0.05), 2)
pairs = [
 ("Filled button — текст", "#FFFFFF", "#6D28D9", "normal"),
 ("Filled button — hovered (≈ +8 % білого)", "#FFFFFF", "#7838DD", "normal"),
 ("Filled button — pressed (≈ +12 % білого)", "#FFFFFF", "#7D40DE", "normal"),
 ("Основний текст / surface", "#1E1B2E", "#FDFBFF", "normal"),
 ("Вторинний текст / surface", "#4A4458", "#FDFBFF", "normal"),
 ("Вторинний текст / картка", "#4A4458", "#F7F3FC", "normal"),
 ("Посилання «Усі» / surface", "#6D28D9", "#FDFBFF", "normal"),
 ("Tonal button / primary-container", "#2E1065", "#EDE7FE", "normal"),
 ("Chip selected / secondary-container", "#0E4A57", "#E0F7FB", "normal"),
 ("Тег гри (cyan) / темна плашка", "#22D3EE", "#1E1B2E", "normal"),
 ("Межа поля (outline) / surface", "#7A7489", "#FDFBFF", "ui"),
 ("Межа картки (outline-variant) / surface", "#CBC4D9", "#FDFBFF", "decor"),
 ("Error текст / surface", "#B3261E", "#FDFBFF", "normal"),
]
wc = []
for name, f, bg, kind in pairs:
    r = cr(f, bg); need = 4.5 if kind == "normal" else (3.0 if kind == "ui" else None)
    wc.append(dict(element=name, fg=f, bg=bg, ratio=r, need=need, ok=(r >= need) if need else None))
res["wcag"] = wc
json.dump(res, open(os.path.join(OUT, "results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for tid in TASKS:
    r = res[tid]; print(tid, r["before"]["time"], "->", r["after"]["time"], r.get("after_alt", {}).get("time"), r["gain_pct"], "%", r["ratio"], "x")
for f in fit: print(f)
for w_ in wc: print(w_["element"], w_["ratio"], w_["ok"])
