---
sidebar_position: 4
title: Battery assembly
---

# Battery assembly

:::danger Dangerous
Building a lithium battery yourself without experience is dangerous. A short circuit of 21700
cells delivers hundreds of amps and can cause burns, fire or an explosion. Everything described
below is done at your own risk.

If you can, buy a ready-made 2S2P 21700 battery (7.2 V) with a BMS and an XT60 connector and skip
steps 3–6.
:::

The battery is four 21700 cells in a 2S2P configuration (7.2 V nominal, 6.0–8.4 V) with a BMS
board in a 3D-printed case. It is mounted under plate L1.

## 1. Heat-set inserts on top of the case {#1-inserts-top}

![Step 1](/img/assembly/battery/1-inserts-top.png)

Melt four M3×5.7 heat-set inserts into the holes on top of the case with a soldering iron. Put the
insert on the hole, touch it with the tip and press it in gently and straight along the axis until
it is flush with the surface. Set the tip slightly hotter than the print temperature of the case
plastic. Do not overheat: the plastic around the insert will flow.

## 2. Heat-set inserts underneath, for the cover {#2-inserts-bottom}

![Step 2](/img/assembly/battery/2-inserts-bottom.png)

Turn the case open side up and melt four M3×5.7 heat-set inserts into the cover holes the same way.

## 3. Preparing the cells {#3-cells}

1. Use identical cells from one batch. Measure the voltage of each before connecting them: the
   difference must be no more than 0.05 V. Cells at different voltages connected in parallel will
   charge each other with a large current.
2. Stick an insulating paper ring (fish paper) on the positive end of each cell. The cell can is
   negative and reaches right up to the positive contact. Without a ring, a nickel strip pressed
   against the edge will short the cell.
3. Lay the cells out with the spacers as in the diagram below: cells 1–2 with plus on the left,
   cells 3–4 with plus on the right.

## 4. Welding {#4-welding}

![Welding diagram](/img/assembly/battery/welding.en.svg)

On the left there are two strips: B+ (plus of cells 1–2) and B− (minus of cells 3–4). On the right
there is one BM strip across all four cells: it connects the two parallel pairs in series.

- **Spot welding only.** Do not solder to the cells: heat damages them.
- **Pure nickel strip**, 0.15 × 6–8 mm. Nickel-plated steel looks the same but has several times
  the resistance and will heat up.
- **Tune the power** on strip offcuts and an old cell. A good spot does not come off by hand and
  does not burn through the cell can.
- **Two pairs of spots per cell end**, as in the diagram.
- **Order:** first the B+ and B− strips on the left, then the BM strip on the right. The B+ and B−
  strips must not touch: leave a gap between them and cover it with Kapton tape.
- **Safety:** non-conductive bench, no watches or rings, safety glasses, tools with insulated
  handles. Never put metal objects on the ends of the pack.

After welding, cover the strips with Kapton tape.

## 5. BMS board {#5-bms}

![BMS wiring](/img/assembly/battery/bms.en.svg)

A 2S BMS board with overcurrent protection protects the battery from overcharge, deep discharge
and short circuit.

1. Tin the nickel strips where you solder and solder the wires to the strips, not to the cells.
2. Connect in the order B−, BM, B+ unless the instructions for your board say otherwise. B− and B+
   use 18 AWG silicone wire, BM a thin 24–26 AWG wire.
3. Run 18 AWG wires from P+ and P− to the XT60 connector. If the board has no P+, take plus
   directly from B+.
4. Check with a multimeter: P+ to P− must read 6.0–8.4 V. Some BMS boards have to be "woken up"
   after connection by briefly plugging in a charger.

## 6. XT60 connector {#6-xt60}

- The battery gets the female XT60: its contacts are recessed in the housing and are harder to
  short by accident. The rover gets the male XT60.
- Solder one wire at a time and insulate each joint with heat shrink right away. Polarity is marked
  on the connector housing.
- The rover draws little current, so the smaller XT30 works too.
- Route the wires through the slot in the case.
- Charge the battery through the XT60 with a 2S Li-ion charger (8.4 V).

## 7. Case {#7-case}

Put the pack with the BMS into the case, route the wires through the slot and close the cover with
four M3×12 screws.

## Mounting on L1 {#mounting-on-l1}

Fix the case under L1 with four M3×12 countersunk screws. The screws go in from the top of the
plate into the inserts, heads flush with the plate.
