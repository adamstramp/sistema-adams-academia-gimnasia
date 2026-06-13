#!/usr/bin/env python3
"""Genera el plan de pagos de la ampliacion en PDF y PNG de alta calidad."""
from PIL import Image, ImageDraw, ImageFont

# Factor de escala: 2 => ~300 DPI (base disenada a 150 DPI). Sube a 3 para 450 DPI.
SC = 3

def px(v):
    return int(round(v * SC))

# A4 a 150 DPI * SC
W, H = px(1240), px(1754)
MARGIN = px(70)
RED = (184, 0, 46)
DARK = (31, 41, 51)
GRAY = (82, 96, 109)
LINE = (215, 215, 215)
PINK = (251, 227, 233)
GREEN = (47, 133, 98)
LIGHTBG = (245, 247, 250)
WHITE = (255, 255, 255)

F = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(F + name, px(size))

reg  = lambda s: font("LiberationSans-Regular.ttf", s)
bold = lambda s: font("LiberationSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), WHITE)
d = ImageDraw.Draw(img)

def text(x, y, s, fnt, fill=DARK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

y = MARGIN

# ---- Header ----
text(MARGIN, y, "Academia Adams", bold(40), RED); y += px(50)
text(MARGIN, y, "Ampliacion de Area de Piso", bold(28), DARK); y += px(38)
text(MARGIN, y, "Plan de pagos  -  Generado el 13 de junio de 2026", reg(18), GRAY); y += px(40)
d.line([(MARGIN, y), (W - MARGIN, y)], fill=RED, width=px(3)); y += px(30)

def section(title):
    global y
    text(MARGIN, y, title, bold(24), RED); y += px(32)
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RED, width=px(2)); y += px(14)

def draw_row(cols, widths, aligns, fnts, fills, bg=None, h=44):
    global y
    h = px(h)
    x = MARGIN
    if bg:
        d.rectangle([(MARGIN, y), (W - MARGIN, y + h)], fill=bg)
    cy = y + h // 2
    for c, w, a, fn, fl in zip(cols, widths, aligns, fnts, fills):
        if a == "l":
            text(x + px(12), cy, c, fn, fl, anchor="lm")
        else:
            text(x + w - px(12), cy, c, fn, fl, anchor="rm")
        x += w
    d.line([(MARGIN, y + h), (W - MARGIN, y + h)], fill=LINE, width=max(1, px(1)))
    y += h

CW = W - 2 * MARGIN

# ---- 1. Costo total ----
section("1. Costo total del proyecto")
w1 = [px(310), px(600), CW - px(310) - px(600)]
draw_row(["Concepto", "Detalle", "Monto"], w1, ["l","l","r"], [bold(18)]*3, [WHITE]*3, bg=RED, h=42)
draw_row(["Ampliacion de area de piso", "10 tablas, flejes/tornillos, placas de union,", "$40,000.00"],
         w1, ["l","l","r"], [reg(17)]*3, [DARK]*3)
draw_row(["", "200 resortes, flete e instalacion", ""], w1, ["l","l","r"], [reg(17)]*3, [GRAY]*3, h=30)
draw_row(["Matts de 4 cm", "3 piezas x $21,000 c/u", "$63,000.00"], w1, ["l","l","r"], [reg(17)]*3, [DARK]*3)
draw_row(["TOTAL DEL PROYECTO", "", "$103,000.00"], w1, ["l","l","r"],
         [bold(18), reg(17), bold(18)], [RED, DARK, RED], bg=PINK, h=46)
y += px(24)

# ---- 2. Saldo pendiente ----
section("2. Saldo pendiente")
w2 = [CW - px(280), px(280)]
draw_row(["Costo total", "$103,000.00"], w2, ["l","r"], [reg(18)]*2, [DARK]*2)
draw_row(["(-) Transferencia ya realizada", "- $32,000.00"], w2, ["l","r"], [reg(18)]*2, [GREEN]*2)
draw_row(["= SALDO PENDIENTE", "$71,000.00"], w2, ["l","r"], [bold(19)]*2, [RED]*2, bg=PINK, h=46)
y += px(24)

# ---- 3. Esquema de pagos ----
section("3. Esquema de pagos")
w3 = [px(55), px(290), px(250), px(180), CW-px(55)-px(290)-px(250)-px(180)]
draw_row(["#", "Fecha", "Forma de pago", "Monto", "Saldo rest."], w3,
         ["l","l","l","r","r"], [bold(16)]*5, [WHITE]*5, bg=RED, h=40)
rows = [
 ("-", "Ya pagado",            "Transferencia",   "$32,000.00", "$71,000.00", GREEN),
 ("1", "Domingo 14 jun 2026",  "Efectivo",        "$19,000.00", "$52,000.00", DARK),
 ("2", "Lunes 22 jun 2026",    "Transferencia",   "$10,000.00", "$42,000.00", DARK),
 ("3", "5-10 julio 2026",      "Mensualidad 1/6", "$7,000.00",  "$35,000.00", DARK),
 ("4", "5-10 agosto 2026",     "Mensualidad 2/6", "$7,000.00",  "$28,000.00", DARK),
 ("5", "5-10 septiembre 2026", "Mensualidad 3/6", "$7,000.00",  "$21,000.00", DARK),
 ("6", "5-10 octubre 2026",    "Mensualidad 4/6", "$7,000.00",  "$14,000.00", DARK),
 ("7", "5-10 noviembre 2026",  "Mensualidad 5/6", "$7,000.00",  "$7,000.00",  DARK),
 ("8", "5-10 diciembre 2026",  "Mensualidad 6/6", "$7,000.00",  "$0.00",      DARK),
]
for n, fecha, forma, monto, saldo, col in rows:
    draw_row([n, fecha, forma, monto, saldo], w3, ["l","l","l","r","r"], [reg(16)]*5, [col]*5, h=38)
y += px(22)

def box(lines, h):
    global y
    h = px(h)
    d.rectangle([(MARGIN, y), (W - MARGIN, y + h)], fill=LIGHTBG)
    d.rectangle([(MARGIN, y), (MARGIN + px(6), y + h)], fill=RED)
    yy = y + px(16)
    for s, fnt, fill in lines:
        text(MARGIN + px(22), yy, s, fnt, fill); yy += px(30)
    y += h + px(22)

box([
    ("Saldo a financiar despues de los pagos de junio:", reg(17), DARK),
    ("$71,000 - $19,000 (efectivo) - $10,000 (transferencia) = $42,000.00", bold(19), RED),
    ("Mensualidad: $42,000 / 6 = $7,000.00 por mes (julio a diciembre 2026).", reg(17), DARK),
], 118)

# ---- 4. Verificacion ----
section("4. Verificacion")
box([("$32,000 + $19,000 + $10,000 + ($7,000.00 x 6) = $103,000.00  OK", bold(19), GREEN)], 56)

# ---- Footer ----
y = H - MARGIN - px(40)
d.line([(MARGIN, y), (W - MARGIN, y)], fill=LINE, width=max(1, px(1))); y += px(12)
text(MARGIN, y, "Documento informativo del plan de pagos para la ampliacion del area de piso de la Academia Adams.", reg(13), GRAY); y += px(20)
text(MARGIN, y, "Los pagos mensuales se realizaran entre el dia 5 y el dia 10 de cada mes. Sin intereses.", reg(13), GRAY)

base = "/home/user/sistema-adams-academia-gimnasia/Plan_de_pagos_Ampliacion_Adams"
img.save(base + ".png", "PNG")
img.save(base + ".pdf", "PDF", resolution=150.0 * SC)
print(f"Generado a {W}x{H}px (SC={SC}) -> PNG y PDF")
