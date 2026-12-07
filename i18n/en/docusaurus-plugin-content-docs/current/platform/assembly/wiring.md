---
sidebar_position: 6
title: Wiring
---

# Wiring

:::danger Do not rely on wire colours
Wire colours in the motor cable and in the pigtail depend on the supplier and the batch. Identify
the signal of each wire only by the pin label or by the documentation on the manufacturer's website.
:::

:::danger
Turn off the switch and disconnect the battery before any work. Check polarity with a multimeter
before switching on for the first time. 21700 lithium cells deliver a very high short-circuit
current — never short them.
:::

## Power

![Power wiring](/img/assembly/wiring/power.en.svg)

The battery is 2S2P made of four 21700 cells: 7.2 V nominal, 6.0–8.4 V from empty to full. Plus
goes through the toggle switch to the SPL-82 "+" input, minus goes directly to the "−" input.
SPL-82 outputs:

1. **L298N #1 and #2.** A pair of wires goes from SPL-82 to +12V/GND of module #1,
   and from there a short jumper goes to +12V/GND of module #2. On module #1, crimp the wire from
   SPL-82 and the jumper together into one twin ferrule (one for +12V, one for GND).
2. **Chassis controller**: power terminals.
3. **Power HAT**: input terminals; the Raspberry Pi 5 is then powered through the 40-pin header.
4. One pair of outputs stays spare.

All power wires are 18 AWG silicone wire with ferrules on the ends.

The battery has a built-in BMS with overcurrent protection, so no separate fuse is needed.

- Leave the L298N +5V terminal unconnected and keep the 5V-EN jumper on: the built-in regulator
  powers the module logic from the battery.
- The chassis controller accepts 6–30 V, the Power HAT 6–40 V. An empty battery (6.0 V) is at the
  lower limit, so do not discharge it further.

## Motor control cable {#motor-control-cable}

Each L298N drives two motors: outputs OUT1/OUT2 and OUT3/OUT4. The control signals come from the
**Motors Control J12, J13, J17, J16** connectors of the chassis controller (JST PH, 4 pin, one per
motor). The pinout follows the board silkscreen; pin 1 has a square pad:

| Pin J12/J13/J17/J16 | Signal | L298N, first motor | L298N, second motor |
|---|---|---|---|
| 1 (□) | PWM | ENA (remove the jumper) | ENB (remove the jumper) |
| 2 | F (forward) | IN1 | IN3 |
| 3 | R (reverse) | IN2 | IN4 |
| 4 | GND | GND terminal | GND terminal |

![Motor control cable](/img/assembly/wiring/control-cable.en.svg)

1. Plug a PH2.0 4 pin, 15 cm pigtail into the Motors Control connector and mark the wires by the
   board labels: PWM, F, R, GND.
2. No soldering: crimp female Dupont contacts on the ends of the PWM, F and R wires and push them
   into single-pin Dupont housings; crimp a ferrule on the GND end. The same tool as for JST PH works
   for Dupont, for example IWISS SN-28B.
3. Remove the ENA jumper (ENB for the second motor) and push the Dupont connectors onto the ENA,
   IN1, IN2 pins (ENB, IN3, IN4).
4. Screw the GND ferrule into the L298N GND terminal together with the power wire. The GND wires of
   both cables of one L298N can share one twin ferrule.

## Motor cable {#motor-cable}

The motor encoders connect to the **Encoders J7–J10** connectors of the chassis controller (JST PH,
4 pin). The pinout follows the controller silkscreen; pin 1 has a square pad:

| Pin J7–J10 | Signal | Motor encoder board |
|---|---|---|
| 1 (□) | 3.3V | 3.3V (VCC) |
| 2 | GND | GND |
| 3 | A | C1 |
| 4 | B | C2 |

Motor power (M1, M2) connects to the L298N terminal: OUT1/OUT2 (second motor: OUT3/OUT4).

![Motor cable](/img/assembly/wiring/motor-cable.en.svg)

The cable from the motor kit is not reworked: its PH2.0 (6 pin) plug goes into the socket on the
encoder board, and the bare ends are extended by soldering, so no PH contacts need crimping. PH
connectors are keyed: the ribs on the plug must line up with the slots in the socket wall,
otherwise the plug will not go in.

If you want to crimp the cable yourself: the connectors are **JST PH**, 2.0 mm pitch:

| Where | Board socket | Plug housing | Contacts |
|---|---|---|---|
| Motor encoder board | B6B-PH-K (6 pin) | PHR-6 | SPH-002T-P0.5S |
| Chassis controller, J7–J10 | B4B-PH-K (4 pin) | PHR-4 | SPH-002T-P0.5S |

SPH-002T-P0.5S contacts take 24–30 AWG wire (insulation up to Ø1.5 mm). Crimping needs a tool for
JST PH/XH (2.0 mm) contacts, for example Engineer PA-09 or IWISS SN-28B. Shops often sell plugs with
contacts as a "JST PH2.0 connector kit".

1. **Identify the motor cable wires.** Plug the cable into the motor socket and mark each wire by
   the labels on the encoder board (M1, M2, 3.3V, GND, C1, C2), for example with bits of masking tape.
2. **Identify the pigtail wires.** Plug the PH2.0 4 pin pigtail into J7 on the controller and mark
   its wires the same way: 3.3V, GND, A, B. The square pad is pin 1 (3.3V).
3. **Motor power.** Solder a 15 cm wire to M1 and M2, insulate with heat shrink, crimp ferrules and
   screw them into the L298N OUT1/OUT2 terminal. If a motor turns the wrong way, swap M1 and M2 on
   the L298N output.
4. **Encoder.** Solder the pairs by the marks: 3.3V → 3.3V, GND → GND, C1 → A, C2 → B. Insulate each
   joint with heat shrink.
5. Before the first power-on, check with a multimeter that each pin of the motor plug connects to the
   matching pin of the pigtail plug.

The controller connectors are described in the [chassis controller requirements](../ecu/requirements-chassis-ecu-stm32.md).

## UART cable: chassis controller ↔ Raspberry Pi {#uart-cable}

![UART cable](/img/assembly/wiring/uart-cable.en.svg)

The chassis controller and the Raspberry Pi talk over a TTL serial port. The controller has the
**Serial Interfaces J5** connector (GND, TX, RX), the Power HAT has a 3-pin UART connector (GND, RX, TX).
The cable connects pin 1 ↔ 1 (GND), 2 ↔ 2, 3 ↔ 3.

Use a ready-made PH2.0 3 pin cable with plugs on both ends or crimp it yourself. Before plugging it
in, check with a multimeter that the controller GND connects to the Power HAT GND.

## LiDAR {#lidar}

Connect the USB cable from the RPLIDAR C1 kit to a Raspberry Pi USB port. Route it through
the slot in plate L3.
