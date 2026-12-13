---
sidebar_position: 1
hide_table_of_contents: true
title: System overview
description: What KPI Rover is made of — functional diagram, blocks, software and links to the documentation of each part.
---

# System overview

KPI Rover consists of a chassis with a motor controller, an onboard computer with ROS 2 and a lidar.
This page shows how these parts are connected and links to the detailed documentation of each one.

## Functional diagram {#functional-diagram}

[![KPI Rover functional diagram](/img/overview/system.en.svg)](pathname:///img/overview/system.en.svg)

Click the diagram to open it at full size.

## Blocks {#blocks}

| Block | What it does | Documentation |
| --- | --- | --- |
| 2S2P battery | 4 × 21700 cells, 6.0–8.4 V. The built-in BMS protects against overcurrent. | [Battery assembly](./assembly/battery.md) |
| Switch and SPL-82 | The switch turns the rover on, the SPL-82 distributes power to the motor drivers, the chassis controller and the Power HAT. | [Wiring: power](./assembly/wiring.md#power) |
| L298N drivers ×2 | H-bridges. They turn the PWM, F, R signals from the controller into motor voltage. Each driver runs two motors. | [Motor control cable](./assembly/wiring.md#motor-control-cable) |
| JGB37-520 motors ×4 | 6 V gear motors, 256 rpm, with encoder. 87 mm wheels, up to ~4 km/h. | [Motor cable](./assembly/wiring.md#motor-cable) |
| Chassis controller | STM32F407. Drives the motors, counts encoder pulses, reads the IMU. Receives commands from the Raspberry Pi over UART. | [Chassis controller](./ecu.md), [protocol](https://github.com/KPI-Rover/ecu_sw/blob/main/docs/protocol.md) |
| Power HAT | DC-DC 6–40 V → 5.1 V, 5 A. Powers the Raspberry Pi through the 40-pin header and brings UART out to a connector for the chassis controller. | [Raspberry Pi Power HAT](./rpi_power_hat.md) |
| Raspberry Pi 5 | Onboard computer with ROS 2 Jazzy. System and data on an SSD via the M.2 HAT+. | [Raspberry Pi module assembly](./assembly/raspberry-pi.md) |
| RPLIDAR C1 | 2D lidar, 360°. Data for mapping and navigation. Connected over USB. | [Wiring: LiDAR](./assembly/wiring.md#lidar) |
| PC | Development, RViz, simulation in Gazebo. Talks to the rover over Wi-Fi. | [ros_sw](https://github.com/KPI-Rover/ros_sw) |

## Repositories {#repositories}

| Repository | What it contains |
| --- | --- |
| [ros_sw](https://github.com/KPI-Rover/ros_sw) | ROS 2 Jazzy: robot description (URDF), `ros2_control`, localization, SLAM, navigation, Gazebo launch. Docker images for the PC and for the Raspberry Pi. |
| [ecu_sw](https://github.com/KPI-Rover/ecu_sw) | Chassis controller firmware (STM32). |
| [ecu_hw](https://github.com/KPI-Rover/ecu_hw) | Chassis controller PCB (KiCad). |
| [rpi-power-hat](https://github.com/KPI-Rover/rpi-power-hat) | Power HAT PCB. |
| [chassis-cad](https://github.com/KPI-Rover/chassis-cad) | Chassis design. |
