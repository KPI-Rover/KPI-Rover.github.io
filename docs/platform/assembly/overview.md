---
sidebar_position: 1
slug: /platform/assembly
title: Збірка ровера
sidebar_label: Огляд
description: Покрокова інструкція зі збирання KPI Rover — 3D-модель, перелік деталей, шаблони свердлування плит, шасі, модуль Raspberry Pi та електромонтаж.
---

import RoverViewer from '@site/src/components/RoverViewer';

# Збірка ровера

Ровер складається з трьох ярусів на фанерних плитах формату A5:

- **L1 — шасі:** чотири мотор-модулі, акумулятор, драйвери моторів, контролер шасі, живлення;
- **L2 — обчислювач:** Raspberry Pi 5 з M.2 HAT+ і Power HAT;
- **L3 — сенсори:** LiDAR RPLIDAR C1.

Збирайте ровер у порядку сторінок цього розділу:

1. [Перелік деталей (BOM)](./bom.md) — що купити й надрукувати, інструменти.
2. [Збірка конструкції](./structure.md) — плити, мотор-модулі, електроніка L1, колони, яруси L2 і L3.
3. [Збірка акумулятора](./battery.md) — корпус, елементи, термовставки.
4. [Збірка модуля Raspberry Pi](./raspberry-pi.md) — Raspberry Pi 5, M.2 HAT+ і Power HAT на плиті L2.
5. [Електромонтаж](./wiring.md) — живлення, мотори, енкодери, зв'язок.
6. [Перше увімкнення](./first-power-on.md) — перевірки перед першим запуском.

Модель нижче можна обертати, ховати яруси й розбирати на вузли. Наведіть курсор на деталь, щоб
побачити її назву.

<RoverViewer />

**Файли для завантаження:**

- [Шаблони свердлування плит L1, L2, L3 (PDF, A4)](pathname:///files/kpi-rover-drill-templates.pdf)
- Корпус акумулятора для 3D-друку: [корпус](pathname:///files/battery-case-body.stl),
  [кришка](pathname:///files/battery-case-cover.stl), [проставка 21700](pathname:///files/battery-21700-spacer.stl)
- [3D-модель ровера (GLB)](pathname:///models/kpi-rover.glb)

## Оновлення файлів з моделі {#updating-the-files-from-the-model}

Файли в цьому розділі згенеровано з Fusion-моделі скриптами в `www/tools/assembly/`:

1. `fusion_export.py` — запустити у Fusion. Вивантажує контури плит, сітку і STL у `%TEMP%`.
2. `build_glb.py` — збирає `static/models/kpi-rover.glb`.
3. Шаблони свердлування — креслення `KPI-Rover-DrillTemplate-L1/L2/L3` у папці `Drawings` проєкту Fusion.
   `export_drawings.py` (у Fusion) вивантажує їх у PDF, `merge_drawings.py` перевіряє шкали 100 мм і
   збирає `static/files/kpi-rover-drill-templates.pdf`. Шкали на кресленні — ескіз аркуша `Rulers`.
4. Ілюстрації кроків — `tools/assembly/steps/`: `extract_parts.py` вибирає деталі з сітки Fusion за
   файлом кроків (`steps_rpi.json`, `steps_structure.json`, `steps_battery.json`, `steps_battery_bottom.json`), `render.js` малює PNG у `static/img/assembly/`.
5. Схеми кабелів і живлення — `tools/assembly/cables/motor_cable.py`, `control_cable.py`, `uart_cable.py`, `power.py` і `battery_pack.py` малюють SVG обома мовами в
   `static/img/assembly/wiring/`.
