"""Squadly — ПР5: Hi-Fi екрани H1–H5 та матриця станів компонентів."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from hifi import S, C

OUT = os.path.join(os.path.dirname(__file__), "..", "hifi"); os.makedirs(OUT, exist_ok=True)
M = 16; W = 358
AV = {"О": "#7C3AED", "А": "#0891B2", "Д": "#DB2777", "М": "#059669", "І": "#D97706", "Т": "#2563EB"}


def h1():
    s = S("H1 · Пошук (головний)"); s.status()
    s.t(M, 56, "Привіт, Владиславе", 14, 500, C["on_surface_variant"]); s.t(M, 76, "Знайди свій загін", 26, 800)
    s.circle(390 - M - 20, 76, 20, C["surface_container"]); s.ic("bell", 390 - M - 32, 64); s.circle(390 - M - 10, 64, 5, C["error"])
    # MD3 Search bar
    s.rect(M, 128, W, 56, C["surface_high"], 28); s.ic("search", M + 16, 144); s.t(M + 56, 146, "Гра, режим або загін…", 16, 400, C["on_surface_variant"]); s.ic("mic", M + W - 40, 144)
    s.chips(M, 200, ["Зараз", "Українська", "Мій ранг"], sel=(0, 1))
    s.t(M, 256, "Рекомендовано для тебе", 18, 700); s.t(390 - M, 259, "Усі", 14, 600, C["primary"], "end")
    s.lobby_card(M, 288, W, "CS2", "Вечірній ранкед", "Gold Nova · укр · голос · старт зараз", "2 з 5", 96, [("О", AV["О"]), ("А", AV["А"])])
    s.lobby_card(M, 456, W, "Terraria", "Майстер-режим з нуля", "кооп · чіл · сьогодні 20:00", "1 з 4", 88, [("Д", AV["Д"])])
    s.t(M, 624, "Твої заплановані сесії", 18, 700)
    s.rect(M, 656, W, 72, C["primary_container"], 12); s.rect(M + 12, 668, 48, 48, C["primary"], 12); s.ic("calendar", M + 24, 680, C["on_primary"])
    s.t(M + 72, 672, "Helldivers 2 · чт, 22:00", 15, 700, C["on_primary_container"]); s.t(M + 72, 694, "4 з 4 · нагадування за 15 хв", 13, 500, C["on_primary_container"], op=0.8)
    s.ic("chev", M + W - 36, 680, C["on_primary_container"])
    s.navbar(0); return s

def h2():
    s = S("H2 · Результати (список)"); s.status()
    s.ic("back", M, 56); s.t(M + 40, 56, "CS2", 22, 800); s.t(M + 92, 61, "· 24 лобі", 15, 500, C["on_surface_variant"]); s.circle(390 - M - 20, 68, 20, C["primary_container"]); s.ic("add", 390 - M - 32, 56, C["on_primary_container"])
    s.chips(M, 104, ["Gold Nova", "Укр", "Голос"], sel=(0, 1, 2)); s.rect(390 - M - 40, 104, 40, 32, "none", 8, C["outline_variant"]); s.ic("tune", 390 - M - 32, 108, C["on_surface_variant"], 24)
    s.t(M, 152, "Сортування: підходить тобі", 13, 600, C["on_surface_variant"])
    rows = [("Вечірній ранкед", "Gold Nova · укр · голос", "2 з 5", 96, "О"), ("Ранкед до півночі", "Gold Nova · укр · голос", "3 з 5", 91, "М"),
            ("Тренуємо смоки", "Gold Nova+ · укр", "2 з 5", 84, "Т"), ("Faceit 5x5", "Gold Nova · англ · голос", "4 з 5", 72, "І"),
            ("Wingman вечір", "Silver–Gold · укр", "1 з 2", 68, "Д"), ("Premier з нуля", "будь-який · укр", "3 з 5", 60, "А")]
    for i, (t, m, sl, mt, a) in enumerate(rows):
        y = 184 + i * 92
        s.rect(M, y, W, 84, C["surface_low"], 12, C["outline_variant"])
        s.avatar(M + 36, y + 42, 20, a, AV[a]); s.t(M + 68, y + 14, t, 16, 700); s.t(M + 68, y + 38, m, 13, 400, C["on_surface_variant"])
        s.t(M + 68, y + 58, f"{sl} · хост ★ 4.{9 - i % 4}", 12, 600, C["on_surface_variant"])
        s.rect(M + W - 16 - 56, y + 14, 56, 22, C["secondary_container"], 11); s.t(M + W - 16 - 28, y + 18, f"{mt}%", 11, 700, C["on_secondary_container"], "middle")
        s.circle(M + W - 16 - 20, y + 60, 16, C["primary_container"]); s.ic("add", M + W - 16 - 30, y + 50, C["on_primary_container"], 20)
    s.navbar(0); return s

def h3(scrim=False):
    s = S("H3 · Картка лобі (детальна)" if not scrim else "H5 · Діалог підтвердження")
    # банер: градієнт-плашка без зображень
    s.it.append('<defs><linearGradient id="bn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4C1D95"/><stop offset="1" stop-color="#0E7490"/></linearGradient></defs>')
    s.it.append('<rect x="0" y="0" width="390" height="216" fill="url(#bn)"/>'); s.status(dark=True)
    s.circle(M + 20, 68, 20, "#FFFFFF", None); s.ic("back", M + 8, 56, C["on_surface"])
    s.t(390 - M, 168, "Counter-Strike 2", 13, 600, "#FFFFFF", "end", 0.8)
    s.game_tag(M, 176, "CS2", dark=True)
    s.rect(0, 216, 390, 628, C["surface"])
    s.t(M, 232, "Вечірній ранкед", 26, 800)
    s.avatar(M + 12, 284, 12, "О", AV["О"]); s.t(M + 32, 276, "Хост: Олег · ★ 4.9 · 120 ігор", 13, 500, C["on_surface_variant"])
    for i, (ic, k, v) in enumerate([("game", "Ранг", "Gold Nova"), ("chat", "Мова", "Українська"), ("mic", "Голос", "Discord"), ("clock", "Старт", "зараз")]):
        x = M + (i % 2) * 183; y = 312 + (i // 2) * 72
        s.rect(x, y, 175, 64, C["surface_container"], 12); s.ic(ic, x + 12, y + 20, C["primary"])
        s.t(x + 48, y + 12, k, 12, 500, C["on_surface_variant"]); s.t(x + 48, y + 32, v, 15, 700)
    s.t(M, 472, "Учасники · 2 з 5", 18, 700)
    for i, (a, n, r) in enumerate([("О", "Олег (хост)", "★ 4.9 · дружелюбний"), ("А", "Аня", "★ 4.7 · грав би ще: 31")]):
        y = 504 + i * 64; s.avatar(M + 24, y + 24, 24, a, AV[a]); s.t(M + 60, y + 8, n, 15, 700); s.t(M + 60, y + 28, r, 13, 500, C["on_surface_variant"]); s.ic("chev", M + W - 24, y + 12)
    s.rect(M, 632, W, 48, "none", 12, C["outline_variant"], 1, dash="6 6"); s.t(195, 647, "+ 3 вільні місця", 14, 600, C["on_surface_variant"], "middle")
    s.rect(0, 744, 390, 100, C["surface_container"]); s.btn(M, 760, W, "Приєднатися до лобі", "filled", 56)
    if scrim:
        s.rect(0, 0, 390, 844, "#000000", op=0.32)
        s.rect(40, 276, 310, 284, C["surface_high"], 28)
        s.ic("group", 183, 300, C["primary"]); s.t(195, 336, "Приєднатися до лобі?", 22, 700, C["on_surface"], "middle")
        for j, line in enumerate(["Ти увійдеш у голосовий канал", "Discord «Вечірній ранкед». Хост", "отримає сповіщення."]):
            s.t(64, 376 + j * 22, line, 14, 400, C["on_surface_variant"])
        s.btn(146, 496, 96, "Скасувати", "text", 40); s.btn(250, 496, 76, "Так", "filled", 40)
    return s

def h4():
    s = S("H4 · Форма «Нове оголошення»"); s.status()
    s.ic("close", M, 56); s.t(M + 40, 56, "Нове оголошення", 22, 800)
    s.field(M, 112, W, "Гра", "Baldur's Gate 3", icon="search")
    s.field(M, 192, 171, "Дата", "сб, 5 груд.", icon="calendar"); s.field(M + 187, 192, 171, "Час", "18:00", icon="clock")
    s.t(M, 272, "Кількість місць", 14, 600)
    s.rect(M, 296, W, 56, C["surface_container"], 12); s.circle(M + 32, 324, 16, C["surface"]); s.t(M + 32, 314, "−", 18, 700, C["primary"], "middle")
    s.t(195, 314, "3", 20, 800, C["on_surface"], "middle"); s.circle(M + W - 32, 324, 16, C["primary"]); s.ic("add", M + W - 44, 312, C["on_primary"])
    s.t(M, 368, "Хто може приєднатися", 14, 600)
    s.chips(M, 392, ["18+", "25+", "Спокійний темп", "Рейтинг ≥ 4"], sel=(1, 2))
    s.t(M, 488, "Голосовий чат", 16, 500); s.switch(390 - M - 52, 480, True)
    s.t(M, 536, "Лише з рейтингом ≥ 4", 16, 500); s.switch(390 - M - 52, 528, False)
    s.rect(M, 584, W, 104, "none", 4, C["outline"], 1); s.rect(M + 12, 576, 44, 16, C["surface"]); s.t(M + 16, 577, "Опис", 12, 500, C["on_surface_variant"])
    s.t(M + 16, 600, "Нова кампанія, граємо в спокійному", 16, 400); s.t(M + 16, 624, "темпі, без спойлерів", 16, 400)
    s.t(M + W - 4, 694, "54 / 300", 12, 500, C["on_surface_variant"], "end")
    s.rect(0, 744, 390, 100, C["surface_container"]); s.btn(M, 760, W, "Опублікувати", "filled", 56)
    return s

def states():
    s = S("Матриця станів компонентів (MD3)", 1200, 760, C["surface"])
    s.t(32, 24, "Матриця станів компонентів · Squadly · Material Design 3", 22, 800)
    cols = ["Enabled", "Hovered", "Focused", "Pressed", "Disabled"]; X0, CW = 220, 190
    for i, c in enumerate(cols): s.t(X0 + i * CW + 8, 72, c, 14, 700, C["primary"])
    rows = [("Filled button", lambda x, y, st: s.btn(x, y, 150, "Приєднатися", "filled", 40, st)),
            ("Tonal button", lambda x, y, st: s.btn(x, y, 150, "Запросити", "tonal", 40, st)),
            ("Outlined button", lambda x, y, st: s.btn(x, y, 150, "Скасувати", "outlined", 40, st)),
            ("Filter chip", lambda x, y, st: (s.chip(x, y + 4, "Голос", False, st), s.chip(x + 80, y + 4, "Укр", True, st))),
            ("Text field", lambda x, y, st: s.field(x, y - 4, 160, "Гра", "CS2", {"enabled": "enabled", "hovered": "enabled", "focused": "focused", "pressed": "error", "disabled": "disabled"}[st]))]
    for r, (name, fn) in enumerate(rows):
        y = 112 + r * 96; s.t(32, y + 10, name, 15, 700)
        s.rect(24, y - 16, 1152, 88, "none", 12, C["outline_variant"], 1)
        for i, st in enumerate(["enabled", "hovered", "focused", "pressed", "disabled"]): fn(X0 + i * CW, y, st)
    s.t(X0 + 3 * CW, 112 + 4 * 96 + 58, "(для поля — стан Error)", 11, 500, C["error"])
    y = 112 + 5 * 96; s.t(32, y + 10, "Switch", 15, 700); s.rect(24, y - 16, 1152, 88, "none", 12, C["outline_variant"], 1)
    s.switch(X0, y, True); s.switch(X0 + CW, y, False); s.switch(X0 + 2 * CW, y, True, True); s.switch(X0 + 3 * CW, y, False, True)
    for i, l in enumerate(["On", "Off", "On · disabled", "Off · disabled"]): s.t(X0 + i * CW + 60, y + 8, l, 12, 500, C["on_surface_variant"])
    s.t(32, 700, "Hover = шар стану 8 % кольору вмісту · Pressed / Focus = 10–12 % · Focus додатково — обвідка 2 px · Disabled = 38 % вмісту, 12 % контейнера", 13, 500, C["on_surface_variant"])
    return s

SCREENS = [("h1-search", h1), ("h2-results", h2), ("h3-lobby", h3), ("h4-form", h4), ("h5-dialog", lambda: h3(True)), ("states-matrix", states)]
if __name__ == "__main__":
    for n, f in SCREENS: open(os.path.join(OUT, n + ".svg"), "w", encoding="utf-8").write(f().svg())
    print("ok")
