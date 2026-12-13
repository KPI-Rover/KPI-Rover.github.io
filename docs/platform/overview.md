---
sidebar_position: 1
hide_table_of_contents: true
title: Огляд системи
description: З чого складається KPI Rover — функціональна схема, блоки, програмне забезпечення та посилання на документацію кожної частини.
---

# Огляд системи

KPI Rover складається з шасі з контролером моторів, бортового комп'ютера з ROS 2 і лідара. Сторінка
показує, як ці частини з'єднані, і веде на детальну документацію кожної з них.

## Функціональна схема {#functional-diagram}

[![Функціональна схема KPI Rover](/img/overview/system.uk.svg)](pathname:///img/overview/system.uk.svg)

Натисніть на схему, щоб відкрити її в повному розмірі.

## Блоки {#blocks}

| Блок | Що робить | Документація |
| --- | --- | --- |
| Акумулятор 2S2P | 4 елементи 21700, 6.0–8.4 В. Вбудована BMS захищає від перевантаження за струмом. | [Збірка акумулятора](./assembly/battery.md) |
| Тумблер і SPL-82 | Тумблер вмикає ровер, SPL-82 розподіляє живлення між драйверами моторів, контролером шасі й Power HAT. | [Електромонтаж: живлення](./assembly/wiring.md#power) |
| Драйвери L298N ×2 | Н-мости. Перетворюють сигнали PWM, F, R від контролера на напругу на моторах. Кожен драйвер керує двома моторами. | [Кабель керування мотором](./assembly/wiring.md#motor-control-cable) |
| Мотори JGB37-520 ×4 | Мотор-редуктори 6 В, 256 об/хв, з енкодером. Колеса 87 мм, швидкість до ~4 км/год. | [Кабель мотора](./assembly/wiring.md#motor-cable) |
| Контролер шасі | STM32F407. Керує моторами, рахує імпульси енкодерів, читає IMU. Отримує команди від Raspberry Pi по UART. | [Контролер шасі](./ecu.md), [протокол](https://github.com/KPI-Rover/ecu_sw/blob/main/docs/protocol.md) |
| Power HAT | DC-DC 6–40 В → 5.1 В, 5 А. Живить Raspberry Pi через 40-pin, виводить UART на роз'єм для контролера шасі. | [Raspberry Pi Power HAT](./rpi_power_hat.md) |
| Raspberry Pi 5 | Бортовий комп'ютер з ROS 2 Jazzy. Система й дані — на SSD через M.2 HAT+. | [Збірка модуля Raspberry Pi](./assembly/raspberry-pi.md) |
| RPLIDAR C1 | 2D-лідар, 360°. Дані для побудови карти й навігації. Підключається по USB. | [Електромонтаж: LiDAR](./assembly/wiring.md#lidar) |
| ПК | Розробка, RViz, симуляція в Gazebo. Зв'язок з ровером по Wi-Fi. | [ros_sw](https://github.com/KPI-Rover/ros_sw) |

## Репозиторії {#repositories}

| Репозиторій | Що містить |
| --- | --- |
| [ros_sw](https://github.com/KPI-Rover/ros_sw) | ROS 2 Jazzy: опис робота (URDF), `ros2_control`, локалізація, SLAM, навігація, запуск у Gazebo. Docker-образи для ПК і для Raspberry Pi. |
| [ecu_sw](https://github.com/KPI-Rover/ecu_sw) | Прошивка контролера шасі (STM32). |
| [ecu_hw](https://github.com/KPI-Rover/ecu_hw) | Друкована плата контролера шасі (KiCad). |
| [rpi-power-hat](https://github.com/KPI-Rover/rpi-power-hat) | Друкована плата Power HAT. |
| [chassis-cad](https://github.com/KPI-Rover/chassis-cad) | Конструкція шасі. |
