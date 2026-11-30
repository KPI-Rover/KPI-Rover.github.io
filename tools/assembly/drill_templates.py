#!/usr/bin/env python3
"""Генерує PDF-шаблони свердлування фанерних плит KPI Rover (масштаб 1:1, A4 альбомна).

Вхідні дані (data/*.json) вивантажено з Fusion-моделі `KPI-Rover-URDF` скриптом fusion_export.py:
  kpi_plates.json — контури верхньої грані кожної плити (полілінії пазів), мм;
  kpi_tb.json     — кола отворів на верхній і нижній гранях, мм.
Діаметри зводяться до набору свердел DRILLS (2.5, 3, 10, 12 мм), зенкування не показується.

Запуск:  python3 drill_templates.py ../../static/files/kpi-rover-drill-templates.pdf
Потрібно: reportlab, шрифт DejaVuSans.
"""
import json
import math
import os
import sys
from collections import OrderedDict

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/TTF", "/Library/Fonts"]


def register_fonts():
    for d in FONT_DIRS:
        reg, bold = os.path.join(d, "DejaVuSans.ttf"), os.path.join(d, "DejaVuSans-Bold.ttf")
        if os.path.exists(reg):
            pdfmetrics.registerFont(TTFont("F", reg))
            pdfmetrics.registerFont(TTFont("FB", bold if os.path.exists(bold) else reg))
            return
    sys.exit("DejaVuSans.ttf не знайдено")


PLATES = OrderedDict([
    ("Plywood-A5:1", dict(title="Плита L1 (нижня, шасі)", thick="6 мм")),
    ("Plywood-2:1", dict(title="Плита L2 (середня, Raspberry Pi)", thick="3 мм")),
    ("Plywood-3:1", dict(title="Плита L3 (верхня, LiDAR)", thick="3 мм")),
])
PLATE_W, PLATE_H = 210.0, 148.0  # A5, центр плити = (0, 0) у моделі


# Набір свердел: усі діаметри з моделі зводяться до п'яти
DRILLS = (1.0, 2.5, 3.0, 10.0, 12.0)


def snap(d):
    """Діаметр з моделі -> найближче свердло з набору (2.9 і 3.4 -> 3, 6.5 -> 10)."""
    if d < 1.75:
        return 1.0
    if d < 2.75:
        return 2.5
    if d < 5:
        return 3.0
    if d < 11:
        return 10.0
    return 12.0


def load():
    plates = json.load(open(os.path.join(DATA, "kpi_plates.json")))
    tb = json.load(open(os.path.join(DATA, "kpi_tb.json")))
    out = OrderedDict()
    for key in PLATES:
        # Наскрізний діаметр = менше з кіл на верхній і нижній гранях (без фасок/зенковок)
        holes = []
        for x, y, d in tb[key]["top"] + tb[key]["bottom"]:
            h = next((h for h in holes if abs(h["x"] - x) < 0.05 and abs(h["y"] - y) < 0.05), None)
            if h:
                h["raw"] = min(h["raw"], d)
            else:
                holes.append(dict(x=x, y=y, raw=d))
        for h in holes:
            h["d"] = snap(h["raw"])
        slots = []
        for lp in plates[key]["loops"]:
            if not lp["outer"] and lp["polys"]:
                slots.append(lp["polys"])
        out[key] = dict(holes=holes, slots=slots)
    return out


