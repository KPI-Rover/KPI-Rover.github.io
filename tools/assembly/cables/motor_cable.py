#!/usr/bin/env python3
"""Малює схему кабелю мотора (стиль Fritzing/Arduino) у SVG для обох мов сайту.

Кабель з комплекту мотора JGB37-520 (PH2.0, 6 pin -> голі кінці) розгалужується:
  * M1 / M2 -> підпаяні дроти 15 см з наконечниками -> клемник L298N OUTx;
  * 3.3V / GND / C1 / C2 -> підпаяний перехідник PH2.0 4 pin, 15 см -> роз'єм енкодера J7–J10
    контролера шасі (3.3V, GND, A, B — як на шовкографії плати).
Роз'єми намальовано не вставленими, щоб було видно ключі. Проводи перехідника сірі: сигнал
визначає контакт роз'єму, а не колір.

Запуск (з www/):  python3 tools/assembly/cables/motor_cable.py static/img/assembly/wiring
"""
import os
import sys

COL = {
    'red': '#d7261e', 'white': '#f4f4f0', 'blue': '#1f4fd0', 'green': '#1a9a3a',
    'yellow': '#f2c014', 'black': '#2a2a2a', 'grey': '#b4b4b4',
}
DARK = {'white': '#9a9a9a', 'yellow': '#a07e00', 'black': '#000000', 'grey': '#6e6e6e'}

# Кабель з комплекту: порядок у роз'ємі (з фото) і підпис на платі енкодера
KIT = [('white', 'M1'), ('blue', 'GND'), ('green', 'C2'), ('yellow', 'C1'), ('black', '3.3V'), ('red', 'M2')]
# Доріжки після розгалуження (y), порядок енкодерних = порядок контактів J7: 3.3V, GND, A, B
LANE = {'white': 112, 'red': 140, 'black': 420, 'blue': 446, 'yellow': 472, 'green': 498}
J7 = [('black', '3.3V'), ('blue', 'GND'), ('yellow', 'A'), ('green', 'B')]
SIG = {'white': 'M1', 'red': 'M2', 'black': '3.3V', 'blue': 'GND', 'yellow': 'C1 → A', 'green': 'C2 → B'}

T = {
    'uk': dict(
        motor='Мотор JGB37-520 з енкодером', ph6='PH2.0 · 6 pin',
        solder='пайка + термоусадка', wire='провід 15 см', ferrule='наконечник',
        l298='L298N', out='OUT1 / OUT2', out2='(другий мотор: OUT3 / OUT4)',
        ph4='перехідник PH2.0 · 4 pin · 15 см', ctrl='Контролер шасі', enc='Encoders · J7–J10',
        note='кольори проводів не важливі — '
        'сигнал визначає контакт',
    ),
    'en': dict(
        motor='JGB37-520 motor with encoder', ph6='PH2.0 · 6 pin',
        solder='solder + heat shrink', wire='wire 15 cm', ferrule='ferrule',
        l298='L298N', out='OUT1 / OUT2', out2='(second motor: OUT3 / OUT4)',
        ph4='PH2.0 · 4 pin pigtail · 15 cm', ctrl='Chassis controller', enc='Encoders · J7–J10',
        note='wire colours do not matter — '
        'the pin defines the signal',
    ),
}
GREY = '#555'


def wire(d, color, w=6):
    """Провід у стилі Fritzing: темний контур + колір + відблиск."""
    out = DARK.get(color, '#333')
    return (f'<path d="{d}" fill="none" stroke="{out}" stroke-width="{w + 2.5}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{COL[color]}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.4" '
            f'stroke-linecap="round" transform="translate(0,-1.5)"/>')


def text(x, y, s, size=15, anchor='start', weight='normal', fill='#222'):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    return (f'<text x="{x}" y="{y}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" '
            f'text-anchor="{anchor}" font-weight="{weight}" fill="{fill}">{s}</text>')


