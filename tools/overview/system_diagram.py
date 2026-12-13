#!/usr/bin/env python3
"""Малює функціональну схему KPI Rover у SVG для обох мов сайту: system.<lang>.svg.

Схема відповідає поточній збірці (розділ «Збірка ровера»): акумулятор 2S2P → тумблер → SPL-82 →
L298N ×2, контролер шасі, Power HAT; контролер ↔ Raspberry Pi 5 по UART через Power HAT;
RPLIDAR C1 по USB; ПК по Wi-Fi.

Сайт ужимає рисунок до ширини колонки тексту (~740 px), тому ширина рисунка невелика (1000), а шрифт
великий: 21 px у рисунку ≈ 16 px на сторінці.

Запуск (з www/):  python3 tools/overview/system_diagram.py static/img/overview
"""
import os
import sys

FONT = 'DejaVu Sans, Arial, sans-serif'
POWER = '#d7261e'
SIGNAL = '#1f5fa8'
NET = '#2e8b57'
BOX = '#f2f5f8'
EDGE = '#6f7b86'
INK = '#222'
GREY = '#555'

TITLE = 22      # назва блоку
SUB = 18        # рядки під назвою
LABEL = 17      # підписи ліній
TAG = 14        # мітки ярусів
LINE_H = 22     # крок рядків у блоці

T = {
    'uk': dict(
        battery='Акумулятор 2S2P', battery2='4×21700 · 6.0–8.4 В', battery3='з BMS',
        switch='Тумблер', switch2='MCR13',
        spl='Розподільник', spl2='SPL-82', spl3='2 входи · 8 виходів',
        drivers='2 × L298N', drivers2='драйвери моторів',
        ecu='Контролер шасі', ecu2='STM32F407', ecu3='IMU MPU-6050',
        hat='Power HAT', hat2='5 В через 40-pin',
        rpi='Raspberry Pi 5', rpi2='ROS 2 Jazzy',
        m2='M.2 HAT+ · SSD',
        motors='4 × мотор', motors2='JGB37-520', motors3='з енкодером', motors4='колесо 87 мм',
        lidar='RPLIDAR C1', lidar2='лідар',
        pc='ПК', pc2='RViz, Gazebo, розробка',
        pwm='PWM, F, R', out='OUT1–4', enc='енкодери A/B',
        usb='USB', wifi='Wi-Fi', wifi2='ROS 2',
        l_power='живлення', l_signal='керування й дані', l_net='мережа',
        levels='L1 / L2 / L3 — ярус', ext='зовні',
    ),
    'en': dict(
        battery='Battery 2S2P', battery2='4×21700 · 6.0–8.4 V', battery3='with BMS',
        switch='Switch', switch2='MCR13',
        spl='Splitter', spl2='SPL-82', spl3='2 in · 8 out',
        drivers='2 × L298N', drivers2='motor drivers',
        ecu='Chassis controller', ecu2='STM32F407', ecu3='IMU MPU-6050',
        hat='Power HAT', hat2='5 V via 40-pin',
        rpi='Raspberry Pi 5', rpi2='ROS 2 Jazzy',
        m2='M.2 HAT+ · SSD',
        motors='4 × motor', motors2='JGB37-520', motors3='with encoder', motors4='87 mm wheel',
        lidar='RPLIDAR C1', lidar2='lidar',
        pc='PC', pc2='RViz, Gazebo, development',
        pwm='PWM, F, R', out='OUT1–4', enc='encoders A/B',
        usb='USB', wifi='Wi-Fi', wifi2='ROS 2',
        l_power='power', l_signal='control and data', l_net='network',
        levels='L1 / L2 / L3 — level', ext='external',
    ),
}


def text(x, y, s, size=SUB, bold=False, fill=INK, anchor='middle'):
    w = 'bold' if bold else 'normal'
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'text-anchor="{anchor}" font-weight="{w}" fill="{fill}">{s}</text>')


def box(x, y, w, h, title, *subs, tag=None, fill=BOX):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" '
           f'stroke="{EDGE}" stroke-width="1.5"/>']
    block = TITLE + LINE_H * len(subs)
    top = y + (h - block) / 2
    out.append(text(x + w / 2, top + TITLE - 4, title, TITLE, True))
    for i, line in enumerate(subs):
        out.append(text(x + w / 2, top + TITLE - 4 + LINE_H * (i + 1), line, SUB, fill=GREY))
    if tag:
        out.append(text(x + w - 8, y + 17, tag, TAG, True, EDGE, 'end'))
    return '\n'.join(out)


def line(points, color, arrow_end=True, arrow_start=False, dash=None, width=3):
    pts = ' '.join(f'{x},{y}' for x, y in points)
    m = color.lstrip('#')
    attrs = f'fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"'
    if dash:
        attrs += f' stroke-dasharray="{dash}"'
    if arrow_end:
        attrs += f' marker-end="url(#a{m})"'
    if arrow_start:
        attrs += f' marker-start="url(#s{m})"'
    return f'<polyline points="{pts}" {attrs}/>'


