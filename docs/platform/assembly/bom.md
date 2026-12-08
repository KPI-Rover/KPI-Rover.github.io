---
sidebar_position: 2
title: Перелік деталей (BOM)
---

# Перелік деталей (BOM)

Кількості вказано на один ровер і взято з моделі Fusion `KPI-Rover-URDF`. Проводи й витратні
матеріали додано окремо.

## Плити та друковані деталі {#plates-and-printed-parts}

| Деталь | К-сть | Примітка | Де купити |
|---|---:|---|---|
| Фанера A5 210×148 мм, 6 мм | 1 | Плита L1 | [AliExpress](https://www.aliexpress.com/w/wholesale-plywood-sheet-6mm.html) |
| Фанера A5 210×148 мм, 3 мм | 2 | Плити L2 і L3 | [AliExpress](https://www.aliexpress.com/w/wholesale-plywood-sheet-3mm.html) |
| Корпус акумулятора (3D-друк) | 1 |  | [STL](pathname:///files/battery-case-body.stl) |
| Кришка корпусу акумулятора (3D-друк) | 1 |  | [STL](pathname:///files/battery-case-cover.stl) |
| Проставка для елементів 21700 (3D-друк) | 4 |  | [STL](pathname:///files/battery-21700-spacer.stl) |

## Ходова частина {#drivetrain}

| Деталь | К-сть | Примітка | Де купити |
|---|---:|---|---|
| Мотор JGB37-520 з енкодером, у зборі з кронштейном і колесом | 4 | У комплекті: кронштейн 37 мм, маточина 12 мм під вал 6 мм, колесо Ø ≈ 90 мм, гвинти M3×5 (мотор до кронштейна), M4×10 (колесо), установочний M4×4 (маточина) | [AliExpress](https://de.aliexpress.com/item/1005007589370270.html) |
| Драйвер моторів L298N | 2 | По одному на два мотори | [AliExpress](https://www.aliexpress.com/item/1005007507212727.html) |

## Електроніка та сенсори {#electronics-and-sensors}

| Деталь | К-сть | Примітка | Де купити |
|---|---:|---|---|
| [Контролер шасі](../ecu/overview.md) | 1 | STM32F407G-DISC1 + плата розширення | — |
| Raspberry Pi 5 | 1 |  | — |
| Raspberry Pi Active Cooler | 1 |  | — |
| Raspberry Pi M.2 HAT+ | 1 |  | — |
| NVMe SSD M.2 2230/2242 | 1 | Або карта microSD | — |
| [Raspberry Pi Power HAT](../rpi_power_hat/overview.md) | 1 | Плата проєкту | — |
| Роз'єм GPIO 2×20 із довгими штирями (stacking header, extra tall) | 2 | Raspberry Pi → M.2 HAT+ → Power HAT. Штирі нижнього підрізаються, [див. збірку](./raspberry-pi.md#4-gpio) | [AliExpress](https://www.aliexpress.com/item/1005008061199326.html) |
| LiDAR RPLIDAR C1 | 1 | Кабель USB у комплекті | [AliExpress](https://www.aliexpress.com/item/1005006641728089.html) |

## Живлення {#power}

| Деталь | К-сть | Примітка | Де купити |
|---|---:|---|---|
| Акумуляторний елемент Samsung INR21700-58E (5330 мА·год, 10.7 А) | 4 | Збірка 2S2P, 6.0–8.4 В | [NKON](https://www.nkon.nl/en/samsung-inr21700-58e-cc5493f101-5330mah-10-7a.html) |
| Плата BMS 2S із захистом за струмом | 1 | [Збірка акумулятора](./battery.md#5-bms) | [AliExpress](https://www.aliexpress.com/item/1005001969463015.html) |
| Нікелева стрічка (чистий нікель) 0.15 × 6–8 мм | ~30 см | Зварювання пакета | [NKON](https://www.nkon.nl/en/accessories/packaccessoires/battery-solder-strip/nikkel-battijersoldeerstrip-6mm.html) |
| Ізоляційні кільця для 21700 (fish paper) | 4 | На плюсові торці | [NKON](https://www.nkon.nl/en/1x-20700-21700isolatiepapier-groen.html) |
| Роз'єм XT60, пара «мама» + «тато» (або XT30) | 1 | «Мама» — на акумуляторі, «тато» — на ровері | [AliExpress](https://www.aliexpress.com/w/wholesale-xt60-connector-pair.html) |
| Каптоновий скотч | за потреби | Ізоляція шин | [NKON](https://www.nkon.nl/en/1-rol-koptantape-10mm.html) |
| Розподільник живлення SPL-82 (2 входи → 8 виходів) | 1 |  | [AliExpress](https://www.aliexpress.com/w/wholesale-spl-82-wire-connector.html) |
| Тумблер MCR13-5-05 (SPST ON-OFF, різьба 15/32″) | 1 |  | [AliExpress](https://www.aliexpress.com/w/wholesale-mcr13-toggle-switch.html) |

## Кріплення {#fasteners}

| Деталь | К-сть | Примітка | Де купити |
|---|---:|---|---|
| Гвинт потайний M3×12, ISO 10642 | 24 | Плита L1: кронштейни моторів (16), корпус АКБ (4), колони знизу (4) | [AliExpress](https://www.aliexpress.com/w/wholesale-m3x12-countersunk-hex-socket-screw.html) |
| Гвинт M3×12, ISO 7045 | 8 | Кришка АКБ (4), колони зверху L3 (4) | [AliExpress](https://www.aliexpress.com/item/1005002364568213.html) |
| Гвинт M3×5, нейлон, GB818 | 12 | Плати L298N (8) і контролера (4) до пластикових стійок. Можна сталеві M3×6, ISO 7045, але не перетягуйте | [AliExpress](https://www.aliexpress.com/item/1005004054222602.html) |
| Гвинт M2.5×6, нейлон, GB818 | 12 | Модуль Raspberry Pi (8), LiDAR (4) | [AliExpress](https://www.aliexpress.com/item/1005004054222602.html) |
| Гайка M3, ISO 4032 | 16 | Кронштейни моторів | [AliExpress](https://www.aliexpress.com/w/wholesale-m3-hex-nut.html) |
| Саморіз Ø2×10 мм | 2 | SPL-82 до L1 (отвори Ø1). Не довше 10 мм, інакше вийде знизу плити | [AliExpress](https://www.aliexpress.com/w/wholesale-self-tapping-screw-m2x10.html) |

## Стійки та термовставки {#standoffs-and-inserts}

| Деталь | К-сть | Примітка | Де купити |
|---|---:|---|---|
| Пластикова стійка тато-мама M3×10, шестигранник 5.5, хвостовик 6–8 мм | 12 | L298N (8), контролер (4); вклеюються в L1 | [AliExpress](https://www.aliexpress.com/item/1005003338216829.html) |
| Латунна стійка тато-мама M3×50, шестигранник 5.5 | 4 | Колони L1–L2 | [AliExpress](https://www.aliexpress.com/item/1005008285877374.html) |
| Пластикова стійка мама-мама M3×50, шестигранник 5.5 | 4 | Колони L2–L3, нижня частина | [AliExpress](https://www.aliexpress.com/item/1005007503377074.html) |
| Пластикова стійка тато-мама M3×30, шестигранник 5.5 | 4 | Колони L2–L3, верхня частина | [AliExpress](https://www.aliexpress.com/item/1005003338216829.html) |
| Пластикова стійка мама-мама M2.5×10, шестигранник 5 | 4 | Raspberry Pi до L2 | [AliExpress](https://www.aliexpress.com/item/1005007503377074.html) |
| Пластикова стійка тато-мама M2.5×24, шестигранник 5 | 4 | Raspberry Pi → M.2 HAT+. Підійде й M2.5×25 | [AliExpress](https://www.aliexpress.com/item/1005003338216829.html) |
| Пластикова стійка тато-мама M2.5×12, шестигранник 5 | 4 | M.2 HAT+ → Power HAT | [AliExpress](https://www.aliexpress.com/item/1005003338216829.html) |
| Термовставка M3, L 5.7 мм, Ø 4.6 мм (латунь) | 8 | Корпус АКБ: 4 зверху, 4 знизу | [AliExpress](https://www.aliexpress.com/item/1005007763755345.html) |

Пластикові стійки й гвинти — чорний нейлон. Затягуйте їх від руки: нейлонова різьба M2.5 зривається
від надмірного зусилля.

## Проводи та витратні матеріали {#wiring-and-consumables}

| Деталь | К-сть | Примітка | Де купити |
|---|---:|---|---|
| Перехідник PH2.0 4 pin (тато), 15 см | 8 | [Кабель мотора](./wiring.md#motor-cable) і [кабель керування](./wiring.md#motor-control-cable) | [AliExpress](https://de.aliexpress.com/item/1005001666194382.html) |
| Кабель PH2.0 3 pin, вилки з обох кінців, контакт 1 ↔ 1 | 1 | [UART контролер ↔ Power HAT](./wiring.md#uart-cable) | [AliExpress](https://www.aliexpress.com/w/wholesale-ph2.0-3pin-cable-double-head.html) |
| Силіконовий провід живлення 18 AWG, червоний і чорний | за потреби | Силова схема і 8 × 15 см для живлення моторів | [AliExpress](https://www.aliexpress.com/w/wholesale-18awg-silicone-wire.html) |
| Наконечники для проводів (ферули) | 8 + за потреби | Клемники L298N: живлення моторів | [AliExpress](https://www.aliexpress.com/w/wholesale-insulated-ferrule-terminal.html) |
| Здвоєні наконечники (twin ferrule) | 4 | Живлення L298N №1 → №2 (2), GND кабелів керування (2) | [AliExpress](https://www.aliexpress.com/w/wholesale-twin-ferrule-terminal.html) |
| Контакти Dupont (мама) + корпуси 1 pin | 12 | Кабелі керування моторами: ENA/ENB, IN1–IN4, обтискаються на перехідник | [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-connector-kit.html) |
| Кабелі JST PH | за потреби | Контролер шасі і Power HAT | [AliExpress](https://www.aliexpress.com/w/wholesale-jst-ph2.0-cable.html) |
| Термоусадка | за потреби |  | [AliExpress](https://www.aliexpress.com/w/wholesale-heat-shrink-tube-kit.html) |
| Стяжки | за потреби |  | [AliExpress](https://www.aliexpress.com/w/wholesale-cable-ties.html) |
| Суперклей | за потреби | Пластикові стійки на L1 | — |

У плиту L1 вкручуються потайні гвинти з внутрішнім шестигранником (ISO 10642). Їхня головка
при затягуванні сама продавлює зенковку у фанері й стає врівень із плитою, тож зенкувати отвори
не потрібно. Решта гвинтів — з напівкруглою головкою під хрестову викрутку (ISO 7045 або нейлонові GB818).
Гвинти мотор-модулів (M3×5, M4×10, M4×4) ідуть у комплекті з моторами. Гвинти M3×5 не можна
замінювати довшими: різьба в торці мотора лише 3.6 мм.

## Інструменти {#tools}

- Шило або кернер, дриль, свердла Ø1, Ø2.5, Ø3, Ø6.5, Ø10, Ø12;
- лобзик або надфіль для пазів;
- бокорізи (підрізати штирі роз'єму GPIO);
- паяльник з насадкою для термовставок;
- хрестова викрутка, шестигранний ключ 2 мм (ISO 10642 M3), ключі на 5 і 5.5 мм (шестигранники стійок), шестигранний ключ для M4;
- мультиметр.
