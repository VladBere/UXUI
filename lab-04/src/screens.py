"""Squadly — ПР4: 4 ключові екрани у двох версіях (mobile 390 / desktop 1440)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from wf import Screen, INK, MID, LIGHT, FILL, LINE, BG

OUT = os.path.join(os.path.dirname(__file__), "..", "wireframes")
os.makedirs(OUT, exist_ok=True)
M = 16          # поле мобільної сітки
MW = 390 - 2 * M  # ширина контенту = 358


# ======================= MOBILE 390 × 844 =======================
def m_home():
    s = Screen("M1 · Пошук (головний)", 390, 844); s.statusbar()
    s.text(M, 56, "Пошук", 28, 800); s.icon(390 - M - 24, 64)
    s.input(M, 104, MW, "", "Напр. CS2, Minecraft…", icon=True)
    s.chips(M, 184, ["Зараз", "Укр", "Голос", "Мій ранг"], active=(0,))
    s.text(M, 240, "Рекомендовано для тебе", 18, 700); s.text(390 - M, 244, "Усі", 14, 600, MID, "end")
    s.lobby_card(M, 272, MW, "CS2", "Вечірній ранкед", "Gold Nova · укр · голос", "2 з 5", name="card-1")
    s.lobby_card(M, 432, MW, "Minecraft", "Будуємо місто", "казуально · будь-який рівень", "3 з 6")
    s.text(M, 600, "Твої заплановані сесії", 18, 700)
    s.rect(M, 632, MW, 72, BG, LINE, 12); s.rect(M + 16, 648, 40, 40, FILL, None, 8)
    s.text(M + 72, 648, "Helldivers 2 · четвер 22:00", 15, 700); s.text(M + 72, 672, "4 з 4 · нагадування за 15 хв", 13, 400, MID)
    s.tabbar(0); return s

def m_results():
    s = Screen("M2 · Результати (список)", 390, 844); s.statusbar()
    s.icon(M, 56); s.text(M + 40, 56, "CS2", 22, 800); s.icon(390 - M - 24, 56)
    s.chips(M, 104, ["Gold Nova", "Укр", "Голос", "+ Фільтр"], active=(0, 1, 2))
    s.text(M, 152, "24 лобі · сортування: підходить тобі", 13, 500, MID)
    rows = [("CS2", "Вечірній ранкед", "Gold Nova · укр · голос", "2 з 5 · 96% збіг"),
            ("CS2", "Ранкед до півночі", "Gold Nova · укр · голос", "3 з 5 · 91% збіг"),
            ("CS2", "Тренуємо смоки", "Gold Nova+ · укр", "2 з 5 · 84% збіг"),
            ("CS2", "Faceit 5x5", "Gold Nova · англ · голос", "4 з 5 · 72% збіг"),
            ("CS2", "Wingman вечір", "Silver–Gold · укр", "1 з 2 · 68% збіг"),
            ("CS2", "Premier з нуля", "будь-який · укр", "3 з 5 · 60% збіг")]
    for i, r in enumerate(rows):
        s.lobby_row(M, 184 + i * 96, MW, *r)
    s.tabbar(0); return s

def m_detail():
    s = Screen("M3 · Картка лобі (детальна)", 390, 844); s.statusbar()
    s.image(0, 40, 390, 176, 0, "банер гри")
    s.rect(M, 56, 40, 40, BG, LINE, 20)
    s.rect(M, 232, 56, 24, FILL, None, 12); s.text(M + 8, 236, "CS2", 12, 700)
    s.text(M, 264, "Вечірній ранкед", 24, 800)
    s.text(M, 304, "Хост: Олег · створено 5 хв тому", 13, 400, MID)
    # метадані 2×2
    for i, (k, v) in enumerate([("Ранг", "Gold Nova"), ("Мова", "Українська"), ("Голос", "Discord"), ("Старт", "зараз")]):
        x = M + (i % 2) * 183; y = 336 + (i // 2) * 64
        s.rect(x, y, 175, 56, "#F4F4F4", None, 8); s.text(x + 12, y + 8, k, 12, 500, MID); s.text(x + 12, y + 28, v, 15, 700)
    s.text(M, 480, "Учасники · 2 з 5", 18, 700)
    for i, (n, r) in enumerate([("Олег (хост)", "★ 4.9 · 120 ігор"), ("Аня", "★ 4.7 · 64 гри")]):
        y = 512 + i * 64
        s.circle(M + 20, y + 24, 20); s.text(M + 56, y + 8, n, 15, 700); s.text(M + 56, y + 28, r, 13, 400, MID)
        s.text(390 - M, y + 16, "›", 20, 600, MID, "end")
    s.rect(M, 640, MW, 56, BG, LINE, 12, dash="4 4"); s.text(195, 658, "+ 3 вільні місця", 14, 600, MID, "middle")
    s.line(0, 744, 390, 744); s.button(M, 760, MW, "Приєднатися до лобі", True, 56, name="cta-join")
    return s

def m_form():
    s = Screen("M4 · Форма «Нове оголошення»", 390, 844); s.statusbar()
    s.text(M, 56, "Скасувати", 15, 500, MID); s.text(195, 56, "Нове оголошення", 17, 800, INK, "middle")
    s.input(M, 104, MW, "Гра", "Baldur's Gate 3", icon=True)
    s.input(M, 184, 171, "Дата", "сб, 5 груд.", icon=True); s.input(M + 187, 184, 171, "Час", "18:00", icon=True)
    s.text(M, 264, "Кількість місць", 12, 600, MID)
    s.rect(M, 288, MW, 48, BG, LINE, 8); s.rect(M + 8, 296, 32, 32, FILL, None, 6); s.text(M + 24, 302, "−", 18, 700, INK, "middle")
    s.text(195, 300, "3", 18, 700, INK, "middle"); s.rect(390 - M - 40, 296, 32, 32, FILL, None, 6); s.text(390 - M - 24, 302, "+", 18, 700, INK, "middle")
    s.text(M, 352, "Хто може приєднатися", 12, 600, MID)
    s.chips(M, 376, ["18+", "25+", "Спокійний темп", "Рейтинг ≥ 4"], active=(1, 2))
    s.text(M, 472, "Голосовий чат", 15, 600); s.rect(390 - M - 48, 468, 48, 28, INK, None, 14); s.circle(390 - M - 14, 482, 10, BG)
    s.text(M, 520, "Лише з рейтингом ≥ 4", 15, 600); s.rect(390 - M - 48, 516, 48, 28, INK, None, 14); s.circle(390 - M - 14, 530, 10, BG)
    s.text(M, 568, "Опис", 12, 600, MID); s.rect(M, 592, MW, 120, BG, LINE, 8)
    s.text(M + 16, 608, "Нова кампанія, граємо в спокійному", 15, 400, INK); s.text(M + 16, 632, "темпі, без спойлерів…", 15, 400, INK)
    s.text(390 - M - 8, 688, "54 / 300", 12, 500, LIGHT, "end")
    s.line(0, 744, 390, 744); s.button(M, 760, MW, "Опублікувати", True, 56, name="cta-publish")
    return s


# ======================= DESKTOP 1440 × 1024 =======================
SB = 240; CX = SB + 48; CW = 1440 - SB - 96  # контент 1104 = 12 × 70 + 11 × 24
COL, GUT = 70, 24
def span(n): return n * COL + (n - 1) * GUT
def colx(i): return CX + i * (COL + GUT)

def d_home():
    s = Screen("D1 · Пошук (головний) — desktop", 1440, 1024); s.sidebar(0)
    s.text(CX, 40, "Знайди свій загін", 32, 800); s.icon(1440 - 48 - 24, 48)
    s.input(CX, 96, span(9), "", "Напр. CS2, Minecraft…", h=56, icon=True); s.button(colx(9), 120, span(3), "Знайти загін", True, 56)
    s.chips(CX, 200, ["Зараз", "Українська", "Голос", "Мій ранг", "18+", "Спокійний темп"], active=(0,))
    s.text(CX, 264, "Рекомендовано для тебе", 20, 700); s.text(colx(8) + span(4), 268, "Усі лобі", 14, 600, MID, "end")
    cards = [("CS2", "Вечірній ранкед", "Gold Nova · укр · голос", "2 з 5"), ("Minecraft", "Будуємо місто", "казуально · будь-який рівень", "3 з 6"),
             ("Valorant", "Шукаємо смока", "Diamond+ · сб 18:00", "4 з 5"), ("Deadlock", "Вчимося разом", "новачки · укр · голос", "2 з 6"),
             ("Terraria", "Майстер-режим", "кооп · вечір", "1 з 4"), ("Civilization VI", "Партія на вихідних", "чіл · англ", "3 з 6")]
    for i, c in enumerate(cards):
        s.lobby_card(colx((i % 3) * 4), 304 + (i // 3) * 168, span(4), *c, name="card-1" if i == 0 else None)
    s.text(CX, 656, "Твої загони", 20, 700)
    for i, (n, m) in enumerate([("Ранкед-стак", "4 гравці · CS2"), ("BG3 кампанія", "3 гравці · сб 18:00"), ("Нічна Terraria", "4 гравці")]):
        x = colx(i * 4); s.rect(x, 696, span(4), 96, BG, LINE, 12); s.avatars(x + 16, 712, 4, 32)
        s.text(x + 16, 752, n, 16, 700); s.text(x + 16, 772, m, 13, 400, MID)
        s.rect(x + span(4) - 16 - 112, 728, 112, 40, BG, INK, 8, 1.5); s.text(x + span(4) - 72, 740, "Запросити", 14, 600, INK, "middle")
    return s

def d_results():
    s = Screen("D2 · Результати (список) — desktop", 1440, 1024); s.sidebar(0)
    s.text(CX, 40, "CS2 · 24 лобі", 32, 800)
    # фільтри зліва — 3 колонки
    fx = CX; fw = span(3)
    s.rect(fx, 104, fw, 600, "#F4F4F4", None, 12); s.text(fx + 16, 120, "Фільтри", 18, 700)
    groups = [("Ранг", ["Silver", "Gold Nova", "Master Guardian"]), ("Мова", ["Українська", "Англійська"]), ("Формат", ["Голос", "Лише текст"]), ("Коли", ["Зараз", "Сьогодні", "Вихідні"])]
    y = 160
    for g, opts in groups:
        s.text(fx + 16, y, g, 13, 700, MID); y += 24
        for j, o in enumerate(opts):
            s.rect(fx + 16, y, 20, 20, INK if j == (1 if g == "Ранг" else 0) else BG, LINE, 4); s.text(fx + 48, y + 1, o, 14, 500); y += 32
        y += 8
    lx = colx(3); lw = span(9)
    s.chips(lx, 104, ["Gold Nova", "Українська", "Голос", "Зараз"], active=(0, 1, 2, 3))
    s.text(lx + lw, 112, "Сортування: підходить тобі ▾", 14, 600, MID, "end")
    rows = [("CS2", "Вечірній ранкед", "Gold Nova · укр · голос · хост ★ 4.9", "2 з 5 · 96% збіг"),
            ("CS2", "Ранкед до півночі", "Gold Nova · укр · голос · хост ★ 4.6", "3 з 5 · 91% збіг"),
            ("CS2", "Тренуємо смоки", "Gold Nova+ · укр · хост ★ 4.8", "2 з 5 · 84% збіг"),
            ("CS2", "Faceit 5x5", "Gold Nova · англ · голос", "4 з 5 · 72% збіг"),
            ("CS2", "Wingman вечір", "Silver–Gold · укр", "1 з 2 · 68% збіг"),
            ("CS2", "Premier з нуля", "будь-який · укр", "3 з 5 · 60% збіг"),
            ("CS2", "Retake-сервер", "будь-який · укр · текст", "6 з 10 · 55% збіг"),
            ("CS2", "Тренування аіму", "Gold Nova · англ", "1 з 3 · 51% збіг")]
    for i, r in enumerate(rows):
        s.lobby_row(lx, 152 + i * 104, lw, *r, h=88)
    return s

def d_detail():
    s = Screen("D3 · Картка лобі — desktop", 1440, 1024); s.sidebar(0)
    s.text(CX, 40, "← Результати", 14, 600, MID)
    s.image(CX, 72, span(8), 280, 12, "банер гри")
    s.rect(CX, 376, 56, 24, FILL, None, 12); s.text(CX + 8, 380, "CS2", 12, 700)
    s.text(CX, 408, "Вечірній ранкед", 32, 800); s.text(CX, 456, "Хост: Олег · створено 5 хв тому", 14, 400, MID)
    for i, (k, v) in enumerate([("Ранг", "Gold Nova"), ("Мова", "Українська"), ("Голос", "Discord"), ("Старт", "зараз")]):
        x = colx(i * 2); s.rect(x, 496, span(2), 72, "#F4F4F4", None, 8); s.text(x + 16, 508, k, 12, 500, MID); s.text(x + 16, 532, v, 16, 700)
    s.text(CX, 600, "Правила лобі", 20, 700)
    for i, t in enumerate(["Граємо до 3 перемог або до 01:00", "Без токсичності, дружня атмосфера", "Мікрофон обовʼязковий"]):
        s.circle(CX + 6, 644 + i * 32, 4, INK); s.text(CX + 20, 636 + i * 32, t, 15, 400)
    # права колонка
    rx = colx(8); rw = span(4)
    s.rect(rx, 72, rw, 520, BG, LINE, 12); s.text(rx + 24, 96, "Учасники · 2 з 5", 18, 700)
    for i, (n, r) in enumerate([("Олег (хост)", "★ 4.9 · 120 ігор"), ("Аня", "★ 4.7 · 64 гри")]):
        y = 136 + i * 72; s.circle(rx + 48, y + 24, 24); s.text(rx + 88, y + 8, n, 16, 700); s.text(rx + 88, y + 32, r, 13, 400, MID)
    for i in range(3):
        y = 280 + i * 64; s.rect(rx + 24, y, rw - 48, 48, BG, LINE, 8, dash="4 4"); s.text(rx + rw / 2, y + 16, "вільне місце", 13, 600, LIGHT, "middle")
    s.button(rx + 24, 504, rw - 48, "Приєднатися до лобі", True, 56, name="cta-join")
    return s

def d_form():
    s = Screen("D4 · Форма «Нове оголошення» — desktop", 1440, 1024); s.sidebar(0)
    fx = colx(2); fw = span(8)
    s.text(fx, 40, "Нове оголошення", 32, 800); s.text(fx, 88, "Опиши гру — Squadly покаже оголошення гравцям, яким воно підходить", 15, 400, MID)
    s.input(fx, 136, fw, "Гра", "Baldur's Gate 3", icon=True)
    half = (fw - 24) // 2
    s.input(fx, 224, half, "Дата", "субота, 5 грудня", icon=True); s.input(fx + half + 24, 224, half, "Час", "18:00", icon=True)
    s.input(fx, 312, half, "Кількість місць", "3"); s.input(fx + half + 24, 312, half, "Платформа", "PC · Steam", icon=True)
    s.text(fx, 400, "Хто може приєднатися", 12, 600, MID); s.chips(fx, 424, ["18+", "25+", "Спокійний темп", "Рейтинг ≥ 4", "Лише українська"], active=(1, 2))
    s.text(fx, 488, "Голосовий чат", 15, 600); s.rect(fx + half - 48, 484, 48, 28, INK, None, 14); s.circle(fx + half - 14, 498, 10, BG)
    s.text(fx + half + 24, 488, "Лише з рейтингом ≥ 4", 15, 600); s.rect(fx + fw - 48, 484, 48, 28, INK, None, 14); s.circle(fx + fw - 14, 498, 10, BG)
    s.text(fx, 536, "Опис", 12, 600, MID); s.rect(fx, 560, fw, 144, BG, LINE, 8)
    s.text(fx + 16, 576, "Нова кампанія, граємо в спокійному темпі, без спойлерів…", 15, 400)
    s.text(fx + fw - 16, 680, "54 / 300", 12, 500, LIGHT, "end")
    s.button(fx + fw - 2 * 200 - 16, 736, 200, "Скасувати", False, 56); s.button(fx + fw - 200, 736, 200, "Опублікувати", True, 56, name="cta-publish")
    return s


SCREENS = [m_home, m_results, m_detail, m_form, d_home, d_results, d_detail, d_form]
FILES = ["m1-search", "m2-results", "m3-lobby", "m4-form", "d1-search", "d2-results", "d3-lobby", "d4-form"]

if __name__ == "__main__":
    for fn, name in zip(SCREENS, FILES):
        open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(fn().svg())
    print("ok", len(SCREENS))
