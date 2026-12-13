---
sidebar_position: 3
title: Raspberry Pi Power HAT
description: Плата живлення Raspberry Pi 5 для KPI Rover — характеристики, роз'єми, підключення в ровері, файли для виготовлення.
---

# Raspberry Pi Power HAT

Плата проєкту, що ставиться на Raspberry Pi 5 зверху. Вона перетворює напругу акумулятора на 5.1 В,
живить Raspberry Pi через 40-контактний роз'єм і виводить на роз'єми JST PH послідовні порти та I2C:
для контролера шасі, GPS і компаса.

![Raspberry Pi Power HAT, версія 1.2](./img/rpi-power-hat-v1.2.jpg)

*Рендер з проєкту KiCad, вигляд зверху.*

## Характеристики {#specifications}

| Параметр | Значення |
| --- | --- |
| Вхідна напруга | 6–40 В |
| Вихідна напруга | 5.1 В |
| Максимальний вихідний струм | 5 А |
| Перетворювач | DC-DC AP64500 |
| Захист | від переплутування полярності на вході, від перенапруги на виході (TVS), від зворотного живлення |

## Роз'єми {#connectors}

| Роз'єм | Контакти | Призначення |
| --- | --- | --- |
| J2, гвинтовий клемник | +, − | Вхід живлення 6–40 В |
| J1, гвинтовий клемник | +5V, GND | Вихід 5 В для інших пристроїв |
| USB-A | +5V, GND | Вихід 5 В, лише живлення (без даних) |
| J4, JST PH 3 pin | GND, RX, TX | UART2 Raspberry Pi (GPIO5 — RX, GPIO4 — TX). Контролер шасі |
| J5, JST PH 4 pin | GND, RX, TX, 5V | UART0 Raspberry Pi (GPIO15 — RX, GPIO14 — TX). GPS |
| J3, JST PH 4 pin | GND, SDA, SCL, 3.3V | I2C1 Raspberry Pi (GPIO2 — SDA, GPIO3 — SCL). Компас |
| P1, 2×20 | — | Роз'єм GPIO Raspberry Pi: живлення 5 В на обидва контакти +5V |

Світлодіоди:

- зелений — є 5 В на виході перетворювача;
- чотири сині — керуються з Raspberry Pi через GPIO22, GPIO23, GPIO16, GPIO26.

## У ровері {#in-the-rover}

- **Живлення:** вхід J2 підключається до одного з виходів розподільника SPL-82 —
  [Електромонтаж: живлення](./assembly/wiring.md#power).
- **Контролер шасі:** кабель PH2.0 3 pin між J4 і роз'ємом Serial Interfaces J5 контролера —
  [Кабель UART](./assembly/wiring.md#uart-cable). На Raspberry Pi порт видно як `/dev/ttyAMA2`;
  його вмикає overlay `uart2-pi5`, який ставить скрипт налаштування робота з
  [ros_sw](https://github.com/KPI-Rover/ros_sw).
- **Встановлення:** плата стоїть зверху над M.2 HAT+ —
  [Збірка модуля Raspberry Pi](./assembly/raspberry-pi.md#6-power-hat).

## Файли {#files}

Усі файли — у репозиторії [rpi-power-hat](https://github.com/KPI-Rover/rpi-power-hat).

| Файл | Опис |
| --- | --- |
| [Технічні вимоги](https://github.com/KPI-Rover/rpi-power-hat/blob/main/doc/requirements-rpi-power-HAT.md) | Вимоги до плати, англійською |
| [Схема (PDF)](https://github.com/KPI-Rover/rpi-power-hat/blob/main/fabrication/KPI-Rover_RPI_Power_HAT_schematic.pdf) | Принципова схема |
| [Gerber v1.2 (ZIP)](https://github.com/KPI-Rover/rpi-power-hat/blob/main/fabrication/kpi-rover-rpi-power-hat-v1.2.zip) | Файли для виготовлення друкованої плати |
| [BOM v1.2 (CSV)](https://github.com/KPI-Rover/rpi-power-hat/blob/main/fabrication/BOM_v1.2.csv) | Перелік компонентів з кодами LCSC |
| [Проєкт KiCad](https://github.com/KPI-Rover/rpi-power-hat/tree/main/kicad) | Вихідні файли схеми й плати |
