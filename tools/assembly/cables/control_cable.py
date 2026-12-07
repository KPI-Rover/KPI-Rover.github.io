#!/usr/bin/env python3
"""Малює схему кабелю керування мотором (контролер шасі -> L298N) у SVG для обох мов сайту.

Роз'єм Motors Control (J12, J13, J17, J16) на контролері: PWM, F, R, GND (контакт 1 — PWM).
На рисунку гніздо розвернуте на 180°: контакт 1 (PWM) унизу.
Кабель: готовий перехідник PH2.0 4 pin, 15 см, без пайки: на кінцях PWM, F, R обтиснуті роз'єми Dupont
(мама) на штирі ENA, IN1, IN2 модуля L298N, на GND — наконечник у гвинтовий клемник GND.
Деталі (гніздо, вилка, провід) спільні з motor_cable.py.

Запуск (з www/):  python3 tools/assembly/cables/control_cable.py static/img/assembly/wiring
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor_cable import header, plug, text, wire  # noqa: E402

GREY = '#555'
SIGS = ['GND', 'R', 'F', 'PWM']                              # зверху вниз: гніздо розвернуте, контакт 1 (PWM) унизу
PINS = ['ENA', 'IN1', 'IN2', 'IN3', 'IN4', 'ENB']
TERM = ['+12V', 'GND', '+5V']
TO = {'PWM': ('pin', 'ENA'), 'F': ('pin', 'IN1'), 'R': ('pin', 'IN2'), 'GND': ('term', 'GND')}

T = {
    'uk': dict(
        ctrl='Контролер шасі', conn='Motors Control · J12, J13, J17, J16', ph4='перехідник PH2.0 · 4 pin · 15 см',
        dupont='Dupont (мама), обтиснути', ferrule='наконечник, обтиснути', jumper='перемичку ENA зняти',
        out2='(другий мотор: ENB, IN3, IN4)', note='кольори проводів не важливі — сигнал визначає контакт',
    ),
    'en': dict(
        ctrl='Chassis controller', conn='Motors Control · J12, J13, J17, J16', ph4='PH2.0 · 4 pin pigtail · 15 cm',
        dupont='Dupont (female), crimped', ferrule='ferrule, crimped', jumper='remove the ENA jumper',
        out2='(second motor: ENB, IN3, IN4)', note='wire colours do not matter — the pin defines the signal',
    ),
}


def draw(lang):
    t = T[lang]
    W, H = 1100, 440
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         '<defs><linearGradient id="plugtop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfaf6"/>'
         '<stop offset="1" stop-color="#ebe8df"/></linearGradient>'
         '<linearGradient id="pluglip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1eee6"/>'
         '<stop offset="1" stop-color="#d6d1c4"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" rx="14" fill="#fff"/>']

    # --- Контролер шасі з гніздом J12 (контакт 1 — PWM, угорі)
    ys = [170, 196, 222, 248]
    o.append('<rect x="20" y="70" width="210" height="290" rx="8" fill="#1f7f3f" stroke="#0e4d23"/>')
    o.append('<rect x="32" y="82" width="186" height="266" rx="3" fill="none" stroke="#e8f3ea" stroke-width="1.5"/>')
    HX = 118
    h, _ = header(HX, ys, pin1=True, rot180=True)              # гніздо разом з маркером розвернуте на 180°
    o.append(h)
    for s, y in zip(SIGS, ys):
        o.append(text(HX - 8, y + 5, s, 14, 'end', 'bold', '#fff'))
    cy = (ys[0] + ys[-1]) / 2
    o.append(f'<text x="{HX + 72}" y="{cy}" font-family="DejaVu Sans, Arial, sans-serif" font-size="15" '
             f'font-weight="bold" fill="#fff" text-anchor="middle" transform="rotate(-90 {HX + 72} {cy})">J12</text>')
    o.append(text(HX - 10, ys[-1] + 38, '1', 12, 'end', 'bold', '#fff'))
    o.append(text(125, 106, t['ctrl'], 13, 'middle', 'bold', '#fff'))
    o.append(text(125, 336, t['conn'], 10, 'middle', 'bold', '#fff'))

    # --- L298N: як на модулі — на одному краю клемник живлення, за ним гребінка ENA..ENB
    o.append('<rect x="760" y="60" width="320" height="340" rx="8" fill="#c0262b" stroke="#7d1418"/>')
    o.append(text(1000, 110, 'L298N', 22, 'middle', 'bold', '#fff'))
    py = {p: 234 + i * 26 for i, p in enumerate(PINS)}
    o.append(f'<rect x="792" y="{py["ENA"] - 12}" width="16" height="{26 * 6 - 2}" rx="2" fill="#1d1d1d"/>')
    for p, y in py.items():
        o.append(f'<line x1="776" y1="{y}" x2="800" y2="{y}" stroke="#c9a43a" stroke-width="4"/>')
        o.append(text(816, y + 5, p, 13, 'start', 'bold', '#fff'))
    # перемичка ENA знята — лежить окремо
    o.append(f'<rect x="900" y="{py["ENA"] - 9}" width="14" height="30" rx="2" fill="#1d1d1d"/>')
    o.append(f'<line x1="890" y1="{py["ENA"] + 6}" x2="870" y2="{py["ENA"] + 6}" stroke="#fff" stroke-width="1.5" '
             'stroke-dasharray="3 3"/>')
    o.append(text(922, py['ENA'] + 10, t['jumper'], 12, 'start', fill='#fff'))
    o.append(text(1068, 390, t['out2'], 12, 'end', fill='#fff'))
    ty = {s: 136 + i * 26 for i, s in enumerate(TERM)}
    o.append(f'<rect x="772" y="{ty["+12V"] - 15}" width="54" height="{26 * 3 + 4}" rx="4" fill="#1e64c8" '
             'stroke="#0e3a78"/>')
    for s, y in ty.items():
        o.append(f'<rect x="772" y="{y - 6}" width="10" height="12" fill="#0b2347"/>')
        o.append(f'<circle cx="804" cy="{y}" r="8" fill="#d9d9d9" stroke="#666"/>'
                 f'<line x1="798" y1="{y}" x2="810" y2="{y}" stroke="#555" stroke-width="2"/>')
        o.append(text(836, y + 5, s, 13, 'start', 'bold', '#fff'))

    # --- Перехідник PH2.0 4 pin (не вставлений); на кінцях обтиснуті Dupont (мама) і наконечник GND
    PX, SPL = 250, 520
    for s, y in zip(SIGS, ys):
        o.append(text(420, y - 8, s, 12, 'middle', 'bold'))
    o.append(text(405, 140, t['ph4'], 12, 'middle', fill=GREY))
    for s, y in zip(SIGS, ys):
        kind, dst = TO[s]
        if kind == 'pin':
            y1, x1 = py[dst], 740
        else:
            y1, x1 = ty[dst], 740
        o.append(wire(f'M{PX + 50},{y} L{SPL},{y} C{SPL + 110},{y} {x1 - 120},{y1} {x1 - 40},{y1} L{x1},{y1}', 'grey'))
    o.append(plug(PX, ys, ['grey'] * 4)[0])
    for s in ('PWM', 'F', 'R'):                                     # корпуси Dupont на штирях
        y = py[TO[s][1]]
        o.append(f'<rect x="736" y="{y - 7}" width="42" height="14" rx="2" fill="#1d1d1d"/>'
                 f'<rect x="740" y="{y - 3}" width="10" height="6" fill="#555"/>')
    o.append(text(728, py['ENA'] - 16, t['dupont'], 12, 'end', fill=GREY))
    y = ty['GND']                                                   # наконечник у клемник GND
    o.append(f'<rect x="734" y="{y - 7}" width="22" height="14" rx="3" fill="#1d1d1d"/>'
             f'<rect x="756" y="{y - 3}" width="22" height="6" fill="#c8c8c8" stroke="#777"/>')
    o.append(text(752, y - 14, t['ferrule'], 12, 'end', fill=GREY))
    o.append(text(SPL, 420, t['note'], 13, 'middle', 'bold', '#b03a00'))
    o.append('</svg>')
    return '\n'.join(o)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for lang in T:
        p = os.path.join(out, f'control-cable.{lang}.svg')
        open(p, 'w').write(draw(lang))
        print('written', p)


if __name__ == '__main__':
    main()
