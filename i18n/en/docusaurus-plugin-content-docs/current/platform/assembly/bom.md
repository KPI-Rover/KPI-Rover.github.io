---
sidebar_position: 2
title: Bill of materials (BOM)
---

# Bill of materials (BOM)

Quantities are per rover and come from the Fusion model `KPI-Rover-URDF`. Wires and consumables
are added separately.

## Plates and printed parts

| Part | Qty | Note | Where to buy |
|---|---:|---|---|
| Plywood A5 210×148 mm, 6 mm | 1 | Plate L1 | [AliExpress](https://www.aliexpress.com/w/wholesale-plywood-sheet-6mm.html) |
| Plywood A5 210×148 mm, 3 mm | 2 | Plates L2 and L3 | [AliExpress](https://www.aliexpress.com/w/wholesale-plywood-sheet-3mm.html) |
| Battery case (3D print) | 1 |  | [STL](pathname:///files/battery-case-body.stl) |
| Battery case cover (3D print) | 1 |  | [STL](pathname:///files/battery-case-cover.stl) |
| 21700 cell spacer (3D print) | 4 |  | [STL](pathname:///files/battery-21700-spacer.stl) |

## Drivetrain

| Part | Qty | Note | Where to buy |
|---|---:|---|---|
| JGB37-520 motor with encoder, assembled with bracket and wheel | 4 | Kit includes: 37 mm bracket, 12 mm hub for 6 mm shaft, wheel Ø ≈ 90 mm, screws M3×5 (motor to bracket), M4×10 (wheel), M4×4 set screw (hub) | [AliExpress](https://de.aliexpress.com/item/1005007589370270.html) |
| L298N motor driver | 2 | One per two motors | [AliExpress](https://www.aliexpress.com/item/1005007507212727.html) |

## Electronics and sensors

| Part | Qty | Note | Where to buy |
|---|---:|---|---|
| [Chassis controller](../ecu/overview.md) | 1 | STM32F407G-DISC1 + expansion board | — |
| Raspberry Pi 5 | 1 |  | — |
| Raspberry Pi Active Cooler | 1 |  | — |
| Raspberry Pi M.2 HAT+ | 1 |  | — |
| NVMe SSD M.2 2230/2242 | 1 | Or a microSD card | — |
| [Raspberry Pi Power HAT](../rpi_power_hat/overview.md) | 1 | Project board | — |
| GPIO 2×20 stacking header, extra tall (long pins) | 2 | Raspberry Pi → M.2 HAT+ → Power HAT. The pins of the lower one are trimmed, [see assembly](./raspberry-pi.md#4-gpio) | [AliExpress](https://www.aliexpress.com/item/1005008061199326.html) |
| RPLIDAR C1 LiDAR | 1 | USB cable included | [AliExpress](https://www.aliexpress.com/item/1005006641728089.html) |

## Power

| Part | Qty | Note | Where to buy |
|---|---:|---|---|
| Samsung INR21700-58E battery cell (5330 mAh, 10.7 A) | 4 | 2S2P pack, 6.0–8.4 V | [NKON](https://www.nkon.nl/en/samsung-inr21700-58e-cc5493f101-5330mah-10-7a.html) |
| 2S BMS board with overcurrent protection | 1 | [Battery assembly](./battery.md#5-bms) | [AliExpress](https://www.aliexpress.com/item/1005001969463015.html) |
| Pure nickel strip 0.15 × 6–8 mm | ~30 cm | Pack welding | [NKON](https://www.nkon.nl/en/accessories/packaccessoires/battery-solder-strip/nikkel-battijersoldeerstrip-6mm.html) |
| 21700 insulating rings (fish paper) | 4 | On the positive ends | [NKON](https://www.nkon.nl/en/1x-20700-21700isolatiepapier-groen.html) |
| XT60 connector pair, female + male (or XT30) | 1 | Female on the battery, male on the rover | [AliExpress](https://www.aliexpress.com/w/wholesale-xt60-connector-pair.html) |
| Kapton tape | as needed | Strip insulation | [NKON](https://www.nkon.nl/en/1-rol-koptantape-10mm.html) |
| SPL-82 power splitter (2 in → 8 out) | 1 |  | [AliExpress](https://www.aliexpress.com/w/wholesale-spl-82-wire-connector.html) |
| MCR13-5-05 toggle switch (SPST ON-OFF, 15/32″ thread) | 1 |  | [AliExpress](https://www.aliexpress.com/w/wholesale-mcr13-toggle-switch.html) |

## Fasteners

| Part | Qty | Note | Where to buy |
|---|---:|---|---|
| Countersunk screw M3×12, ISO 10642 | 24 | Plate L1: motor brackets (16), battery case (4), columns from below (4) | [AliExpress](https://www.aliexpress.com/w/wholesale-m3x12-countersunk-hex-socket-screw.html) |
| Pan head screw M3×12, ISO 7045 | 8 | Battery cover (4), columns on top of L3 (4) | [AliExpress](https://www.aliexpress.com/item/1005002364568213.html) |
| Pan head screw M3×5, nylon, GB818 | 12 | L298N boards (8) and controller (4) to the plastic standoffs. Steel M3×6 ISO 7045 also works, do not overtighten | [AliExpress](https://www.aliexpress.com/item/1005004054222602.html) |
| Pan head screw M2.5×6, nylon, GB818 | 12 | Raspberry Pi stack (8), LiDAR (4) | [AliExpress](https://www.aliexpress.com/item/1005004054222602.html) |
| Hex nut M3, ISO 4032 | 16 | Motor brackets | [AliExpress](https://www.aliexpress.com/w/wholesale-m3-hex-nut.html) |
| Self-tapping screw Ø2×10 mm | 2 | SPL-82 to L1 (Ø1 holes). No longer than 10 mm or it comes out under the plate | [AliExpress](https://www.aliexpress.com/w/wholesale-self-tapping-screw-m2x10.html) |

## Standoffs and inserts

| Part | Qty | Note | Where to buy |
|---|---:|---|---|
| Plastic standoff M3×10 male-female, 5.5 hex, 6–8 mm thread | 12 | L298N (8), controller (4); glued into L1 | [AliExpress](https://www.aliexpress.com/item/1005003338216829.html) |
| Brass standoff M3×50 male-female, 5.5 hex | 4 | Columns L1–L2 | [AliExpress](https://www.aliexpress.com/item/1005008285877374.html) |
| Plastic standoff M3×50 female-female, 5.5 hex | 4 | Columns L2–L3, lower part | [AliExpress](https://www.aliexpress.com/item/1005007503377074.html) |
| Plastic standoff M3×30 male-female, 5.5 hex | 4 | Columns L2–L3, upper part | [AliExpress](https://www.aliexpress.com/item/1005003338216829.html) |
| Plastic standoff M2.5×10 female-female, 5 hex | 4 | Raspberry Pi to L2 | [AliExpress](https://www.aliexpress.com/item/1005007503377074.html) |
| Plastic standoff M2.5×24 male-female, 5 hex | 4 | Raspberry Pi → M.2 HAT+. M2.5×25 also works | [AliExpress](https://www.aliexpress.com/item/1005003338216829.html) |
| Plastic standoff M2.5×12 male-female, 5 hex | 4 | M.2 HAT+ → Power HAT | [AliExpress](https://www.aliexpress.com/item/1005003338216829.html) |
| Heat-set insert M3, L 5.7 mm, Ø 4.6 mm (brass) | 8 | Battery case: 4 on top, 4 below | [AliExpress](https://www.aliexpress.com/item/1005007763755345.html) |

The plastic standoffs and screws are black nylon. Tighten them by hand: the M2.5 nylon thread
strips easily.

## Wiring and consumables

| Part | Qty | Note | Where to buy |
|---|---:|---|---|
| PH2.0 4 pin pigtail (male), 15 cm | 8 | [Motor cable](./wiring.md#motor-cable) and [control cable](./wiring.md#motor-control-cable) | [AliExpress](https://de.aliexpress.com/item/1005001666194382.html) |
| PH2.0 3 pin cable, plugs on both ends, pin 1 ↔ 1 | 1 | [UART controller ↔ Power HAT](./wiring.md#uart-cable) | [AliExpress](https://www.aliexpress.com/w/wholesale-ph2.0-3pin-cable-double-head.html) |
| Silicone power wire 18 AWG, red and black | as needed | Power wiring and 8 × 15 cm for motor power | [AliExpress](https://www.aliexpress.com/w/wholesale-18awg-silicone-wire.html) |
| Wire ferrules | 8 + as needed | L298N terminals: motor power | [AliExpress](https://www.aliexpress.com/w/wholesale-insulated-ferrule-terminal.html) |
| Twin ferrules | 4 | L298N #1 → #2 power (2), control cable GND (2) | [AliExpress](https://www.aliexpress.com/w/wholesale-twin-ferrule-terminal.html) |
| Dupont female contacts + 1-pin housings | 12 | Motor control cables: ENA/ENB, IN1–IN4, crimped onto the pigtail | [AliExpress](https://www.aliexpress.com/w/wholesale-dupont-connector-kit.html) |
| JST PH cables | as needed | Chassis controller and Power HAT | [AliExpress](https://www.aliexpress.com/w/wholesale-jst-ph2.0-cable.html) |
| Heat-shrink tubing | as needed |  | [AliExpress](https://www.aliexpress.com/w/wholesale-heat-shrink-tube-kit.html) |
| Cable ties | as needed |  | [AliExpress](https://www.aliexpress.com/w/wholesale-cable-ties.html) |
| Superglue | as needed | Plastic standoffs on L1 | — |

Plate L1 uses countersunk hex socket screws (ISO 10642). When tightened, the head presses its own
countersink into the plywood and ends up flush with the plate, so the holes do not need to be
countersunk. All other screws are pan head Phillips screws (ISO 7045 or nylon GB818). The motor module
screws (M3×5, M4×10, M4×4) come with the motors. Do not replace the M3×5 screws with longer ones:
the thread in the motor face is only 3.6 mm deep.

## Tools

- Awl or centre punch, drill, drill bits Ø1, Ø2.5, Ø3, Ø6.5, Ø10, Ø12;
- jigsaw or needle file for the slots;
- side cutters (to trim the GPIO header pins);
- soldering iron with a heat-set insert tip;
- Phillips screwdriver, 2 mm hex key (ISO 10642 M3), 5 and 5.5 mm wrenches (standoff hexes), hex key for M4;
- multimeter.
