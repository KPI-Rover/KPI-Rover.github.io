---
sidebar_position: 5
title: Raspberry Pi stack assembly
---

# Raspberry Pi stack assembly

The Raspberry Pi stack is assembled separately on the bench, directly on plate L2. The plate with
the stack is then put on the chassis ([Structure assembly](./structure.md)). Order from bottom to top:
**plate L2 → M2.5×10 standoffs → Raspberry Pi 5 → M2.5×24 standoffs and two GPIO headers → M.2 HAT+ → M2.5×12 standoffs → Power HAT → M2.5×6 screws.**

The standoffs and screws of the stack are nylon. Tighten them by hand, without force: an M2.5
thread in nylon strips easily.

In the pictures, what is already assembled is grey and the parts of the current step are black.
A dashed line is the axis along which a part is installed. The box lists the fasteners for the
step and their quantity.

## 1. Cooler {#1-cooler}

![Step 1](/img/assembly/rpi/1-cooler.png)

Install the Active Cooler on the Raspberry Pi 5 following the assembly instructions that come
with the cooler. Do not forget to stick the thermal pads on the chips and remove their protective
film, otherwise the processor will overheat. Snap the cooler push pins into the board holes and
connect the fan cable to the FAN connector.

## 2. Standoffs on plate L2 {#2-standoffs-on-plate-l2}

![Step 2](/img/assembly/rpi/2-base-standoffs.png)

Fix four M2.5×10 female-female standoffs to plate L2 with M2.5×6 screws from below (Ø2.5 holes
near the centre of the plate).

## 3. Raspberry Pi {#3-raspberry-pi}

![Step 3](/img/assembly/rpi/3-pi.png)

Put the Raspberry Pi on the standoffs. Screw four M2.5×24 male-female standoffs through its
mounting holes.

## 4. GPIO headers {#4-gpio}

![Step 4](/img/assembly/rpi/4-gpio.png)

The GPIO signals reach the Power HAT through the M.2 HAT+ via two 2×20 headers with long pins
(extra tall stacking header: 8.5 mm socket, 11 mm pins):

- the **lower** one goes with its socket onto the Raspberry Pi GPIO, its pins pointing up;
- the **upper** one goes with its socket onto the pins of the lower one, and its pins pass through
  the GPIO holes of the M.2 HAT+ and on into the Power HAT socket.

With untrimmed pins on the lower header the gap between the Raspberry Pi and the M.2 HAT+ is about
30 mm, while the standoffs are 24 mm. So shorten the pins of the **lower** header with side cutters:

1. With the headers off the board, trim the pins of the lower one evenly, 1–2 mm at a time.
2. Put the two headers together, fit them on the Raspberry Pi and try the M.2 HAT+: it must rest
   on the M2.5×24 standoffs with no gap instead of sitting on the header.
3. Repeat until the HAT+ rests on the standoffs. Do not overdo it: the pins must still go at least
   4–5 mm into the socket of the upper header.

The pins of the upper header are not trimmed.

:::tip
M2.5×25 standoffs also work; then trim the pins 1 mm less.
:::

## 5. M.2 HAT+ {#5-m2-hat}

![Step 5](/img/assembly/rpi/5-hat-plus.png)

Install the NVMe SSD in the M.2 HAT+. Connect the PCIe ribbon cable to the Raspberry Pi and put
the HAT+ on the M2.5×24 standoffs so that the pins of the upper GPIO header pass through its GPIO holes.

## 6. Power HAT {#6-power-hat}

![Step 6](/img/assembly/rpi/6-power-hat.png)

Screw in four M2.5×12 male-female standoffs and mount the
[Power HAT](../rpi_power_hat/overview.md) on top: its GPIO socket goes onto the pins of the upper
header that stick out above the M.2 HAT+.

## 7. Screws {#7-screws}

![Step 7](/img/assembly/rpi/7-screws.png)

Fix the Power HAT with four M2.5×6 screws.
