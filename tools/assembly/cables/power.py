#!/usr/bin/env python3
"""Малює схему живлення (стиль Fritzing/Arduino) у SVG для обох мов сайту.

Акумулятор 2S2P (4×21700, 6.0–8.4 В) -> (+) тумблер -> SPL-82 (вхід); (−) -> SPL-82 (вхід).
Виходи SPL-82: L298N №1 (і від нього перемичкою L298N №2), контролер шасі, Power HAT, один вільний.
На L298N №1 два проводи (від SPL-82 і до L298N №2) обтиснуті в один здвоєний наконечник.

Запуск (з www/):  python3 tools/assembly/cables/power.py static/img/assembly/wiring
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor_cable import text, wire  # noqa: E402

GREY = '#555'
T = {
    'uk': dict(
        bat='Акумулятор 2S2P', bat2='4×21700 · 6.0–8.4 В · з BMS', sw='тумблер', spl='SPL-82', inp='входи', outp='виходи',
        l1='L298N №1', l2='L298N №2', ctrl='Контролер шасі', hat='Power HAT', free='вільний',
        twin='здвоєний наконечник', chain='перемичка до L298N №2', nc='не підключати',
        wire='силіконовий провід 18 AWG, наконечники на кінцях',
    ),
    'en': dict(
        bat='Battery 2S2P', bat2='4×21700 · 6.0–8.4 V · with BMS', sw='toggle switch', spl='SPL-82', inp='inputs', outp='outputs',
        l1='L298N #1', l2='L298N #2', ctrl='Chassis controller', hat='Power HAT', free='spare',
        twin='twin ferrule', chain='jumper to L298N #2', nc='leave unconnected',
        wire='18 AWG silicone wire, ferrules on the ends',
    ),
}


def ferrule(x, y, twin=False):
    """Наконечник, що входить у клемник праворуч від x."""
    w = 26 if twin else 22
    h = 18 if twin else 14
    return (f'<rect x="{x - w}" y="{y - h / 2}" width="{w}" height="{h}" rx="3" fill="#1d1d1d"/>'
            f'<rect x="{x}" y="{y - 3}" width="20" height="6" fill="#c8c8c8" stroke="#777"/>')


def terminal(x, ys, labels, fill='#1e64c8', stroke='#0e3a78', lab_fill='#fff'):
    """Гвинтовий клемник: дроти входять зліва (x), гвинти праворуч, підписи далі праворуч."""
    o = [f'<rect x="{x + 20}" y="{ys[0] - 15}" width="54" height="{ys[-1] - ys[0] + 30}" rx="4" fill="{fill}" '
         f'stroke="{stroke}"/>']
    for y, s in zip(ys, labels):
        o.append(f'<rect x="{x + 20}" y="{y - 6}" width="10" height="12" fill="#0b2347"/>')
        o.append(f'<circle cx="{x + 52}" cy="{y}" r="8" fill="#d9d9d9" stroke="#666"/>'
                 f'<line x1="{x + 46}" y1="{y}" x2="{x + 58}" y2="{y}" stroke="#555" stroke-width="2"/>')
        o.append(text(x + 84, y + 5, s, 13, 'start', 'bold', lab_fill))
    return ''.join(o)


def draw(lang):
    t = T[lang]
    W, H = 1100, 580
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         '<defs><linearGradient id="cell" x1="0" y1="0" x2="1" y2="0">'
         '<stop offset="0" stop-color="#2f6fb0"/><stop offset=".45" stop-color="#5d9bd6"/>'
         '<stop offset="1" stop-color="#204f80"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" rx="14" fill="#fff"/>']

    # --- Акумулятор: 4 елементи 21700 у тримачі
    o.append('<rect x="24" y="170" width="168" height="200" rx="8" fill="#2b2b2b" stroke="#111"/>')
    for i in range(4):
        x = 36 + i * 38
        o.append(f'<rect x="{x}" y="186" width="32" height="168" rx="6" fill="url(#cell)" stroke="#173a5e"/>')
        o.append(f'<rect x="{x + 10}" y="181" width="12" height="6" rx="1" fill="#c8c8c8"/>')
    o.append(text(92, 398, t['bat'], 15, 'middle', 'bold'))
    o.append(text(92, 418, t['bat2'], 12, 'middle', fill=GREY))
    o.append(text(176, 164, '+', 18, 'middle', 'bold', '#d7261e'))
    o.append(text(202, 372, '−', 18, 'middle', 'bold', '#222'))

    # --- SPL-82, вигляд зверху за моделлю Fusion (5 px/мм): широкий блок з 8 виходами (важелі,
    # отвори праворуч), за ним вужчий блок з 2 входами (отвори ліворуч) і два вушка з отворами.
    SX, K = 400, 5
    IXW, OXW = 17.4 * K, 21.6 * K              # глибина вхідного і вихідного блоків
    OX0 = SX + IXW                              # лівий край вихідного блоку
    XO = OX0 + OXW                              # правий край — сюди виходять проводи
    OUTP = [170, 196, 222, 248]
    OUTN = [274, 300, 326, 352]
    CY = (OUTP[0] + OUTN[-1]) / 2
    IN = {'+': CY - 13, '-': CY + 13}
    body = 'fill="#dfe4e8" fill-opacity=".95" stroke="#6f7b86" stroke-width="1.5"'
    for ey in (CY - 47, CY + 47):                                   # вушка
        o.append(f'<rect x="{OX0 - 27}" y="{ey - 12.5}" width="30" height="25" rx="5" {body}/>'
                 f'<circle cx="{OX0 - 12}" cy="{ey}" r="6.5" fill="#fff" stroke="#6f7b86"/>')
    o.append(f'<rect x="{SX}" y="{CY - 34}" width="{IXW + 4}" height="68" rx="3" {body}/>')
    o.append(f'<rect x="{OX0}" y="{OUTP[0] - 13}" width="{OXW}" height="{26 * 8}" rx="3" {body}/>')
    o.append(f'<line x1="{OX0 + 6}" y1="{CY}" x2="{XO - 2}" y2="{CY}" stroke="#6f7b86" stroke-width="1.2"/>')

    def lever(x0, y, length):
        return (f'<rect x="{x0}" y="{y - 7}" width="{length}" height="14" rx="3" fill="#f39a1e" stroke="#a35f00"/>'
                f'<rect x="{x0 + 6}" y="{y - 2}" width="{length - 18}" height="4" rx="1" fill="#fff" opacity=".45"/>')

    for y in OUTP + OUTN:
        o.append(f'<line x1="{OX0 + 4}" y1="{y + 13}" x2="{XO - 4}" y2="{y + 13}" stroke="#b9c1c8"/>')
        o.append(lever(XO - 76, y, 72))
        o.append(f'<circle cx="{XO - 2}" cy="{y}" r="5" fill="#4a535b"/>')      # отвір для проводу
    for y in IN.values():
        o.append(lever(SX + 4, y, 70))
        o.append(f'<circle cx="{SX + 2}" cy="{y}" r="5" fill="#4a535b"/>')
    o.append(text(OX0 + 16, (OUTP[0] + OUTP[-1]) / 2 + 8, '+', 22, 'middle', 'bold', '#d7261e'))
    o.append(text(OX0 + 16, (OUTN[0] + OUTN[-1]) / 2 + 8, '−', 22, 'middle', 'bold', '#222'))
    o.append(text((SX + XO) / 2, OUTP[0] - 26, t['spl'], 15, 'middle', 'bold'))
    o.append(text(SX + 26, CY + 54, t['inp'], 12, 'middle', fill=GREY))
    o.append(text(XO - 38, OUTN[-1] + 34, t['outp'], 12, 'middle', fill=GREY))

    # --- Споживачі праворуч: клемники (дроти входять зліва в x=TX)
    TX = 780
    L1 = [70, 96, 122]          # +12V, GND, +5V
    L2 = [222, 248, 274]
    CT = [372, 398]
    HT = [482, 508]
    o.append('<rect x="790" y="30" width="290" height="120" rx="8" fill="#c0262b" stroke="#7d1418"/>')
    o.append('<rect x="790" y="182" width="290" height="120" rx="8" fill="#c0262b" stroke="#7d1418"/>')
    o.append('<rect x="790" y="340" width="290" height="94" rx="8" fill="#1f7f3f" stroke="#0e4d23"/>')
    o.append('<rect x="790" y="452" width="290" height="88" rx="8" fill="#1d4d8c" stroke="#0f2d55"/>')
    o.append(text(1060, 60, t['l1'], 18, 'end', 'bold', '#fff'))
    o.append(text(1060, 212, t['l2'], 18, 'end', 'bold', '#fff'))
    o.append(text(1060, 370, t['ctrl'], 16, 'end', 'bold', '#fff'))
    o.append(text(1060, 482, t['hat'], 16, 'end', 'bold', '#fff'))
    o.append(terminal(TX, L1, ['+12V', 'GND', '+5V']))
    o.append(terminal(TX, L2, ['+12V', 'GND', '+5V']))
    o.append(terminal(TX, CT, ['+', '−'], '#2a9a4a', '#0e4d23'))
    o.append(terminal(TX, HT, ['+', '−'], '#2a9a4a', '#0e4d23'))
    for ys in (L1, L2):
        o.append(text(1060, ys[2] + 5, t['nc'], 11, 'end', fill='#ffd9d9'))

    # --- Проводи: акумулятор -> тумблер -> SPL-82
    o.append(wire('M176,180 C176,110 230,110 260,110 L300,110', 'red', 7))
    o.append(wire(f'M348,110 L360,110 C384,110 370,{IN["+"]} {SX + 4},{IN["+"]}', 'red', 7))
    o.append(wire(f'M178,360 C190,430 300,430 340,430 C384,430 360,{IN["-"]} {SX + 4},{IN["-"]}', 'black', 7))
    # тумблер
    o.append('<rect x="298" y="94" width="52" height="32" rx="5" fill="#3a3a3a" stroke="#111"/>'
             '<circle cx="324" cy="110" r="10" fill="#9a9a9a" stroke="#555"/>'
             '<line x1="324" y1="110" x2="338" y2="88" stroke="#d0d0d0" stroke-width="5" stroke-linecap="round"/>')
    o.append(text(324, 150, t['sw'], 12, 'middle', fill=GREY))

    # --- SPL-82 -> споживачі
    def run(y0, y1, color, end):
        return wire(f'M{XO - 4},{y0} C{XO + 70},{y0} {end - 110},{y1} {end - 50},{y1} L{end},{y1}', color, 6)

    FE = TX - 6                                        # початок наконечника
    o.append(run(OUTP[0], L1[0], 'red', FE + 8))
    o.append(run(OUTN[0], L1[1], 'black', FE + 8))
    o.append(run(OUTP[1], CT[0], 'red', FE + 8))
    o.append(run(OUTN[1], CT[1], 'black', FE + 8))
    o.append(run(OUTP[2], HT[0], 'red', FE + 8))
    o.append(run(OUTN[2], HT[1], 'black', FE + 8))
    # перемичка: з того ж здвоєного наконечника L298N №1 до L298N №2
    for c, y1, y2, dx in (('red', L1[0], L2[0], 54), ('black', L1[1], L2[1], 34)):
        o.append(wire(f'M{FE + 8},{y1 + 4} C{FE - dx - 40},{y1 + 4} {FE - dx - 40},{y2} {FE - 40},{y2} '
                      f'L{FE + 8},{y2}', c, 6))
    for y in (L1[0], L1[1]):
        o.append(ferrule(TX + 20, y, twin=True))
    for y in L2[:2] + CT + HT:
        o.append(ferrule(TX + 20, y))
    o.append(text(700, 28, t['twin'], 12, 'end', fill=GREY))
    o.append(f'<line x1="704" y1="26" x2="{TX - 8}" y2="60" stroke="{GREY}" stroke-width="1"/>')
    o.append(text(770, 171, t['chain'], 12, 'start', fill=GREY).replace('<text ', '<text stroke="#fff" stroke-width="4" paint-order="stroke" '))
    o.append(text(XO + 24, 456, t['free'], 11, 'start', fill=GREY))
    o.append(f'<line x1="{XO + 22}" y1="450" x2="{XO + 3}" y2="{OUTN[3] + 4}" stroke="{GREY}" stroke-width="1"/>')
    o.append(f'<line x1="{XO + 22}" y1="450" x2="{XO + 3}" y2="{OUTP[3] + 4}" stroke="{GREY}" stroke-width="1"/>')
    o.append(text(300, 520, t['wire'], 13, 'middle', fill=GREY))
    o.append('</svg>')
    return '\n'.join(o)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for lang in T:
        p = os.path.join(out, f'power.{lang}.svg')
        open(p, 'w').write(draw(lang))
        print('written', p)


if __name__ == '__main__':
    main()
