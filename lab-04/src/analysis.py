"""Squadly — ПР4: накладки для аналізу (гештальт-принципи, Z- та F-патерни)."""
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.join(os.path.dirname(__file__), "..")
F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
S = 2  # PNG експортовано з масштабом 2x

def label(d, x, y, text, color, size=26):
    f = F(size); w = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + w + 20, y + size + 14), 10, fill=color); d.text((x + 10, y + 6), text, font=f, fill="white")

# ---- 1. Гештальт на M1 ----
im = Image.open(f"{D}/export/m1-search.png").convert("RGBA"); ov = Image.new("RGBA", im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
VIO, CY, OR = (109,40,217,255), (8,145,178,255), (217,119,6,255)
def box(x,y,w,h,c,lbl,lx=None,ly=None):
    d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S), 24, outline=c, width=6)
    label(d, (lx if lx is not None else x)*S, (ly if ly is not None else y-22)*S, lbl, c)
box(10,266,370,316,VIO,"Близькість: 2 картки = 1 група «Рекомендовано»",10,232)
box(12,180,330,40,CY,"Подібність: однакові чипи-фільтри",12,146)
box(222,354,140,52,OR,"Подібність: однакові CTA",190,410)
box(12,626,366,84,VIO,"Замкнутість: межа картки обʼєднує вміст",12,716)
Image.alpha_composite(im, ov).convert("RGB").save(f"{D}/export/analysis-gestalt-m1.png")

# ---- 2. Z-патерн на D1 ----
im = Image.open(f"{D}/export/d1-search.png").convert("RGBA"); ov = Image.new("RGBA", im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
pts = [(300,60),(1380,140),(300,330),(1380,420)]
P = [(x*S,y*S) for x,y in pts]
d.line(P, fill=(220,38,38,200), width=14, joint="curve")
for i,(x,y) in enumerate(P):
    d.ellipse((x-34,y-34,x+34,y+34), fill=(220,38,38,230)); d.text((x-12,y-20), str(i+1), font=F(36), fill="white")
label(d, 330*S, 82*S, "1 → заголовок «Знайди свій загін»", (220,38,38,255))
label(d, 900*S, 182*S, "2 → CTA «Знайти загін»", (220,38,38,255))
label(d, 330*S, 352*S, "3 → перша рекомендація", (220,38,38,255))
label(d, 960*S, 450*S, "4 → «Приєднатися»", (220,38,38,255))
Image.alpha_composite(im, ov).convert("RGB").save(f"{D}/export/analysis-z-d1.png")

# ---- 3. F-патерн на D2 ----
im = Image.open(f"{D}/export/d2-results.png").convert("RGBA"); ov = Image.new("RGBA", im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
def band(x,y,w,h): d.rounded_rectangle((x*S,y*S,(x+w)*S,(y+h)*S), 20, fill=(220,38,38,60), outline=(220,38,38,220), width=5)
band(560,100,840,44)     # верхня горизонталь: активні фільтри + сортування
band(650,160,420,40)     # друга горизонталь: назва першого лобі
band(570,150,90,820)     # вертикаль: лівий край списку (теги гри, назви)
label(d, 1080*S, 166*S, "друга горизонталь — назва й збіг", (220,38,38,255))
label(d, 900*S, 64*S, "1 — активні фільтри", (220,38,38,255))
label(d, 680*S, 980*S, "вертикаль: сканування назв уздовж лівого краю", (220,38,38,255))
Image.alpha_composite(im, ov).convert("RGB").save(f"{D}/export/analysis-f-d2.png")
print("ok")