def _cavity(x, ys, inset=0):
    """Контур порожнини гнізда PH2.0 (вигляд зверху, як на шовкографії): товсті стінки на кінцях
    правого боку, тонка посередині — порожнина ширша в середині. Це і є ключ."""
    p = ys[1] - ys[0]
    top, bot = ys[0] - 0.9 * p, ys[-1] + 0.9 * p
    xl, xr, xR = x + 7 + inset, x + 43 - inset, x + 36 - inset
    yt, yb, y1, y2 = top + 7 + inset, bot - 7 - inset, ys[0] + 0.5 * p - inset, ys[-1] - 0.5 * p + inset
    pts = [(xl, yt), (xR, yt), (xR, y1), (xr, y1), (xr, y2), (xR, y2), (xR, yb), (xl, yb)]
    return 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + ' Z', top, bot


def header(x, ys, pin1=False, rot180=False):
    """Гніздо PH2.0 на платі, вигляд зверху (обрис як на шовкографії плати контролера)."""
    d, top, bot = _cavity(x, ys)
    p = ys[1] - ys[0]
    o = [f'<rect x="{x}" y="{top}" width="50" height="{bot - top}" rx="1.5" fill="#f3f1e6" stroke="#8d897c" '
         'stroke-width="1.5"/>',
         f'<path d="{d}" fill="#bdb6a2" stroke="#8d897c"/>']
    for a in (x + 20, x + 32):                                   # риски на торцях
        o.append(f'<line x1="{a}" y1="{top}" x2="{a}" y2="{top + 7}" stroke="#8d897c" stroke-width="1.5"/>')
        o.append(f'<line x1="{a}" y1="{bot}" x2="{a}" y2="{bot - 7}" stroke="#8d897c" stroke-width="1.5"/>')
    for a, b in zip(ys, ys[1:]):                                 # ребра між контактами (лівий бік)
        m = (a + b) / 2
        o.append(f'<rect x="{x + 7}" y="{m - 2}" width="9" height="4" fill="#f3f1e6" stroke="#8d897c" '
                 'stroke-width=".8"/>')
    for y in ys:
        o.append(f'<rect x="{x + 22}" y="{y - 3}" width="6" height="6" fill="#c9a43a" stroke="#7a6320"/>')
    if pin1:                                                     # маркер контакту 1
        o.append(f'<path d="M{x + 56},{top + 0.9 * p} L{x + 56},{top - 5} L{x + 38},{top - 5}" fill="none" '
                 'stroke="#fff" stroke-width="2"/>')
    cy = (ys[0] + ys[-1]) / 2
    if rot180:                                                   # гніздо, розвернуте на 180°
        return f'<g transform="rotate(180 {x + 25} {cy})">' + ''.join(o) + '</g>', (x + 10, cy)
    return ''.join(o), (x + 40, cy)


def plug(x, ys, colors, mate='left'):
    """Вилка PH2.0, що лежить на столі (як на фото): світлий корпус, два поздовжні ребра-ключі
    біля крайніх контактів, бортик з боку проводів, з-під нього виходять проводи.
    Малюється в системі «проводи вниз», а потім повертається так, щоб робочий торець дивився
    в бік mate."""
    p, n = ys[1] - ys[0], len(ys)
    W, D, lip = n * p + 0.3 * p, 2.4 * p, 0.55 * p
    # локальні координати: ряд контактів по осі u (0..W), робочий торець v=0, проводи при v>D
    u0 = 0.15 * p
    g = []
    g.append(f'<rect x="{-0.06 * p}" y="{D - lip + 2}" width="{W + 0.12 * p}" height="{lip}" rx="2" '
             'fill="#000" opacity=".12"/>')                                       # тінь
    g.append(f'<rect x="0" y="0" width="{W}" height="{D - lip}" rx="2" fill="url(#plugtop)" stroke="#8f8a7c" '
             'stroke-width="1.2"/>')                                             # верхня площина
    g.append(f'<rect x="{-0.06 * p}" y="{D - lip}" width="{W + 0.12 * p}" height="{lip}" rx="2" fill="url(#pluglip)" '
             'stroke="#8f8a7c" stroke-width="1.2"/>')                            # бортик
    for k in range(1, n):                                                        # ледь помітні межі контактів
        a = u0 + k * p
        g.append(f'<line x1="{a}" y1="3" x2="{a}" y2="{D - lip - 2}" stroke="#d9d5ca" stroke-width="1"/>')
    for a in (u0 + p + 0.1 * p, u0 + (n - 1) * p - 0.1 * p):                    # ребра-ключі
        g.append(f'<rect x="{a - 0.16 * p}" y="0" width="{0.32 * p}" height="{D - lip}" fill="#fbfaf6" '
                 'stroke="#a19c8e" stroke-width="1"/>'
                 f'<line x1="{a + 0.16 * p}" y1="1" x2="{a + 0.16 * p}" y2="{D - lip - 1}" stroke="#8f8a7c" '
                 'stroke-width="1.5"/>')
    # поворот: вісь u -> вниз по y (контакт 1 угорі), робочий торець -> до mate
    ytop = ys[0] - 0.5 * p - u0
    if mate == 'left':        # торець ліворуч, проводи праворуч: (u,v) -> (x+v, ytop+u)
        tr = f'matrix(0,1,1,0,{x},{ytop})'
        key = (x + (D - lip) / 2, ys[0] + 0.6 * p)
    else:                     # торець праворуч, проводи ліворуч: (u,v) -> (x+D-v, ytop+u)
        tr = f'matrix(0,1,-1,0,{x + D},{ytop})'
        key = (x + D - (D - lip) / 2, ys[0] + 0.6 * p)
    return f'<g transform="{tr}">' + ''.join(g) + '</g>', key


