#!/usr/bin/env python3
"""Збирає GLB для 3D-переглядача з сітки, вивантаженої з Fusion скриптом fusion_export_mesh.py.

Вхід:  kpi_mesh.json + kpi_mesh.bin (тіла у світових координатах, см, Z вгору).
Вихід: GLB (метри, Y вгору). Вузли згруповано як  <Level-N>/<вузол збірки>, що дозволяє
переглядачу розносити збірку по шарах. Позиції квантовано в int16 (KHR_mesh_quantization),
нормалі не зберігаються — переглядач рахує їх сам.

Запуск: python3 build_glb.py <dir з kpi_mesh.*> ../../static/models/kpi-rover.glb
Потрібно: numpy.
"""
import json
import os
import re
import struct
import sys
from collections import OrderedDict

import numpy as np


def clean(name):
    return re.sub(r":\d+$", "", name)


def main():
    src, out = sys.argv[1], sys.argv[2]
    meta = json.load(open(os.path.join(src, "kpi_mesh.json")))
    raw = open(os.path.join(src, "kpi_mesh.bin"), "rb").read()

    # (level, group, color) -> lists of (verts, idx)
    buckets = OrderedDict()
    for m in meta:
        parts = m["path"].split("+")
        level = parts[0]
        group = parts[1] if len(parts) > 1 else parts[0]
        col = tuple(round(c, 3) for c in m["color"])
        o = m["off"]
        nv, ni = m["nv"], m["ni"]
        v = np.frombuffer(raw, np.float32, nv * 3, o).reshape(-1, 3)
        idx = np.frombuffer(raw, np.uint32, ni, o + nv * 12 * 2)
        buckets.setdefault((level, group, col), []).append((v, idx))

    allv = np.concatenate([v for b in buckets.values() for v, _ in b])
    # Fusion (см, Z вгору) -> glTF (м, Y вгору)
    def conv(v):
        return np.stack([v[:, 0], v[:, 2], -v[:, 1]], axis=1) / 100.0

    g = conv(allv)
    lo, hi = g.min(0), g.max(0)
    scale = float((hi - lo).max() / 65534.0)
    offset = ((lo + hi) / 2).astype(np.float64)

    bin_chunks = []
    bin_len = 0

    def add(buf):
        nonlocal bin_len
        pad = (-len(buf)) % 4
        bin_chunks.append(buf + b"\0" * pad)
        start = bin_len
        bin_len += len(buf) + pad
        return start, len(buf)

    gltf = {
        "asset": {"version": "2.0", "generator": "kpi-rover build_glb.py"},
        "extensionsUsed": ["KHR_mesh_quantization"],
        "extensionsRequired": ["KHR_mesh_quantization"],
        "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [], "meshes": [], "materials": [], "accessors": [], "bufferViews": [],
        "buffers": [],
    }
    mat_ids = {}

    def material(col):
        if col not in mat_ids:
            r, gg, b, a = col
            m = {"pbrMetallicRoughness": {"baseColorFactor": [r, gg, b, a], "metallicFactor": 0.1,
                                          "roughnessFactor": 0.7}, "doubleSided": True}
            if a < 0.99:
                m["alphaMode"] = "BLEND"
            mat_ids[col] = len(gltf["materials"])
            gltf["materials"].append(m)
        return mat_ids[col]

    root = {"name": "KPI-Rover", "children": [], "translation": (-offset).tolist()}
    gltf["nodes"].append(root)
    # Квантування: вузол-обгортка масштабує int16 у метри
    qnode = {"name": "quantized", "children": [], "scale": [scale] * 3, "translation": offset.tolist()}
    gltf["nodes"].append(qnode)
    root["children"].append(1)
    level_nodes, group_nodes = {}, {}

    tris = 0
    for (level, group, col), items in buckets.items():
        if level not in level_nodes:
            level_nodes[level] = len(gltf["nodes"])
            gltf["nodes"].append({"name": clean(level), "children": []})
            qnode["children"].append(level_nodes[level])
        gk = (level, group)
        if gk not in group_nodes:
            group_nodes[gk] = len(gltf["nodes"])
            gltf["nodes"].append({"name": clean(group), "children": [], "extras": {"level": clean(level)}})
            gltf["nodes"][level_nodes[level]]["children"].append(group_nodes[gk])
        # merge
        vs, ids, base = [], [], 0
        for v, idx in items:
            vs.append(v)
            ids.append(idx.astype(np.uint32) + base)
            base += len(v)
        v = conv(np.concatenate(vs))
        q = np.round((v - offset) / scale).astype(np.int16)
        idx = np.concatenate(ids)
        tris += len(idx) // 3
        # int16 vec3 потребує вирівнювання по 4 байти на елемент -> padding до vec4
        q4 = np.zeros((len(q), 4), np.int16)
        q4[:, :3] = q
        s, l = add(q4.tobytes())
        bvp = len(gltf["bufferViews"])
        gltf["bufferViews"].append({"buffer": 0, "byteOffset": s, "byteLength": l, "byteStride": 8,
                                    "target": 34962})
        acc_p = len(gltf["accessors"])
        gltf["accessors"].append({"bufferView": bvp, "componentType": 5122, "count": len(q), "type": "VEC3",
                                  "min": [int(x) for x in q.min(0)], "max": [int(x) for x in q.max(0)]})
        if base < 65536:
            ib, ct = idx.astype(np.uint16).tobytes(), 5123
        else:
            ib, ct = idx.astype(np.uint32).tobytes(), 5125
        s, l = add(ib)
        bvi = len(gltf["bufferViews"])
        gltf["bufferViews"].append({"buffer": 0, "byteOffset": s, "byteLength": l, "target": 34963})
        acc_i = len(gltf["accessors"])
        gltf["accessors"].append({"bufferView": bvi, "componentType": ct, "count": len(idx), "type": "SCALAR"})
        mesh_id = len(gltf["meshes"])
        gltf["meshes"].append({"primitives": [{"attributes": {"POSITION": acc_p}, "indices": acc_i,
                                               "material": material(col)}]})
        nid = len(gltf["nodes"])
        gltf["nodes"].append({"mesh": mesh_id})
        gltf["nodes"][group_nodes[gk]]["children"].append(nid)

    binary = b"".join(bin_chunks)
    gltf["buffers"].append({"byteLength": len(binary)})
    js = json.dumps(gltf, separators=(",", ":")).encode()
    js += b" " * ((-len(js)) % 4)
    total = 12 + 8 + len(js) + 8 + len(binary)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, total))
        f.write(struct.pack("<II", len(js), 0x4E4F534A))
        f.write(js)
        f.write(struct.pack("<II", len(binary), 0x004E4942))
        f.write(binary)
    print(f"{out}: {total/1e6:.1f} MB, {tris} triangles, {len(gltf['meshes'])} meshes, "
          f"{len(gltf['materials'])} materials, groups: {len(group_nodes)}")


if __name__ == "__main__":
    main()
