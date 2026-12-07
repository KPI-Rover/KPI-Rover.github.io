---
sidebar_position: 1
slug: /platform/assembly
title: Rover assembly
sidebar_label: Overview
description: Step-by-step KPI Rover assembly guide — 3D model, bill of materials, plate drill templates, chassis, Raspberry Pi stack and wiring.
---

import RoverViewer from '@site/src/components/RoverViewer';

# Rover assembly

The rover is built from three levels on A5 plywood plates:

- **L1 — chassis:** four motor modules, battery, motor drivers, chassis controller, power distribution;
- **L2 — computer:** Raspberry Pi 5 with M.2 HAT+ and Power HAT;
- **L3 — sensors:** RPLIDAR C1 LiDAR.

Assemble the rover in the order of the pages in this section:

1. [Bill of materials (BOM)](./bom.md) — what to buy and print, tools.
2. [Structure assembly](./structure.md) — plates, motor modules, L1 electronics, columns, levels L2 and L3.
3. [Battery assembly](./battery.md) — case, cells, heat-set inserts.
4. [Raspberry Pi stack assembly](./raspberry-pi.md) — Raspberry Pi 5, M.2 HAT+ and Power HAT on plate L2.
5. [Wiring](./wiring.md) — power, motors, encoders, communication.
6. [First power-on](./first-power-on.md) — checks before the first start.

You can rotate the model below, hide levels and explode it into subassemblies. Hover over a part
to see its name.

<RoverViewer />

**Downloads:**

- [Drill templates for plates L1, L2, L3 (PDF, A4)](pathname:///files/kpi-rover-drill-templates.pdf)
- 3D-printed battery case: [body](pathname:///files/battery-case-body.stl),
  [cover](pathname:///files/battery-case-cover.stl), [21700 spacer](pathname:///files/battery-21700-spacer.stl)
- [Rover 3D model (GLB)](pathname:///models/kpi-rover.glb)

## Updating the files from the model

The files in this section are generated from the Fusion model by the scripts in `www/tools/assembly/`:

1. `fusion_export.py` — run in Fusion. Exports the plate outlines, the mesh and the STL files to `%TEMP%`.
2. `build_glb.py` — builds `static/models/kpi-rover.glb`.
3. Drill templates — the drawings `KPI-Rover-DrillTemplate-L1/L2/L3` in the `Drawings` folder of the
   Fusion project. `export_drawings.py` (in Fusion) exports them to PDF, `merge_drawings.py` checks the
   100 mm scales and builds `static/files/kpi-rover-drill-templates.pdf`. The scales on the drawings are
   the sheet sketch `Rulers`.
4. Step illustrations — `tools/assembly/steps/`: `extract_parts.py` picks parts from the Fusion mesh
   using a steps file (`steps_rpi.json`, `steps_structure.json`, `steps_battery.json`, `steps_battery_bottom.json`), `render.js` draws PNGs into `static/img/assembly/`.
5. Cable and power diagrams — `tools/assembly/cables/motor_cable.py`, `control_cable.py`, `uart_cable.py`, `power.py` and `battery_pack.py` draw the SVGs in both languages into
   `static/img/assembly/wiring/`.
