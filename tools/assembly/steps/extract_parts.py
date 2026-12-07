#!/usr/bin/env python3
"""Вибирає з сітки Fusion (kpi_mesh.json/bin, див. fusion_export.py) деталі для ілюстрацій кроків
і групує їх за правилами з файла кроків (steps_*.json, поле "groups").

Кожна група: {"match": regex по шляху деталі, "zmin"/"zmax": межі по Z центру тіла, мм,
"near": [[x, y], ...] — центр тіла в межах 2 мм від однієї з точок, "share": true — тіло лишається
доступним і для наступних груп}. На рівні файла: "rotate_x180": true — перевернути модель на 180°
навколо осі X (zmin/zmax тоді рахуються вже для перевернутої моделі). Інакше деталь потрапляє лише в першу групу, що підійшла. Вихід — JSON для render.html: для кожної групи
список тіл {inst: шлях екземпляра, pos: base64 float32 (мм, Z вгору), idx: base64 uint32}.

Запуск: python3 extract_parts.py <dir з kpi_mesh.*> steps_rpi.json parts_rpi.json
Потрібно: numpy.
"""
import base64
import json
import os
import re
import sys

import numpy as np


def main():
    src, spec_path, out = sys.argv[1:4]
    spec = json.load(open(spec_path))
    meta = json.load(open(os.path.join(src, "kpi_mesh.json")))
    raw = open(os.path.join(src, "kpi_mesh.bin"), "rb").read()
    rules = [(name, re.compile(g["match"]), g) for name, g in spec["groups"].items()]
    groups = {name: [] for name in spec["groups"]}
    for m in meta:
        o, nv, ni = m["off"], m["nv"], m["ni"]
        v = np.frombuffer(raw, np.float32, nv * 3, o).reshape(-1, 3) * 10.0  # см -> мм
        if spec.get("rotate_x180"):  # перевернути модель (корпус дном догори): поворот на 180° навколо X
            v = v * np.array([1.0, -1.0, -1.0], np.float32)
        c = (v.min(0) + v.max(0)) / 2
        zc = float(c[2])
        for name, rx, g in rules:
            near = g.get("near")
            if near and not any(abs(c[0] - x) < 2 and abs(c[1] - y) < 2 for x, y in near):
                continue
            if rx.search(m["path"]) and g.get("zmin", -1e9) <= zc <= g.get("zmax", 1e9):
                idx = np.frombuffer(raw, np.uint32, ni, o + nv * 24)  # далі нормалі, потім індекси
                groups[name].append({
                    "inst": m["path"],
                    "pos": base64.b64encode(v.astype(np.float32).tobytes()).decode(),
                    "idx": base64.b64encode(idx.astype(np.uint32).tobytes()).decode(),
                })
                if not g.get("share"):
                    break
    for name, bodies in groups.items():
        print(f"{name:14s} bodies {len(bodies):4d} instances {len({b['inst'] for b in bodies})}")
        if not bodies:
            sys.exit(f"group {name} is empty")
    json.dump(groups, open(out, "w"))
    print("written", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
