---
sidebar_position: 5
title: Raspberry Pi stack assembly
---

# Raspberry Pi stack assembly

The Raspberry Pi stack is assembled separately on the bench, directly on plate L2. The plate with
the stack is then put on the chassis ([Structure assembly](./structure.md)). Order from bottom to top:
**plate L2 → M2.5×10 standoffs → Raspberry Pi 5 → M2.5×24 standoffs → M.2 HAT+ → M2.5×12 standoffs → Power HAT → M2.5×6 screws.**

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

## 4. M.2 HAT+ {#4-m2-hat}

![Step 4](/img/assembly/rpi/4-hat-plus.png)

Install the NVMe SSD in the M.2 HAT+. Connect the PCIe ribbon cable to the Raspberry Pi and put
the HAT+ on the M2.5×24 standoffs.

## 5. Power HAT {#5-power-hat}

![Step 5](/img/assembly/rpi/5-power-hat.png)

Screw in four M2.5×12 male-female standoffs and mount the
[Power HAT](../rpi_power_hat/overview.md) on top, on the 40-pin header. If the header does not
reach, use a GPIO extender.

## 6. Screws {#6-screws}

![Step 6](/img/assembly/rpi/6-screws.png)

Fix the Power HAT with four M2.5×6 screws.
