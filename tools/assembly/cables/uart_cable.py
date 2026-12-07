#!/usr/bin/env python3
"""Малює схему кабелю UART (контролер шасі <-> Raspberry Pi Power HAT) у SVG для обох мов сайту.

Контролер шасі, Serial Interfaces J5: GND, TX, RX (контакт 1 — GND).
Power HAT, 3-контактний UART: GND, RX, TX (контакт 1 — GND).
TX і RX уже перехрещені в розпіновці плат, тож кабель прямий: контакт 1 <-> 1, 2 <-> 2, 3 <-> 3.
Деталі (гніздо, вилка, провід) спільні з motor_cable.py.

Запуск (з www/):  python3 tools/assembly/cables/uart_cable.py static/img/assembly/wiring
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor_cable import header, plug, text, wire  # noqa: E402

GREY = '#555'
CTRL = ['GND', 'TX', 'RX']
HAT = ['GND', 'RX', 'TX']
FLOW = ['GND — GND', 'TX → RX', 'RX ← TX']

T = {
    'uk': dict(
        ctrl='Контролер шасі', conn='Serial Interfaces · J5', hat='RPi Power HAT', hconn='UART',
        cable='кабель PH2.0 · 3 pin · дві вилки · контакт 1 ↔ 1', pin1='контакт 1',
    ),
    'en': dict(
        ctrl='Chassis controller', conn='Serial Interfaces · J5', hat='RPi Power HAT', hconn='UART',
        cable='PH2.0 · 3 pin cable · two plugs · pin 1 ↔ 1', pin1='pin 1',
    ),
}


def board(x, ys, labels, fill, stroke, title, sub, t):
    """Плата з гніздом PH (контакт 1 угорі) і підписами ліворуч від гнізда."""
    o = [f'<rect x="{x}" y="90" width="220" height="250" rx="8" fill="{fill}" stroke="{stroke}"/>',
         f'<rect x="{x + 12}" y="102" width="196" height="226" rx="3" fill="none" stroke="#fff" '
         'stroke-opacity=".8" stroke-width="1.5"/>']
    HX = x + 108
    h, _ = header(HX, ys, pin1=True)
    o.append(h)
    for s, y in zip(labels, ys):
        o.append(text(HX - 8, y + 5, s, 14, 'end', 'bold', '#fff'))
    o.append(text(HX + 60, ys[0] - 30, '1', 12, 'start', 'bold', '#fff'))
    o.append(text(x + 110, 126, title, 14, 'middle', 'bold', '#fff'))
    o.append(text(x + 110, 314, sub, 11, 'middle', 'bold', '#fff'))
    return ''.join(o)


def draw(lang):
    t = T[lang]
    W, H = 1100, 360
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         '<defs><linearGradient id="plugtop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfaf6"/>'
         '<stop offset="1" stop-color="#ebe8df"/></linearGradient>'
         '<linearGradient id="pluglip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1eee6"/>'
         '<stop offset="1" stop-color="#d6d1c4"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" rx="14" fill="#fff"/>']
    ys = [190, 216, 242]
    o.append(board(20, ys, CTRL, '#1f7f3f', '#0e4d23', t['ctrl'], t['conn'], t))
    o.append(board(860, ys, HAT, '#6a2a9a', '#3d1660', t['hat'], t['hconn'], t))

    PL, PR = 262, 776                                   # вилки: ліва (торець ліворуч), права (торець праворуч)
    for y in ys:
        o.append(wire(f'M{PL + 50},{y} L{PR + 12},{y}', 'grey'))
    o.append(plug(PL, ys, ['grey'] * 3)[0])
    o.append(plug(PR, ys, ['grey'] * 3, mate='right')[0])
    for s, y in zip(FLOW, ys):
        o.append(text(545, y - 8, s, 12, 'middle', 'bold'))
    o.append(text(545, 150, t['cable'], 12, 'middle', fill=GREY))
    o.append('</svg>')
    return '\n'.join(o)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for lang in T:
        p = os.path.join(out, f'uart-cable.{lang}.svg')
        open(p, 'w').write(draw(lang))
        print('written', p)


if __name__ == '__main__':
    main()
