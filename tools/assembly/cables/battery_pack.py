#!/usr/bin/env python3
"""Малює схеми збирання акумулятора 2S2P (стиль Fritzing/Arduino) у SVG для обох мов сайту:

  welding.<lang>.svg — розкладка елементів (як у моделі Fusion) і нікелеві шини для зварювання;
  bms.<lang>.svg     — підключення плати BMS 2S і роз'єму XT60.

Розкладка з моделі: 4 елементи 21700 лежать уздовж осі X; елементи 1–2 — плюсом ліворуч,
3–4 — плюсом праворуч. Ліворуч: шина B+ (плюси 1–2) і шина B− (мінуси 3–4); праворуч — одна
шина BM через усі чотири елементи (послідовне з'єднання двох паралельних пар).

Запуск (з www/):  python3 tools/assembly/cables/battery_pack.py static/img/assembly/battery
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor_cable import text, wire  # noqa: E402

GREY = '#555'
POS = ['L', 'L', 'R', 'R']                 # де плюс у елементів 1..4 (L — ліворуч, R — праворуч)
CY = [130, 230, 330, 430]                  # центри елементів на рисунку
R = 46                                     # радіус торця 21700 у масштабі рисунка (~4.4 px/мм)

T = {
    'uk': dict(
        left='лівий торець', right='правий торець', top='вигляд зверху', cell='елемент',
        ring='ізоляційне кільце на «+»', strip='нікелева шина', spots='точки зварювання',
        bp='B+ (8.4 В)', bm='BM (4.2 В)', bn='B− (0 В)', series='послідовне з’єднання',
        par1='паралельна пара 1', par2='паралельна пара 2',
        bms='BMS 2S', xt='XT60 (мама)', to='до ровера: XT60 (тато) → тумблер → SPL-82',
        balance='тонкий провід', p_note='якщо на платі немає P+, плюс беруть із B+',
        pack='акумулятор 2S2P',
    ),
    'en': dict(
        left='left end', right='right end', top='top view', cell='cell',
        ring='insulating ring on "+"', strip='nickel strip', spots='weld spots',
        bp='B+ (8.4 V)', bm='BM (4.2 V)', bn='B− (0 V)', series='series link',
        par1='parallel pair 1', par2='parallel pair 2',
        bms='2S BMS', xt='XT60 (female)', to='to the rover: XT60 (male) → switch → SPL-82',
        balance='thin wire', p_note='if the board has no P+, take plus from B+',
        pack='2S2P battery',
    ),
}
DEFS = ('<defs><linearGradient id="wrap" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#1f7a5a"/><stop offset=".45" stop-color="#3fae86"/>'
        '<stop offset="1" stop-color="#145a41"/></linearGradient>'
        '<radialGradient id="cap" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#f2f2f2"/>'
        '<stop offset="1" stop-color="#a9a9a9"/></radialGradient></defs>')


def end_view(cx, side, t):
    """Торець пакета: 4 кола елементів, ізоляційні кільця на плюсах, нікелеві шини з точками."""
    o = []
    for i, y in enumerate(CY):
        plus = POS[i] == side
        o.append(f'<circle cx="{cx}" cy="{y}" r="{R}" fill="url(#cap)" stroke="#555" stroke-width="1.5"/>')
        if plus:
            o.append(f'<circle cx="{cx}" cy="{y}" r="{R - 4}" fill="none" stroke="#c8a46a" stroke-width="12"/>')
            o.append(f'<circle cx="{cx}" cy="{y}" r="15" fill="#e6e6e6" stroke="#777" stroke-width="1.5"/>')
        o.append(text(cx + R + 8, y - R + 16, '+' if plus else '−', 18, 'start', 'bold',
                      '#d7261e' if plus else '#222'))
    if side == 'L':
        groups = [((0, 1), 'bp', '#d7261e'), ((2, 3), 'bn', '#222')]
    else:
        groups = [((0, 1, 2, 3), 'bm', '#1a6fd0')]
    for idx, key, col in groups:
        y0, y1 = CY[idx[0]], CY[idx[-1]]
        o.append(f'<rect x="{cx - 9}" y="{y0 - 18}" width="18" height="{y1 - y0 + 36}" rx="3" fill="#c7cbd0" '
                 'stroke="#7c838a" stroke-width="1.2" opacity=".95"/>')
        for i in idx:
            for dy in (-7, 7):
                o.append(f'<circle cx="{cx - 4}" cy="{CY[i] + dy}" r="2.2" fill="#555"/>'
                         f'<circle cx="{cx + 4}" cy="{CY[i] + dy}" r="2.2" fill="#555"/>')
        ly = (y0 + y1) / 2
        tx = cx - R - 14 if side == 'L' else cx + R + 14
        o.append(text(tx, ly + 5, t[key], 14, 'end' if side == 'L' else 'start', 'bold', col))
    o.append(text(cx, 50, t['left'] if side == 'L' else t['right'], 13, 'middle', fill=GREY))
    return ''.join(o)


def pack_view(t):
    """Спільна основа рисунків: обидва торці й вигляд зверху з нікелевими шинами."""
    o = []
    o.append(end_view(170, 'L', t))
    o.append(end_view(930, 'R', t))
    # вигляд зверху
    X0, X1 = 300, 800
    for i, y in enumerate(CY):
        o.append(f'<rect x="{X0}" y="{y - R}" width="{X1 - X0}" height="{2 * R}" rx="10" fill="url(#wrap)" '
                 'stroke="#0f4532" stroke-width="1.5"/>')
        px = X0 - 6 if POS[i] == 'L' else X1
        o.append(f'<rect x="{px}" y="{y - 14}" width="6" height="28" rx="2" fill="#d9d9d9" stroke="#777"/>')
        o.append(text(X0 + 26 if POS[i] == 'L' else X1 - 26, y + 9, '+', 26, 'middle', 'bold', '#fff'))
        o.append(text(X1 - 26 if POS[i] == 'L' else X0 + 26, y + 9, '−', 26, 'middle', 'bold', '#fff'))
        o.append(text((X0 + X1) / 2, y + 6, f"{t['cell']} {i + 1} · 21700", 14, 'middle', 'bold', '#fff'))
    for x, (a, b), col in ((X0 - 12, (0, 1), '#d7261e'), (X0 - 12, (2, 3), '#222'), (X1 + 6, (0, 3), '#1a6fd0')):
        o.append(f'<rect x="{x}" y="{CY[a] - 30}" width="8" height="{CY[b] - CY[a] + 60}" rx="2" fill="#c7cbd0" '
                 f'stroke="{col}" stroke-width="2"/>')
    o.append(text((X0 + X1) / 2, 50, t['top'], 13, 'middle', fill=GREY))
    return ''.join(o)


def welding(lang):
    t = T[lang]
    W, H = 1100, 600
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', DEFS,
         f'<rect width="{W}" height="{H}" rx="14" fill="#fff"/>']
    o.append(pack_view(t))
    # легенда
    lx, ly = 300, 548
    o.append(f'<circle cx="{lx}" cy="{ly}" r="10" fill="none" stroke="#c8a46a" stroke-width="6"/>')
    o.append(text(lx + 20, ly + 5, t['ring'], 13, 'start'))
    o.append(f'<rect x="{lx + 250}" y="{ly - 9}" width="40" height="18" rx="3" fill="#c7cbd0" stroke="#7c838a"/>')
    o.append(text(lx + 300, ly + 5, t['strip'], 13, 'start'))
    o.append(f'<circle cx="{lx + 450}" cy="{ly}" r="2.5" fill="#555"/><circle cx="{lx + 458}" cy="{ly}" r="2.5" '
             'fill="#555"/>')
    o.append(text(lx + 472, ly + 5, t['spots'], 13, 'start'))
    o.append('</svg>')
    return '\n'.join(o)


def xt60(x, yp, yn, t):
    """XT60 «мама», що лежить на столі (вигляд зверху): проводи заходять зліва в чашки під
    термоусадкою, ззаду фланець, спереду корпус з рифленням і відлитими «+» / «−»."""
    yc = (yp + yn) / 2
    o = []
    for y in (yp, yn):                                           # термоусадка на чашках
        o.append(f'<rect x="{x - 34}" y="{y - 8}" width="40" height="16" rx="4" fill="#1d1d1d"/>')
    o.append(f'<rect x="{x}" y="{yc - 41}" width="22" height="82" rx="4" fill="url(#xtg)" stroke="#9a7600" '
             'stroke-width="1.5"/>')                                # фланець
    o.append(f'<path d="M{x + 20},{yc - 38} H{x + 76} a8,8 0 0 1 8,8 V{yc + 30} a8,8 0 0 1 -8,8 H{x + 20} Z" '
             'fill="url(#xtg)" stroke="#9a7600" stroke-width="1.5"/>')   # корпус
    for k in range(4):                                           # рифлення
        xx = x + 32 + k * 7
        o.append(f'<line x1="{xx}" y1="{yc - 30}" x2="{xx}" y2="{yc + 30}" stroke="#c99a00" stroke-width="2"/>')
    o.append(f'<line x1="{x + 22}" y1="{yc}" x2="{x + 82}" y2="{yc}" stroke="#c99a00" stroke-width="1"/>')
    o.append(text(x + 70, yp + 6, '+', 17, 'middle', 'bold', '#7a5200'))
    o.append(text(x + 70, yn + 6, '−', 17, 'middle', 'bold', '#7a5200'))
    return ''.join(o)


def bms(lang):
    t = T[lang]
    W, H = 1100, 860
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         DEFS.replace('</defs>', '<linearGradient id="xtg" x1="0" y1="0" x2="0" y2="1">'
                      '<stop offset="0" stop-color="#ffd84a"/><stop offset=".5" stop-color="#f2c014"/>'
                      '<stop offset="1" stop-color="#d9a800"/></linearGradient></defs>'),
         f'<rect width="{W}" height="{H}" rx="14" fill="#fff"/>']
    o.append(pack_view(t))
    # BMS: зліва B−, BM, B+; справа P−, P+
    BX, BY = 420, 630
    o.append(f'<rect x="{BX}" y="{BY}" width="180" height="170" rx="6" fill="#1d4f91" stroke="#0f2d55"/>')
    o.append(text(BX + 90, BY + 26, t['bms'], 16, 'middle', 'bold', '#fff'))
    pads = {'B-': 670, 'BM': 715, 'B+': 760, 'P-': 670, 'P+': 760}
    for k, y in pads.items():
        x = BX if k[0] == 'B' else BX + 160
        o.append(f'<rect x="{x}" y="{y - 9}" width="20" height="18" rx="2" fill="#d4b04a" stroke="#8a6d1e"/>')
        lab = k.replace('-', '−')
        o.append(text(x + 30 if k[0] == 'B' else x - 10, y + 5, lab, 13, 'start' if k[0] == 'B' else 'end',
                      'bold', '#fff'))
    # проводи від шин (торці пакета) до BMS
    o.append(wire(f'M170,{CY[3] + 28} V670 H{BX + 10}', 'black', 7))
    o.append(wire(f'M170,{CY[0] - 28} V70 H40 V760 H{BX + 10}', 'red', 7))
    o.append(wire(f'M930,{CY[3] + 28} V600 H380 V715 H{BX + 10}', 'white', 3))
    o.append(text(650, 592, t['balance'], 11, 'middle', fill=GREY))
    # BMS -> XT60
    XX, YN, YP = 760, 692, 728
    o.append(wire(f'M{BX + 170},670 C{BX + 230},670 {XX - 90},{YN} {XX - 30},{YN}', 'black', 7))
    o.append(wire(f'M{BX + 170},760 C{BX + 230},760 {XX - 90},{YP} {XX - 30},{YP}', 'red', 7))
    o.append(xt60(XX, YP, YN, t))
    o.append(text(XX + 40, YN - 52, t['xt'], 14, 'middle', 'bold'))
    o.append(text(XX + 40, YP + 70, t['to'], 12, 'middle', fill=GREY))
    o.append(text(BX + 90, 830, t['p_note'], 12, 'middle', fill=GREY))
    o.append('</svg>')
    return '\n'.join(o)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for lang in T:
        for name, fn in (('welding', welding), ('bms', bms)):
            p = os.path.join(out, f'{name}.{lang}.svg')
            open(p, 'w').write(fn(lang))
            print('written', p)


if __name__ == '__main__':
    main()
