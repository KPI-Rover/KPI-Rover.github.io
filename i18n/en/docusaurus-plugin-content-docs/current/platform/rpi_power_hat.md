---
sidebar_position: 3
title: Raspberry Pi Power HAT
description: Raspberry Pi 5 power board for KPI Rover — specifications, connectors, connection in the rover, fabrication files.
---

# Raspberry Pi Power HAT

A project board that sits on top of the Raspberry Pi 5. It converts the battery voltage to 5.1 V,
powers the Raspberry Pi through the 40-pin header and brings serial ports and I2C out to JST PH
connectors: for the chassis controller, GPS and compass.

![Raspberry Pi Power HAT, version 1.2](@site/docs/platform/img/rpi-power-hat-v1.2.jpg)

*Render from the KiCad project, top view.*

## Specifications {#specifications}

| Parameter | Value |
| --- | --- |
| Input voltage | 6–40 V |
| Output voltage | 5.1 V |
| Maximum output current | 5 A |
| Converter | AP64500 DC-DC |
| Protection | input reverse polarity, output overvoltage (TVS), reverse current |

## Connectors {#connectors}

| Connector | Pins | Purpose |
| --- | --- | --- |
| J2, screw terminal | +, − | Power input 6–40 V |
| J1, screw terminal | +5V, GND | 5 V output for other devices |
| USB-A | +5V, GND | 5 V output, power only (no data) |
| J4, JST PH 3 pin | GND, RX, TX | Raspberry Pi UART2 (GPIO5 — RX, GPIO4 — TX). Chassis controller |
| J5, JST PH 4 pin | GND, RX, TX, 5V | Raspberry Pi UART0 (GPIO15 — RX, GPIO14 — TX). GPS |
| J3, JST PH 4 pin | GND, SDA, SCL, 3.3V | Raspberry Pi I2C1 (GPIO2 — SDA, GPIO3 — SCL). Compass |
| P1, 2×20 | — | Raspberry Pi GPIO header: 5 V to both +5V pins |

LEDs:

- green — 5 V present at the converter output;
- four blue — driven by the Raspberry Pi through GPIO22, GPIO23, GPIO16, GPIO26.

## In the rover {#in-the-rover}

- **Power:** input J2 is connected to one of the outputs of the SPL-82 splitter —
  [Wiring: power](./assembly/wiring.md#power).
- **Chassis controller:** a PH2.0 3 pin cable between J4 and the Serial Interfaces J5 connector of the
  controller — [UART cable](./assembly/wiring.md#uart-cable). On the Raspberry Pi the port is
  `/dev/ttyAMA2`; it is enabled by the `uart2-pi5` overlay, which the robot setup script from
  [ros_sw](https://github.com/KPI-Rover/ros_sw) installs.
- **Mounting:** the board sits on top of the M.2 HAT+ —
  [Raspberry Pi module assembly](./assembly/raspberry-pi.md#6-power-hat).

## Files {#files}

All files are in the [rpi-power-hat](https://github.com/KPI-Rover/rpi-power-hat) repository.

| File | Description |
| --- | --- |
| [Requirements](https://github.com/KPI-Rover/rpi-power-hat/blob/main/doc/requirements-rpi-power-HAT.md) | Board requirements |
| [Schematic (PDF)](https://github.com/KPI-Rover/rpi-power-hat/blob/main/fabrication/KPI-Rover_RPI_Power_HAT_schematic.pdf) | Circuit schematic |
| [Gerber v1.2 (ZIP)](https://github.com/KPI-Rover/rpi-power-hat/blob/main/fabrication/kpi-rover-rpi-power-hat-v1.2.zip) | PCB fabrication files |
| [BOM v1.2 (CSV)](https://github.com/KPI-Rover/rpi-power-hat/blob/main/fabrication/BOM_v1.2.csv) | Component list with LCSC codes |
| [KiCad project](https://github.com/KPI-Rover/rpi-power-hat/tree/main/kicad) | Schematic and PCB sources |
