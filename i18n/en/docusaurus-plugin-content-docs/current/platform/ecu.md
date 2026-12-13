---
sidebar_position: 2
title: Chassis Controller
description: KPI Rover chassis controller board on STM32F407 — specifications, connectors, connection in the rover, fabrication files.
---

# Chassis Controller

A project board that runs the rover's drivetrain. The STM32F407 microcontroller sets the speed of the
four motors through the L298N drivers and counts their encoder pulses. It reads the IMU and the
battery voltage and exchanges commands with the Raspberry Pi over UART. The board also has outputs
for six servos, a CAN interface, inputs for two ultrasonic sensors and a connector for external I2C
devices.

:::warning Board in development
This page describes version 2.0 from the `stm32-main` branch of the [ecu_hw](https://github.com/KPI-Rover/ecu_hw/tree/stm32-main)
repository. The firmware in [ecu_sw](https://github.com/KPI-Rover/ecu_sw) is still built for the
STM32F407G-DISC1 development board. Version 2.0 uses different microcontroller pins, so the firmware
still has to be ported to it.
:::

![Chassis controller, version 2.0](@site/docs/platform/img/chassis-controller-v2.0.jpg)

*Render from the KiCad project, top view.*

## Specifications {#specifications}

| Parameter | Value |
| --- | --- |
| Microcontroller | STM32F407VGT6: Cortex-M4F, 168 MHz, 1 MB Flash, 192 KB RAM |
| Input voltage | 6–30 V |
| 5 V supply | AP64500 DC-DC, 5.1 V, up to 5 A for all 5 V loads including the servos |
| 3.3 V supply | AMS1117-3.3 linear regulator fed from the 5 V rail |
| Protection | input reverse polarity; TVS on the 5 V rail and on the voltage sense input |
| Supply voltage measurement | 82 kΩ / 10 kΩ divider to an ADC input |
| IMU | MPU-6050 |
| PWM outputs | Two PCA9685 on I2C: motors, servos, external LEDs, buzzer |
| CAN | SN65HVD230 transceiver, 120 Ω termination enabled by solder jumper JP1 |
| Board | 100 × 75 mm, 2 layers, four Ø3.2 mm holes 5 mm from the edges (90 × 65 mm between centres) |

## Connectors {#connectors}

Power goes to screw terminals; all other connectors are 2.0 mm JST PH. Pins are listed starting
from pin 1, which has a square pad.

| Connector | Pins | Purpose |
| --- | --- | --- |
| J1, screw terminal | +, − | Power input 6–30 V |
| J3, screw terminal | +5V, GND | 5 V output for other devices |
| J4, 2 pin | 3.3V, GND | 3.3 V output for other devices |
| J12, J13, J16, J17 — Motors Control, 4 pin | PWM, F, R, GND | Motors 1, 2, 3, 4 (J16 is motor 3, J17 is motor 4). To the L298N drivers |
| J7–J10 — Encoders, 4 pin | 3.3V, GND, A, B | Encoders of motors 1–4 |
| J5 — Serial Interfaces, 3 pin | GND, TX, RX | USART2. Raspberry Pi |
| J6 — Serial Interfaces, 3 pin | GND, TX, RX | USART3 |
| J21, 4 pin | SDA, SCL, 3.3V, GND | External I2C devices (I2C3) |
| J25, 3 pin | GND, CANH, CANL | CAN1 |
| J14, J15 — Ultrasonic Sensors, 4 pin | 5V, GND, TRIG, ECHO | HC-SR04 sensors 1 and 2. ECHO goes through a 1 kΩ / 2 kΩ divider, so a 5 V sensor connects directly |
| J2, 4 pin | GND, R, Y, G | External status LEDs: red, yellow, green. 330 Ω resistors are on the board, current up to 10 mA |
| J18–J20, J22–J24 — Servos, 3 pin | 5V, PWM, GND | Servos 1–6 (J18–J20 are 1–3, J22–J24 are 4–6). The microcontroller switches their power |
| J26, 6 pin | 3.3V, SWCLK, GND, SWDIO, NRST, SWO | SWD flashing and debugging |

All signals on the connectors are 3.3 V, except the PCA9685 outputs (Motors Control, Servos, J2),
which are 5 V.

## Indicators and settings {#indicators}

- **Green LED D3** — 5 V present at the DC-DC output.
- **Four blue LEDs** D1, D4, D5, D6 — status, driven by the microcontroller. An LED lights when its
  pin is low.
- **Buzzer** — driven by the PCA9685 through a transistor.
- **DIP switch U3**, 4 positions. A switch in the ON position pulls the microcontroller input to
  GND; in the OFF position a 4.7 kΩ resistor pulls it up to 3.3 V.
- **Jumper JP1** enables the CAN termination resistor. Close it if the controller sits at the end of
  the CAN bus.

## In the rover {#in-the-rover}

- **Power:** terminal J1 connects to one of the SPL-82 distributor outputs —
  [Wiring: power](./assembly/wiring.md#power).
- **Motors:** the Motors Control connectors J12, J13, J16, J17 connect to the L298N drivers —
  [Motor control cable](./assembly/wiring.md#motor-control-cable).
- **Encoders:** the Encoders connectors J7–J10 connect to the motor encoder boards —
  [Motor cable](./assembly/wiring.md#motor-cable).
- **Raspberry Pi:** a PH2.0 3-pin cable between J5 and the UART connector J4 on the
  [Power HAT](./rpi_power_hat.md) — [UART cable](./assembly/wiring.md#uart-cable). The link uses
  the [protocol](https://github.com/KPI-Rover/ecu_sw/blob/main/docs/protocol.md) at 115200 bit/s.
- **Mounting:** the board sits on four plastic standoffs on plate L1 —
  [Structure assembly: L1 electronics](./assembly/structure.md#6-l1-electronics).

The servos, CAN, ultrasonic sensors, J6 and J21 are not used in the basic rover.

## Software {#software}

[ecu_sw](https://github.com/KPI-Rover/ecu_sw) — FreeRTOS firmware: motor control with a PID speed
loop, encoders, IMU, voltage measurement, parameter database, communication with the Raspberry Pi.
Documents:

- [software architecture](https://github.com/KPI-Rover/ecu_sw/blob/main/docs/sad.md);
- [communication protocol with the Raspberry Pi](https://github.com/KPI-Rover/ecu_sw/blob/main/docs/protocol.md).

## Files {#files}

Everything is in the [ecu_hw](https://github.com/KPI-Rover/ecu_hw/tree/stm32-main) repository, branch `stm32-main`.

| File | Contents |
| --- | --- |
| [docs/requirements.md](https://github.com/KPI-Rover/ecu_hw/blob/stm32-main/docs/requirements.md) | Board requirements |
| [docs/pinout.md](https://github.com/KPI-Rover/ecu_hw/blob/stm32-main/docs/pinout.md) | Microcontroller pins and PCA9685 channels |
| [docs/mcu_pinout.ioc](https://github.com/KPI-Rover/ecu_hw/blob/stm32-main/docs/mcu_pinout.ioc) | STM32CubeMX pin configuration |
| [chassis_controller.kicad_sch](https://github.com/KPI-Rover/ecu_hw/blob/stm32-main/chassis_controller.kicad_sch) | Schematic, KiCad |
| [chassis_controller.kicad_pcb](https://github.com/KPI-Rover/ecu_hw/blob/stm32-main/chassis_controller.kicad_pcb) | PCB layout, KiCad |
| [fabrication/](https://github.com/KPI-Rover/ecu_hw/tree/stm32-main/fabrication) | Gerber archive and bill of materials with LCSC codes |

The first board version, an expansion board for the STM32F407G-DISC1, is in the
[disco-main](https://github.com/KPI-Rover/ecu_hw/tree/disco-main) branch.