def arc_center(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-6:
        return None
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
    return (ux, uy)


def draw_plate(c, key, meta, data, page_no, pages):
    W, H = landscape(A4)
    ox, oy = (W - PLATE_W * mm) / 2, (H - PLATE_H * mm) / 2 + 2 * mm  # нижній лівий кут плити

    def P(x, y):  # модель (мм, центр плити) -> сторінка
        return ox + (x + PLATE_W / 2) * mm, oy + (y + PLATE_H / 2) * mm

    # Заголовок
    c.setFont("FB", 13)
    c.drawString(12 * mm, H - 10 * mm, f"KPI Rover — шаблон свердлування: {meta['title']}")
    c.setFont("F", 8.5)
    c.drawString(12 * mm, H - 15 * mm,
                 f"Фанера A5 210×148 мм, товщина {meta['thick']}. Друкувати в масштабі 100% "
                 "(«Фактичний розмір», без «Підігнати під сторінку»). Шаблон кладеться на ВЕРХНЮ грань плити.")
    c.drawRightString(W - 12 * mm, H - 10 * mm, f"аркуш {page_no}/{pages}")

    # Контур плити + кутові мітки
    c.setLineWidth(0.4)
    c.setDash(3, 2)
    c.rect(ox, oy, PLATE_W * mm, PLATE_H * mm)
    c.setDash()
    c.setLineWidth(0.6)
    for cx, cy, sx, sy in [(0, 0, 1, 1), (PLATE_W, 0, -1, 1), (0, PLATE_H, 1, -1), (PLATE_W, PLATE_H, -1, -1)]:
        x0, y0 = ox + cx * mm, oy + cy * mm
        c.line(x0 - sx * 6 * mm, y0, x0 + sx * 0 * mm, y0)
        c.line(x0, y0 - sy * 6 * mm, x0, y0)

    # Осі моделі
    c.setFont("F", 7)
    c.setStrokeGray(0.6)
    c.setLineWidth(0.25)
    x0, y0 = P(0, 0)
    c.line(x0 - 4 * mm, y0, x0 + 4 * mm, y0)
    c.line(x0, y0 - 4 * mm, x0, y0 + 4 * mm)
    c.setStrokeGray(0)
    ax, ay = ox + PLATE_W * mm + 4 * mm, oy
    c.setLineWidth(0.5)
    c.line(ax, ay, ax + 12 * mm, ay)
    c.line(ax + 12 * mm, ay, ax + 10 * mm, ay + 1 * mm)
    c.line(ax + 12 * mm, ay, ax + 10 * mm, ay - 1 * mm)
    c.line(ax, ay, ax, ay + 12 * mm)
    c.line(ax, ay + 12 * mm, ax - 1 * mm, ay + 10 * mm)
    c.line(ax, ay + 12 * mm, ax + 1 * mm, ay + 10 * mm)
    c.drawString(ax + 13 * mm, ay - 1 * mm, "X")
    c.drawString(ax - 1 * mm, ay + 13 * mm, "Y")
    c.drawString(ax - 2 * mm, ay - 4 * mm, "осі як у 3D-моделі")

    # Пази / вирізи
    c.setLineWidth(0.5)
    for loop in data["slots"]:
        for poly in loop:
            p = c.beginPath()
            p.moveTo(*P(*poly[0]))
            for pt in poly[1:]:
                p.lineTo(*P(*pt))
            c.drawPath(p, stroke=1, fill=0)

    # Центри дуг пазів: там свердлиться Ø10
    centers = []
    for loop in data["slots"]:
        for poly in loop:
            if len(poly) < 5:
                continue
            cc = arc_center(poly[0], poly[len(poly) // 2], poly[-1])
            if cc and not any(math.dist(cc, q) < 0.5 for q in centers):
                centers.append(cc)
    c.setLineWidth(0.2)
    for cx_, cy_ in centers:
        x, y = P(cx_, cy_)
        c.line(x - 3 * mm, y, x + 3 * mm, y)
        c.line(x, y - 3 * mm, x, y + 3 * mm)

    # Отвори: коло, хрестик для кернера і діаметр поруч
    for h in data["holes"]:
        x, y = P(h["x"], h["y"])
        r = h["d"] / 2 * mm
        c.setLineWidth(0.35)
        c.circle(x, y, r)
        L = max(r + 1.5 * mm, 3 * mm)
        c.setLineWidth(0.2)
        c.line(x - L, y, x + L, y)
        c.line(x, y - L, x, y + L)
        c.setFont("FB", 6.5)
        c.drawString(x + max(r, 1.6 * mm) + 0.6 * mm, y + max(r, 1.6 * mm) - 0.4 * mm, f"{h['d']:g}")

    # Легенда: лише діаметри та кількість
    counts = OrderedDict((d, 0) for d in DRILLS)
    for h in data["holes"]:
        counts[h["d"]] += 1
    lx, ly = 12 * mm, oy - 7 * mm
    c.setFont("FB", 9)
    c.drawString(lx, ly, "Отвори:  " + "    ".join(f"Ø{d:g} — {n} шт." for d, n in counts.items() if n))
    if data["slots"]:
        c.setFont("F", 8)
        c.drawString(lx, ly - 4.5 * mm,
                     "Контур — проріз під проводи: свердлити Ø10 у кожному хрестику всередині, перемички випиляти.")

    # Масштабна лінійка 100 мм
    bx, by = 12 * mm, H - 21 * mm
    c.setLineWidth(0.5)
    c.line(bx, by, bx + 100 * mm, by)
    for i in range(0, 101, 10):
        c.line(bx + i * mm, by, bx + i * mm, by + (2.5 if i % 50 == 0 else 1.5) * mm)
    c.setFont("F", 7)
    c.drawString(bx + 103 * mm, by, "← перевірте лінійкою: рівно 100 мм")

    # Вертикальна лінійка 100 мм ліворуч від плити: перевіряє масштаб по другій осі
    vx, vy = 24 * mm, oy
    c.line(vx, vy, vx, vy + 100 * mm)
    for i in range(0, 101, 10):
        c.line(vx, vy + i * mm, vx - (2.5 if i % 50 == 0 else 1.5) * mm, vy + i * mm)
    c.saveState()
    c.translate(vx - 5.5 * mm, vy + 50 * mm)
    c.rotate(90)
    c.drawCentredString(0, 0, "перевірте лінійкою: рівно 100 мм")
    c.restoreState()


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "kpi-rover-drill-templates.pdf"
    register_fonts()
    data = load()
    c = canvas.Canvas(out, pagesize=landscape(A4))
    c.setTitle("KPI Rover — шаблони свердлування плит")
    c.setAuthor("KPI Rover")
    for i, (k, meta) in enumerate(PLATES.items(), 1):
        draw_plate(c, k, meta, data[k], i, len(PLATES))
        c.showPage()
    c.save()
    print("written", out)


if __name__ == "__main__":
    main()