def markers():
    out = []
    for c in (POWER, SIGNAL, NET):
        m = c.lstrip('#')
        out.append(f'<marker id="a{m}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
                   f'markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>')
        out.append(f'<marker id="s{m}" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" '
                   f'markerHeight="6" orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="{c}"/></marker>')
    return '<defs>' + ''.join(out) + '</defs>'


def draw(t):
    W, H = 1000, 810
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         markers(),
         f'<rect width="{W}" height="{H}" rx="14" fill="#fff"/>']

    # Колонки: ліва x 20–230, середня x 340–610, права x 680–980.
    # Живлення
    s.append(line([(250, 70), (298, 70)], POWER))
    s.append(line([(450, 70), (488, 70)], POWER))
    s.append(line([(615, 125), (615, 170)], POWER, arrow_end=False))
    s.append(line([(125, 170), (830, 170)], POWER, arrow_end=False))
    for x in (125, 475, 830):
        s.append(line([(x, 170), (x, 218)], POWER))
    s.append(line([(100, 340), (100, 508)], POWER))
    s.append(text(110, 430, t['out'], LABEL, True, POWER, 'start'))

    # Керування й дані
    s.append(line([(338, 280), (233, 280)], SIGNAL))
    s.append(text(285, 268, t['pwm'], LABEL, True, SIGNAL))
    s.append(line([(230, 570), (500, 570), (500, 342)], SIGNAL))
    s.append(text(365, 560, t['enc'], LABEL, True, SIGNAL))
    s.append(line([(613, 258), (677, 258)], SIGNAL, arrow_start=True))
    s.append(text(645, 246, 'UART', LABEL, True, SIGNAL))
    s.append(line([(830, 508), (830, 452)], SIGNAL, arrow_start=True))
    s.append(text(842, 486, t['usb'], LABEL, True, SIGNAL, 'start'))

    # Мережа: від стека Raspberry Pi вліво і вниз до ПК
    s.append(line([(677, 420), (565, 420), (565, 648)], NET, arrow_start=True, dash='8 6'))
    s.append(text(578, 520, t['wifi'], LABEL, True, NET, 'start'))
    s.append(text(578, 540, t['wifi2'], LABEL, True, NET, 'start'))

    # Блоки
    s.append(box(20, 20, 230, 105, t['battery'], t['battery2'], t['battery3'], tag='L1'))
    s.append(box(300, 30, 150, 80, t['switch'], t['switch2'], tag='L1'))
    s.append(box(490, 20, 250, 105, t['spl'], t['spl2'], t['spl3'], tag='L1'))
    s.append(box(20, 220, 210, 120, t['drivers'], t['drivers2'], tag='L1'))
    s.append(box(340, 220, 270, 120, t['ecu'], t['ecu2'], t['ecu3'], tag='L1'))
    s.append(box(20, 510, 210, 120, t['motors'], t['motors2'], t['motors3'], t['motors4'], tag='L1'))
    s.append(f'<rect x="680" y="220" width="300" height="230" rx="8" fill="#e6ecf2" '
             f'stroke="{EDGE}" stroke-width="1.5"/>')
    s.append(text(972, 237, 'L2', TAG, True, EDGE, 'end'))
    s.append(box(694, 242, 272, 62, t['hat'], t['hat2'], fill='#fff'))
    s.append(box(694, 312, 272, 62, t['rpi'], t['rpi2'], fill='#fff'))
    s.append(box(694, 382, 272, 54, t['m2'], fill='#fff'))
    s.append(box(680, 510, 300, 90, t['lidar'], t['lidar2'], tag='L3'))
    s.append(box(340, 650, 270, 90, t['pc'], t['pc2'], tag=t['ext']))

    # Легенда
    y = 785
    for i, (c, key, dash) in enumerate(((POWER, 'l_power', None), (SIGNAL, 'l_signal', None),
                                        (NET, 'l_net', '8 6'))):
        x = 20 + i * 250
        d = f' stroke-dasharray="{dash}"' if dash else ''
        s.append(f'<line x1="{x}" y1="{y}" x2="{x + 40}" y2="{y}" stroke="{c}" stroke-width="3"{d}/>')
        s.append(text(x + 50, y + 6, t[key], SUB, False, GREY, 'start'))
    s.append(text(980, y + 6, t['levels'], SUB, False, GREY, 'end'))
    s.append('</svg>')
    return '\n'.join(s) + '\n'


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else 'static/img/overview'
    os.makedirs(out, exist_ok=True)
    for lang, t in T.items():
        path = os.path.join(out, f'system.{lang}.svg')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(draw(t))
        print(path)


if __name__ == '__main__':
    main()
