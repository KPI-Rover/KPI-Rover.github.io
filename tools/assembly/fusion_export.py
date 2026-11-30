"""Скрипт для Autodesk Fusion: вивантажує дані для сторінки збірки KPI Rover.

Запуск: у Fusion відкрити `KPI-Rover-URDF`, потім Utilities → Scripts and Add-Ins
(або через Fusion MCP, featureType=script, readOnly=true). Дизайн не змінюється.

Результат у %TEMP%:
  kpi_plates.json, kpi_tb.json                 — для drill_templates.py (скопіювати в data/);
  kpi_mesh.json + kpi_mesh.bin                 — для build_glb.py;
  kpi_stl/*.stl                                — друковані деталі корпусу АКБ.
"""
import array
import json
import os

import adsk.core
import adsk.fusion

STL = {'Case - Body:1': 'battery-case-body', 'Case - Cover:1': 'battery-case-cover',
       '21700 Space Holder v1:1': 'battery-21700-spacer'}


def is_plane(f, up):
    if f.geometry.surfaceType != adsk.core.SurfaceTypes.PlaneSurfaceType or f.area < 100:
        return False
    n = f.evaluator.getNormalAtPoint(f.pointOnFace)[1]
    return n.z > 0.9 if up else n.z < -0.9


def export_plates(root, tmp):
    plates, tb = {}, {}
    for o in root.allOccurrences:
        if not o.name.startswith('Plywood'):
            continue
        b = o.bRepBodies.item(0)
        bb = b.boundingBox
        top = next(f for f in b.faces if is_plane(f, True))
        plate = {'name': o.fullPathName, 'thick_mm': round((bb.maxPoint.z - bb.minPoint.z) * 10, 2), 'loops': []}
        for lp in top.loops:
            L = {'outer': lp.isOuter, 'circles': [], 'polys': []}
            for e in lp.edges:
                g = e.geometry
                if g.curveType == adsk.core.Curve3DTypes.Circle3DCurveType:
                    L['circles'].append([round(g.center.x * 10, 3), round(g.center.y * 10, 3), round(g.radius * 10, 3)])
                else:
                    ev = e.evaluator
                    _, s, en = ev.getParameterExtents()
                    _, pts = ev.getStrokes(s, en, 0.002)
                    L['polys'].append([[round(p.x * 10, 3), round(p.y * 10, 3)] for p in pts])
            plate['loops'].append(L)
        plates[o.name] = plate
        res = {}
        for side, up in (('top', True), ('bottom', False)):
            face = next(f for f in b.faces if is_plane(f, up))
            res[side] = [[round(e.geometry.center.x * 10, 3), round(e.geometry.center.y * 10, 3),
                          round(e.geometry.radius * 20, 3)]
                         for lp in face.loops if not lp.isOuter for e in lp.edges
                         if e.geometry.curveType == adsk.core.Curve3DTypes.Circle3DCurveType]
        tb[o.name] = res
    json.dump(plates, open(os.path.join(tmp, 'kpi_plates.json'), 'w'))
    json.dump(tb, open(os.path.join(tmp, 'kpi_tb.json'), 'w'))



def color_of(b):
    a = b.appearance
    if a:
        for p in a.appearanceProperties:
            if p.objectType == adsk.core.ColorProperty.classType() and p.value:
                c = p.value
                return [c.red / 255, c.green / 255, c.blue / 255, c.opacity / 255 if c.opacity else 1]
    return [0.7, 0.7, 0.7, 1]


def shown(o):
    """Видимість деталі без урахування ярусів верхнього рівня: ярус можна сховати під час роботи."""
    while o.assemblyContext:
        if not o.isLightBulbOn:
            return False
        o = o.assemblyContext
    return True


def export_mesh(root, tmp):
    meta, off = [], 0
    with open(os.path.join(tmp, 'kpi_mesh.bin'), 'wb') as f:
        for o in root.allOccurrences:
            if not shown(o):
                continue
            for b in o.bRepBodies:
                if not b.isLightBulbOn:
                    continue
                mc = b.meshManager.createMeshCalculator()
                mc.setQuality(adsk.fusion.TriangleMeshQualityOptions.LowQualityTriangleMesh)
                m = mc.calculate()
                v = array.array('f', m.nodeCoordinatesAsFloat).tobytes()
                n = array.array('f', m.normalVectorsAsFloat).tobytes()
                i = array.array('I', m.nodeIndices).tobytes()
                if not i:
                    continue
                f.write(v + n + i)
                meta.append({'path': o.fullPathName, 'body': b.name, 'color': color_of(b), 'off': off,
                             'nv': len(v) // 12, 'ni': len(i) // 4})
                off += len(v) + len(n) + len(i)
    json.dump(meta, open(os.path.join(tmp, 'kpi_mesh.json'), 'w'))


def export_stl(design, root, tmp):
    d = os.path.join(tmp, 'kpi_stl')
    os.makedirs(d, exist_ok=True)
    em = design.exportManager
    done = set()
    for o in root.allOccurrences:
        if o.name in STL and o.name not in done:
            opt = em.createSTLExportOptions(o.component.bRepBodies.item(0), os.path.join(d, STL[o.name] + '.stl'))
            opt.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementMedium
            opt.isBinaryFormat = True
            em.execute(opt)
            done.add(o.name)


def run(_context: str):
    design = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    root = design.rootComponent
    tmp = os.environ['TEMP']
    export_plates(root, tmp)
    export_mesh(root, tmp)
    export_stl(design, root, tmp)
    print('done:', tmp)