def draw(lang):
    t = T[lang]
    W, H = 1100, 600
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         '<defs><linearGradient id="can" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#e8e8e8"/><stop offset=".45" stop-color="#bdbdbd"/>'
         '<stop offset="1" stop-color="#8a8a8a"/></linearGradient>'
         '<linearGradient id="gear" x1="0" y1="0" x2="0" y2="1">'
         '<stop offset="0" stop-color="#d9c27a"/><stop offset=".5" stop-color="#b89a45"/>'
         '<stop offset="1" stop-color="#8c7330"/></linearGradient>'
         '<linearGradient id="plugtop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfaf6"/>'
         '<stop offset="1" stop-color="#ebe8df"/></linearGradient>'
         '<linearGradient id="pluglip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1eee6"/>'
         '<stop offset="1" stop-color="#d6d1c4"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" rx="14" fill="#fff"/>']

    # --- Мотор: вал, редуктор, корпус, плата енкодера з гніздом PH2.0 6 pin
    CY = 300
    o.append(f'<rect x="14" y="{CY - 8}" width="36" height="16" rx="3" fill="#cfcfcf" stroke="#666"/>')
    o.append(f'<rect x="48" y="{CY - 44}" width="64" height="88" rx="6" fill="url(#gear)" stroke="#6b5520"/>')
    o.append(f'<rect x="110" y="{CY - 52}" width="140" height="104" rx="10" fill="url(#can)" stroke="#555"/>')
    for x in (134, 226):
        o.append(f'<rect x="{x}" y="{CY - 52}" width="6" height="104" fill="#9a9a9a" opacity=".6"/>')
    o.append(f'<rect x="236" y="{CY - 96}" width="106" height="192" rx="5" fill="#1d7a3c" stroke="#0e4d23"/>')
    mys = [CY - 55 + i * 22 for i in range(6)]
    h, mkey = header(282, mys, rot180=True)
    o.append(h)
    for (c, lab), y in zip(KIT, mys):
        o.append(text(277, y + 4, lab, 10, 'end', 'bold', '#fff'))
    o.append(text(150, CY + 160, t['motor'], 15, 'middle', 'bold'))
    o.append(text(290, CY - 104, t['ph6'], 12, 'middle', fill=GREY))

    # --- Вилка кабелю з комплекту, не вставлена
    PX = 392
    p6, pkey = plug(PX, mys, [c for c, _ in KIT])

    # --- Кабель з комплекту: від вилки до точок пайки
    SPL = 630
    for c, _ in KIT:
        y0, y1 = mys[[k for k, _ in KIT].index(c)], LANE[c]
        o.append(wire(f'M{PX + 46},{y0} C520,{y0} 480,{y1} 560,{y1} L{SPL},{y1}', c))
    o.append(p6)
    for c in LANE:
        o.append(text(585, LANE[c] - 8, SIG[c], 12, 'middle', 'bold'))

    # --- Нові дроти після пайки
    END_P, END_E = 868, 790
    o.append(wire(f'M{SPL + 10},{LANE["red"]} L{END_P},{LANE["red"]}', 'red'))
    o.append(wire(f'M{SPL + 10},{LANE["white"]} L{END_P},{LANE["white"]}', 'white'))
    for c, _ in J7:
        o.append(wire(f'M{SPL + 10},{LANE[c]} L{END_E + 8},{LANE[c]}', 'grey'))
    for c in LANE:
        y = LANE[c]
        o.append(f'<rect x="{SPL - 22}" y="{y - 8}" width="54" height="16" rx="6" fill="#333" fill-opacity=".55" '
                 'stroke="#111" stroke-width="1"/>')
        o.append(f'<circle cx="{SPL + 5}" cy="{y}" r="3" fill="#c9c9c9"/>')
    o.append(text(SPL + 5, 84, t['solder'], 12, 'middle', fill=GREY))
    o.append(text(SPL + 5, 530, t['solder'], 12, 'middle', fill=GREY))

    # --- Живлення: наконечники і клемник L298N
    o.append(text(760, 100, t['wire'], 12, 'middle', fill=GREY))
    for c in ('red', 'white'):
        y = LANE[c]
        o.append(f'<rect x="{END_P - 2}" y="{y - 7}" width="22" height="14" rx="3" fill="#1d1d1d"/>')
        o.append(f'<rect x="{END_P + 20}" y="{y - 3}" width="26" height="6" fill="#c8c8c8" stroke="#777"/>')
    o.append(text(924, 176, t['ferrule'], 12, 'end', fill=GREY))
    o.append('<rect x="930" y="52" width="160" height="150" rx="8" fill="#c0262b" stroke="#7d1418"/>')
    o.append('<rect x="912" y="96" width="54" height="60" rx="4" fill="#1e64c8" stroke="#0e3a78"/>')
    for c in ('red', 'white'):
        y = LANE[c]
        o.append(f'<rect x="912" y="{y - 6}" width="10" height="12" fill="#0b2347"/>')
        o.append(f'<circle cx="944" cy="{y}" r="8" fill="#d9d9d9" stroke="#666"/>'
                 f'<line x1="938" y1="{y}" x2="950" y2="{y}" stroke="#555" stroke-width="2"/>')
    o.append(text(1030, 86, t['l298'], 20, 'middle', 'bold', '#fff'))
    o.append(text(1030, 186, t['out'], 14, 'middle', 'bold', '#fff'))
    o.append(text(1090, 224, t['out2'], 11, 'end', fill=GREY))

    # --- Енкодер: вилка перехідника PH2.0 4 pin (не вставлена) і гніздо J7 контролера
    eys = [LANE[c] for c, _ in J7]
    p, pkey = plug(END_E, eys, ['grey'] * 4, mate='right')
    o.append(p)
    o.append(text(700, 400, t['ph4'], 12, 'middle', fill=GREY))
    o.append('<rect x="870" y="330" width="220" height="250" rx="8" fill="#1f7f3f" stroke="#0e4d23"/>')
    o.append('<rect x="882" y="342" width="196" height="218" rx="3" fill="none" stroke="#e8f3ea" stroke-width="1.5"/>')
    HX = 950
    h, hkey = header(HX, eys, pin1=True)
    o.append(h)
    for (c, lab), y in zip(J7, eys):
        o.append(text(HX - 8, y + 5, lab, 14, 'end', 'bold', '#fff'))
    o.append(f'<text x="{HX + 72}" y="{(eys[0] + eys[-1]) / 2}" font-family="DejaVu Sans, Arial, sans-serif" '
             f'font-size="15" font-weight="bold" fill="#fff" text-anchor="middle" '
             f'transform="rotate(-90 {HX + 72} {(eys[0] + eys[-1]) / 2})">J7</text>')
    o.append(text(980, 562, t['enc'], 13, 'middle', 'bold', '#fff'))
    o.append(text(980, 366, t['ctrl'], 13, 'middle', 'bold', '#fff'))
    o.append(text(HX + 60, 390, '1', 12, 'start', 'bold', '#fff'))
    o.append(text(SPL + 5, 580, t['note'], 13, 'middle', 'bold', '#b03a00'))
    o.append('</svg>')
    return '\n'.join(o)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for lang in T:
        p = os.path.join(out, f'motor-cable.{lang}.svg')
        open(p, 'w').write(draw(lang))
        print('written', p)


if __name__ == '__main__':
    main()
