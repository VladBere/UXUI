"""Squadly — ПР4: генератор Lo-Fi вайрфреймів (8pt grid).

Кожен екран будується з простих примітивів, усі координати й розміри кратні 8.
Результат — SVG, який можна вставити у Figma (Ctrl+V) як векторні шари.
"""
from xml.sax.saxutils import escape

INK, MID, LIGHT, FILL, LINE, BG = "#222222", "#6B6B6B", "#9E9E9E", "#E6E6E6", "#BDBDBD", "#FFFFFF"
FONT = "Inter, Arial, sans-serif"


class Screen:
    def __init__(self, name, w, h):
        self.name, self.w, self.h, self.items = name, w, h, []

    # ---------- примітиви ----------
    def rect(self, x, y, w, h, fill=FILL, stroke=None, r=8, sw=1, dash=None, name=None):
        s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        d = f' stroke-dasharray="{dash}"' if dash else ""
        idattr = f' id="{escape(name)}"' if name else ""
        self.items.append(f'<rect{idattr} x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s}{d}/>')

    def text(self, x, y, t, size=14, weight=400, color=INK, anchor="start"):
        # y — верх рядка; baseline = y + 0.75*line
        self.items.append(f'<text x="{x}" y="{y + round(size * 0.8)}" font-family="{FONT}" font-size="{size}" '
                          f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(t)}</text>')

    def line(self, x1, y1, x2, y2, color=LINE, sw=1):
        self.items.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"/>')

    def circle(self, cx, cy, r, fill=FILL, stroke=None):
        s = f' stroke="{stroke}"' if stroke else ""
        self.items.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{s}/>')

    def image(self, x, y, w, h, r=8, label="зображення"):
        self.rect(x, y, w, h, FILL, LINE, r)
        self.line(x, y, x + w, y + h); self.line(x + w, y, x, y + h)
        self.text(x + w / 2, y + h / 2 - 8, label, 12, 500, MID, "middle")

    def icon(self, x, y, s=24):
        self.rect(x, y, s, s, FILL, LINE, 4)

    # ---------- компоненти ----------
    def button(self, x, y, w, label, primary=True, h=48, name=None):
        if primary:
            self.rect(x, y, w, h, INK, None, 8, name=name)
            self.text(x + w / 2, y + h / 2 - 8, label, 16, 600, BG, "middle")
        else:
            self.rect(x, y, w, h, BG, INK, 8, 1.5, name=name)
            self.text(x + w / 2, y + h / 2 - 8, label, 16, 600, INK, "middle")

    def input(self, x, y, w, label, value, h=48, icon=False):
        self.text(x, y, label, 12, 600, MID)
        self.rect(x, y + 24, w, h, BG, LINE, 8)
        self.text(x + 16, y + 24 + h / 2 - 8, value, 16, 400, LIGHT if value.startswith("Напр") else INK)
        if icon:
            self.icon(x + w - 40, y + 24 + (h - 24) / 2)

    def chip(self, x, y, label, active=False):
        w = 16 + len(label) * 8 + 16
        w = int((w + 7) // 8 * 8)
        self.rect(x, y, w, 32, INK if active else BG, None if active else LINE, 16)
        self.text(x + w / 2, y + 8, label, 13, 600, BG if active else INK, "middle")
        return w

    def chips(self, x, y, labels, active=(), gap=8, max_x=None):
        x0, max_x = x, max_x or self.w - 16
        for i, l in enumerate(labels):
            w = int((32 + len(l) * 8 + 7) // 8 * 8)
            if x + w > max_x and x > x0:
                x, y = x0, y + 40
            x += self.chip(x, y, l, i in active) + gap
        return y

    def avatars(self, x, y, n, size=24):
        for i in range(n):
            self.circle(x + 12 + i * 16, y + 12, size / 2, FILL, BG)

    def lobby_card(self, x, y, w, game, title, meta, slots, name=None, h=144):
        self.rect(x, y, w, h, BG, LINE, 12, name=name)
        self.rect(x + 16, y + 16, 8 * (len(game) + 2), 24, FILL, None, 12)
        self.text(x + 24, y + 20, game, 12, 700, INK)
        self.text(x + w - 16, y + 20, slots, 12, 600, MID, "end")
        self.text(x + 16, y + 48, title, 16, 700)
        self.text(x + 16, y + 72, meta, 13, 400, MID)
        self.avatars(x + 16, y + 104, 3)
        self.button(x + w - 16 - 128, y + h - 16 - 40, 128, "Приєднатися", True, 40)

    def lobby_row(self, x, y, w, game, title, meta, slots, h=88):
        self.rect(x, y, w, h, BG, LINE, 12)
        self.rect(x + 16, y + 16, 56, 56, FILL, None, 8)
        self.text(x + 44, y + 36, game[:3], 12, 700, MID, "middle")
        self.text(x + 88, y + 16, title, 16, 700)
        self.text(x + 88, y + 40, meta, 13, 400, MID)
        self.text(x + 88, y + 60, slots, 12, 600, MID)
        self.rect(x + w - 16 - 40, y + 24, 40, 40, BG, INK, 8, 1.5)
        self.text(x + w - 36, y + 34, "+", 18, 700, INK, "middle")

    def tabbar(self, active, labels=("Пошук", "Сесії", "Загони", "Чати", "Профіль")):
        y = self.h - 80
        self.rect(0, y, self.w, 80, BG, None, 0); self.line(0, y, self.w, y)
        step = self.w / len(labels)
        for i, l in enumerate(labels):
            cx = step * i + step / 2
            self.rect(cx - 12, y + 12, 24, 24, INK if i == active else FILL, None, 6)
            self.text(cx, y + 44, l, 11, 700 if i == active else 500, INK if i == active else MID, "middle")

    def statusbar(self):
        self.text(24, 16, "9:41", 14, 700); self.rect(self.w - 24 - 64, 16, 64, 16, FILL, None, 4)

    def sidebar(self, active, w=240, labels=("Пошук", "Сесії", "Загони", "Чати", "Профіль")):
        self.rect(0, 0, w, self.h, "#F4F4F4", None, 0); self.line(w, 0, w, self.h)
        self.rect(24, 24, 32, 32, INK, None, 8); self.text(64, 30, "squadly", 20, 800)
        for i, l in enumerate(labels):
            y = 104 + i * 56
            if i == active:
                self.rect(16, y, w - 32, 48, FILL, None, 8)
            self.rect(32, y + 12, 24, 24, INK if i == active else LINE, None, 6)
            self.text(72, y + 14, l, 16, 700 if i == active else 500, INK if i == active else MID)
        self.circle(40, self.h - 48, 16); self.text(64, self.h - 58, "Владислав", 14, 600); self.text(64, self.h - 40, "мій профіль", 12, 400, MID)

    def svg(self):
        body = "\n  ".join(self.items)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">\n'
                f'  <title>{escape(self.name)}</title>\n  <rect width="{self.w}" height="{self.h}" fill="{BG}"/>\n  {body}\n</svg>\n')
