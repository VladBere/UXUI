"""Squadly — ПР5: Hi-Fi екрани за Material Design 3 + матриця станів компонентів.

Палітра — фірмові кольори з ПР1, перенесені на ролі MD3 (primary, primary-container,
surface, outline…). Розміри — 8pt-сітка з ПР4. Результат — SVG для вставки у Figma.
"""
import os
from xml.sax.saxutils import escape

# ---- MD3 колірні ролі (light scheme), побудовані від Squad Violet #6D28D9 ----
C = dict(
    primary="#6D28D9", on_primary="#FFFFFF",
    primary_container="#EDE7FE", on_primary_container="#2E1065",
    secondary_container="#E0F7FB", on_secondary_container="#0E4A57",   # від Signal Cyan
    tertiary="#22D3EE",
    surface="#FDFBFF", surface_low="#F7F3FC", surface_container="#F1ECF8", surface_high="#EAE4F4",
    on_surface="#1E1B2E", on_surface_variant="#4A4458",
    outline="#7A7489", outline_variant="#CBC4D9",
    error="#B3261E", on_error="#FFFFFF", error_container="#F9DEDC",
    success="#1B6E3A", inverse_surface="#322F3D", inverse_on_surface="#F5F0FA",
)
FONT = "Inter"


class S:
    def __init__(self, name, w=390, h=844, bg=C["surface"]):
        self.name, self.w, self.h, self.it = name, w, h, [f'<rect width="{w}" height="{h}" fill="{bg}"/>']

    def rect(self, x, y, w, h, fill, r=0, stroke=None, sw=1, op=None, dash=None, sop=None):
        a = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        a += f' stroke-opacity="{sop}"' if sop is not None else ""
        a += f' fill-opacity="{op}"' if op is not None else ""
        a += f' stroke-dasharray="{dash}"' if dash else ""
        self.it.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{a}/>')

    def circle(self, cx, cy, r, fill, stroke=None, sw=2):
        a = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.it.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{a}/>')

    def path(self, d, stroke, sw=2, fill="none"):
        self.it.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')

    def t(self, x, y, s, size=14, w=400, c=None, anchor="start", op=None):
        c = c or C["on_surface"]; o = f' fill-opacity="{op}"' if op is not None else ""
        self.it.append(f'<text x="{x}" y="{y + round(size * 0.8)}" font-family="{FONT}" font-size="{size}" font-weight="{w}" '
                       f'fill="{c}"{o} text-anchor="{anchor}">{escape(s)}</text>')

    # ---------- іконки (24×24, Material Symbols-подібні, лінійні) ----------
    def ic(self, name, x, y, c=None, s=24):
        c = c or C["on_surface_variant"]; k = s / 24
        P = lambda d: self.path(d, c, 2 * k)
        X = lambda v: x + v * k; Y = lambda v: y + v * k
        if name == "search":
            self.circle(X(10.5), Y(10.5), 6.5 * k, "none", c, 2 * k); P(f"M{X(15.5)} {Y(15.5)} L{X(20)} {Y(20)}")
        elif name == "bell":
            P(f"M{X(6)} {Y(17)} L{X(6)} {Y(11)} Q{X(6)} {Y(5)} {X(12)} {Y(5)} Q{X(18)} {Y(5)} {X(18)} {Y(11)} L{X(18)} {Y(17)} Z M{X(10)} {Y(20)} L{X(14)} {Y(20)}")
        elif name == "back":
            P(f"M{X(19)} {Y(12)} L{X(5)} {Y(12)} M{X(11)} {Y(6)} L{X(5)} {Y(12)} L{X(11)} {Y(18)}")
        elif name == "close":
            P(f"M{X(6)} {Y(6)} L{X(18)} {Y(18)} M{X(18)} {Y(6)} L{X(6)} {Y(18)}")
        elif name == "add":
            P(f"M{X(12)} {Y(5)} L{X(12)} {Y(19)} M{X(5)} {Y(12)} L{X(19)} {Y(12)}")
        elif name == "tune":
            P(f"M{X(4)} {Y(7)} L{X(20)} {Y(7)} M{X(4)} {Y(17)} L{X(20)} {Y(17)}"); self.circle(X(9), Y(7), 2.5 * k, C["surface"], c, 2 * k); self.circle(X(15), Y(17), 2.5 * k, C["surface"], c, 2 * k)
        elif name == "mic":
            self.rect(X(9), Y(3), 6 * k, 11 * k, "none", 3 * k, c, 2 * k); P(f"M{X(5.5)} {Y(11)} Q{X(5.5)} {Y(17.5)} {X(12)} {Y(17.5)} Q{X(18.5)} {Y(17.5)} {X(18.5)} {Y(11)} M{X(12)} {Y(17.5)} L{X(12)} {Y(21)}")
        elif name == "calendar":
            self.rect(X(4), Y(5), 16 * k, 15 * k, "none", 3 * k, c, 2 * k); P(f"M{X(4)} {Y(10)} L{X(20)} {Y(10)} M{X(8)} {Y(3)} L{X(8)} {Y(7)} M{X(16)} {Y(3)} L{X(16)} {Y(7)}")
        elif name == "clock":
            self.circle(X(12), Y(12), 8 * k, "none", c, 2 * k); P(f"M{X(12)} {Y(8)} L{X(12)} {Y(12)} L{X(15)} {Y(14)}")
        elif name == "group":
            self.circle(X(9), Y(8), 3.5 * k, "none", c, 2 * k); P(f"M{X(3)} {Y(19)} Q{X(3)} {Y(13)} {X(9)} {Y(13)} Q{X(15)} {Y(13)} {X(15)} {Y(19)} M{X(16)} {Y(5)} Q{X(19)} {Y(5)} {X(19)} {Y(8)} Q{X(19)} {Y(11)} {X(16)} {Y(11)} M{X(17)} {Y(13.5)} Q{X(21)} {Y(14)} {X(21)} {Y(19)}")
        elif name == "chat":
            P(f"M{X(4)} {Y(5)} L{X(20)} {Y(5)} L{X(20)} {Y(16)} L{X(9)} {Y(16)} L{X(5)} {Y(20)} L{X(5)} {Y(16)} L{X(4)} {Y(16)} Z")
        elif name == "person":
            self.circle(X(12), Y(8), 4 * k, "none", c, 2 * k); P(f"M{X(4)} {Y(20)} Q{X(4)} {Y(14)} {X(12)} {Y(14)} Q{X(20)} {Y(14)} {X(20)} {Y(20)}")
        elif name == "game":
            self.rect(X(2.5), Y(7), 19 * k, 11 * k, "none", 5.5 * k, c, 2 * k); P(f"M{X(7)} {Y(10.5)} L{X(7)} {Y(14.5)} M{X(5)} {Y(12.5)} L{X(9)} {Y(12.5)}"); self.circle(X(16), Y(11), 1.2 * k, c); self.circle(X(18), Y(14), 1.2 * k, c)
        elif name == "chev":
            P(f"M{X(9)} {Y(6)} L{X(15)} {Y(12)} L{X(9)} {Y(18)}")
        elif name == "star":
            self.path(f"M{X(12)} {Y(4)} L{X(14.3)} {Y(9)} L{X(19.6)} {Y(9.4)} L{X(15.5)} {Y(12.8)} L{X(16.8)} {Y(18)} L{X(12)} {Y(15.2)} L{X(7.2)} {Y(18)} L{X(8.5)} {Y(12.8)} L{X(4.4)} {Y(9.4)} L{X(9.7)} {Y(9)} Z", c, 1, c)
        elif name == "check":
            P(f"M{X(5)} {Y(12.5)} L{X(10)} {Y(17)} L{X(19)} {Y(7)}")

    # ---------- компоненти MD3 ----------
    def status(self, dark=False):
        c = C["on_surface"] if not dark else "#FFFFFF"
        self.t(24, 14, "9:41", 14, 600, c); self.rect(self.w - 24 - 56, 16, 56, 14, c, 4, op=0.85)

    def btn(self, x, y, w, label, kind="filled", h=40, state="enabled", icon=None):
        """MD3 Common button. kind: filled | tonal | outlined | text"""
        r = h / 2
        fg = {"filled": C["on_primary"], "tonal": C["on_primary_container"], "outlined": C["primary"], "text": C["primary"]}[kind]
        if kind == "filled":   self.rect(x, y, w, h, C["primary"], r)
        elif kind == "tonal":  self.rect(x, y, w, h, C["primary_container"], r)
        elif kind == "outlined": self.rect(x, y, w, h, "none", r, C["outline"], 1)
        if state == "hovered":  self.rect(x, y, w, h, fg, r, op=0.08)
        if state == "pressed":  self.rect(x, y, w, h, fg, r, op=0.12)
        if state == "focused":
            self.rect(x, y, w, h, fg, r, op=0.10); self.rect(x - 3, y - 3, w + 6, h + 6, "none", r + 3, C["on_surface"], 2)
        if state == "disabled":
            self.it.pop() if kind in ("filled", "tonal", "outlined") else None
            if kind in ("filled", "tonal"): self.rect(x, y, w, h, C["on_surface"], r, op=0.12)
            elif kind == "outlined": self.rect(x, y, w, h, "none", r, C["on_surface"], 1, sop=0.12)
            fg = C["on_surface"]
        op = 0.38 if state == "disabled" else None
        cx = x + w / 2
        if icon:
            tw = len(label) * 7.6; ix = cx - (tw + 26) / 2
            self.ic(icon, ix, y + h / 2 - 9, fg, 18); self.t(ix + 26, y + h / 2 - 7, label, 14, 600, fg, "start", op)
        else:
            self.t(cx, y + h / 2 - 7, label, 14, 600, fg, "middle", op)

    def chip(self, x, y, label, sel=False, state="enabled"):
        w = int((len(label) * 7.4 + (48 if sel else 32) + 7) // 8 * 8)
        if sel: self.rect(x, y, w, 32, C["secondary_container"], 8)
        else:   self.rect(x, y, w, 32, "none", 8, C["outline_variant"], 1)
        if state == "hovered": self.rect(x, y, w, 32, C["on_surface"], 8, op=0.08)
        if state == "pressed": self.rect(x, y, w, 32, C["on_surface"], 8, op=0.12)
        if state == "focused": self.rect(x - 3, y - 3, w + 6, 38, "none", 11, C["on_surface"], 2)
        if state == "disabled": self.it[-1] = self.it[-1].replace('stroke-width="1"', 'stroke-width="1" stroke-opacity="0.12"')
        fg = C["on_secondary_container"] if sel else C["on_surface_variant"]
        tx = x + 16
        if sel: self.ic("check", x + 8, y + 7, fg, 18); tx = x + 32
        self.t(tx, y + 9, label, 13, 600, fg, "start", 0.38 if state == "disabled" else None)
        return w

    def chips(self, x, y, labels, sel=(), gap=8, maxx=None):
        x0 = x; maxx = maxx or self.w - 16
        for i, l in enumerate(labels):
            w = int((len(l) * 7.4 + (48 if i in sel else 32) + 7) // 8 * 8)
            if x + w > maxx and x > x0: x, y = x0, y + 40
            x += self.chip(x, y, l, i in sel) + gap
        return y

    def field(self, x, y, w, label, value, state="enabled", icon=None, h=56, support=None):
        """MD3 Outlined text field"""
        col = {"enabled": C["outline"], "focused": C["primary"], "error": C["error"], "disabled": C["on_surface"]}[state]
        sw = 2 if state in ("focused", "error") else 1
        self.rect(x, y, w, h, "none", 4, col, sw, sop=0.38 if state == "disabled" else None)
        self.rect(x + 12, y - 8, len(label) * 6.6 + 8, 16, C["surface"])
        lc = col if state != "enabled" else C["on_surface_variant"]
        self.t(x + 16, y - 7, label, 12, 500, lc, "start", 0.38 if state == "disabled" else None)
        self.t(x + 16, y + h / 2 - 8, value, 16, 400, C["on_surface"], "start", 0.38 if state == "disabled" else None)
        if icon: self.ic(icon, x + w - 36, y + h / 2 - 12, C["on_surface_variant"])
        if support: self.t(x + 16, y + h + 4, support, 12, 500, C["error"] if state == "error" else C["on_surface_variant"])

    def switch(self, x, y, on=True, disabled=False):
        if on:
            self.rect(x, y, 52, 32, C["primary"] if not disabled else C["on_surface"], 16, op=0.12 if disabled else None)
            self.circle(x + 36, y + 16, 12, C["on_primary"] if not disabled else C["surface"]); self.ic("check", x + 29, y + 9, C["primary"], 14)
        else:
            self.rect(x, y, 52, 32, C["surface_high"], 16, C["outline"] if not disabled else C["on_surface"], 2, sop=0.12 if disabled else None)
            self.circle(x + 16, y + 16, 8, C["outline"] if not disabled else "#C9C6CF")

    def avatar(self, cx, cy, r, initials, bg, fg="#FFFFFF"):
        self.circle(cx, cy, r, bg); self.t(cx, cy - r * 0.42, initials, int(r * 0.8), 700, fg, "middle")

    def navbar(self, active):
        y = self.h - 80; items = [("search", "Пошук"), ("game", "Сесії"), ("group", "Загони"), ("chat", "Чати"), ("person", "Профіль")]
        self.rect(0, y, self.w, 80, C["surface_container"])
        step = self.w / 5
        for i, (ic, l) in enumerate(items):
            cx = step * i + step / 2
            if i == active: self.rect(cx - 32, y + 12, 64, 32, C["secondary_container"], 16)
            self.ic(ic, cx - 12, y + 16, C["on_secondary_container"] if i == active else C["on_surface_variant"])
            self.t(cx, y + 50, l, 12, 700 if i == active else 500, C["on_surface"] if i == active else C["on_surface_variant"], "middle")
        if active == 3: pass
        # бейдж непрочитаних на «Чати»
        self.circle(step * 3 + step / 2 + 12, y + 18, 8, C["error"]); self.t(step * 3 + step / 2 + 12, y + 12, "2", 10, 700, C["on_error"], "middle")

    def game_tag(self, x, y, name, dark=False):
        w = int(len(name) * 7 + 20)
        self.rect(x, y, w, 24, C["on_surface"] if dark else C["primary_container"], 6)
        self.t(x + 10, y + 5, name, 12, 700, C["tertiary"] if dark else C["on_primary_container"])
        return w

    def lobby_card(self, x, y, w, game, title, meta, slots, match, avatars):
        self.rect(x, y, w, 152, C["surface_low"], 12, C["outline_variant"], 1)
        self.game_tag(x + 16, y + 16, game, dark=True)
        self.rect(x + w - 16 - 72, y + 16, 72, 24, C["secondary_container"], 12); self.t(x + w - 16 - 36, y + 21, f"{match}% збіг", 11, 700, C["on_secondary_container"], "middle")
        self.t(x + 16, y + 52, title, 17, 700); self.t(x + 16, y + 78, meta, 13, 400, C["on_surface_variant"])
        for i, (ini, col) in enumerate(avatars):
            self.circle(x + 30 + i * 22, y + 120, 15, C["surface_low"]); self.avatar(x + 30 + i * 22, y + 120, 13, ini, col)
        self.t(x + 30 + len(avatars) * 22 + 4, y + 112, slots, 12, 600, C["on_surface_variant"])
        self.btn(x + w - 16 - 132, y + 100, 132, "Приєднатися", "filled", 40)

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
                f'<title>{escape(self.name)}</title>' + "".join(self.it) + "</svg>")
