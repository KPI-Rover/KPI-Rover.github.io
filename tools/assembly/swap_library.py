"""Fusion-скрипт: замінює саморобні гвинти й гайки бібліотечними (Insert → Fastener).

Людина вставляє по одному екземпляру кожного типорозміру будь-де. Для кожної старої деталі скрипт:
  * знаходить точку контакту на осі: для гвинта — площину під головкою (на відстані L від кінця),
    для гайки — грань, що збігається з кромкою отвору сусідньої деталі;
  * знаходить кромку-коло сусідньої деталі (з її з'єднань) з центром у цій точці;
  * додає копію бібліотечного компонента в ту саму підзбірку, з'єднує rigid-з'єднанням кромку
    контакту нової деталі з цією кромкою, підбирає isFlipped за напрямком осі;
  * видаляє стару деталь.

Виклик через Fusion MCP: runpy.run_path(шлях)["run"](PREFIX, LIMIT, DRY).
"""
import adsk.core, adsk.fusion

C = adsk.core.Curve3DTypes.Circle3DCurveType
CENTER = adsk.fusion.JointKeyPointTypes.CenterKeyPoint

# префікс старого компонента -> (фрагмент імені бібліотечного компонента, L мм або None для гайки)
MAP = {
    'screw_DIN7985_M2.5x6': ('ISO 7045 - M2.5 x 6 ', 6.0),
    'screw_DIN7985_M3x6': ('ISO 7045 - M3 x 6 ', 6.0),
    'screw_DIN7985_M3x12': ('ISO 7045 - M3 x 12 ', 12.0),
    'nut_ISO4032_M3': ('ISO 4032 - M3', None),
}
TOL = 0.002  # см


def circles(o):
    out = []
    for b in o.bRepBodies:
        for e in b.edges:
            g = e.geometry
            if g and g.curveType == C:
                out.append((e, g))
    return out


def axis_info(cs):
    """Центри кіл на осі деталі: список (точка, [ребра]), крайні точки, напрямок осі."""
    pts = []
    for e, g in cs:
        for p in pts:
            if p[0].distanceTo(g.center) < TOL:
                p[1].append((e, g))
                break
        else:
            pts.append((g.center, [(e, g)]))
    n = cs[0][1].normal
    proj = lambda p: p.asVector().dotProduct(n)
    pts.sort(key=lambda p: proj(p[0]))
    return pts, n


def contact(o, L):
    """(точка контакту, точка «кінця» — протилежний бік, ребра в точці контакту)."""
    pts, n = axis_info(circles(o))
    lo, hi = pts[0], pts[-1]
    if L is None:
        return [(lo, hi), (hi, lo)]
    res = []
    for tip, other in ((lo, hi), (hi, lo)):
        for p in pts:
            if abs(p[0].distanceTo(tip[0]) - L / 10) < 0.01:
                res.append((p, tip))
    return res


def run(PREFIX, LIMIT, DRY=True):
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    root = d.rootComponent
    lib_name, L = next(v for k, v in MAP.items() if PREFIX.startswith(k))
    occs = list(root.allOccurrences)
    src = next(o for o in occs if lib_name in o.component.name and o.definition
               and 'Fastener' in o.definition.objectType)
    new_comp = src.component
    partners = {}
    for j in list(root.allJoints) + list(root.allAsBuiltJoints):
        try:
            a, b = j.occurrenceOne, j.occurrenceTwo
        except RuntimeError:  # з'єднання з геометрією кореневого компонента
            continue
        if a and b:
            partners.setdefault(a.fullPathName, []).append(b)
            partners.setdefault(b.fullPathName, []).append(a)
    olds = [o for o in occs if o.component.name.startswith(PREFIX)]
    done = 0
    for old in olds:
        if done >= LIMIT:
            break
        found = None
        for (cp, cedges), (tp, _) in contact(old, L):
            for po in partners.get(old.fullPathName, []):
                if po.component.name.startswith(PREFIX):
                    continue
                for e, g in circles(po):
                    if g.center.distanceTo(cp) < TOL and abs(abs(g.normal.dotProduct(cedges[0][1].normal)) - 1) < 1e-3:
                        found = (cp, tp, e, po, 0.0)
                        break
                if found:
                    break
            if found:
                break
        if not found:
            # опора не серед з'єднань: шукаємо по геометрії в тому самому ярусі
            level = old.fullPathName.split('+')[0]
            for (cp, cedges), (tp, _) in contact(old, L):
                for po in occs:
                    nm = po.component.name.lower()
                    if po.fullPathName == old.fullPathName or not po.fullPathName.startswith(level + '+') \
                            or 'screw' in nm or 'nut' in nm or (po.definition and 'Fastener' in po.definition.objectType):
                        continue
                    if not any(_inside(b.boundingBox, cp) for b in po.bRepBodies):
                        continue
                    for e, g in circles(po):
                        if g.center.distanceTo(cp) < TOL and abs(abs(g.normal.dotProduct(cedges[0][1].normal)) - 1) < 1e-3:
                            found = (cp, tp, e, po, 0.0)
                            break
                    if found:
                        break
                if found:
                    break
        if not found:
            # опора без отвору (плата без отворів у моделі): найближче коло сусідньої деталі на тій самій
            # осі, з'єднання зі зміщенням уздовж осі
            for (cp, cedges), (tp, _) in contact(old, L):
                nrm = cedges[0][1].normal
                for po in partners.get(old.fullPathName, []):
                    for e, g in circles(po):
                        v = cp.vectorTo(g.center)
                        along = v.dotProduct(nrm)
                        if abs(abs(g.normal.dotProduct(nrm)) - 1) < 1e-3 and \
                                (v.length ** 2 - along ** 2) ** 0.5 < TOL and abs(along) > TOL and \
                                (found is None or abs(along) < found[4]):
                            found = (cp, tp, e, po, abs(along))
        if not found:
            print('NOPARTNER', old.fullPathName, [p.name for p in partners.get(old.fullPathName, [])])
            continue
        cp, tp, e2, po, off = found
        if DRY:
            print('ok', old.fullPathName, '->', po.name, 'offset mm', round(off * 10, 3))
            done += 1
            continue
        parent = old.assemblyContext
        pcomp = parent.component if parent else root
        nat = pcomp.occurrences.addExistingComponent(new_comp, adsk.core.Matrix3D.create())
        p = nat.createForAssemblyContext(parent) if parent else nat
        # кромка контакту нової деталі: для гвинта — коло під головкою (локальна z=0, найбільше),
        # для гайки — найбільше коло на грані z=0
        pts, n = axis_info(circles(p))
        cands = contact(p, L)
        best = None
        for (ncp, nedges), (ntp, _) in cands:
            e1 = max(nedges, key=lambda x: x[1].radius)[0]
            for flip, sgn in ((False, 1), (True, 1), (False, -1), (True, -1)):
                if sgn < 0 and not off:
                    continue
                ji = root.joints.createInput(adsk.fusion.JointGeometry.createByCurve(e1, CENTER),
                                             adsk.fusion.JointGeometry.createByCurve(e2, CENTER))
                ji.setAsRigidJointMotion()
                ji.isFlipped = flip
                if off:
                    ji.offset = adsk.core.ValueInput.createByReal(sgn * off)
                j = root.joints.add(ji)
                # перевірка: протилежний кінець нової деталі в той самий бік, що й у старої
                npts, _ = axis_info(circles(p))
                far = max((q[0] for q in npts), key=lambda q: q.distanceTo(cp))
                v_new = cp.vectorTo(far); v_old = cp.vectorTo(tp)
                ok = cp.distanceTo(min((q[0] for q in npts), key=lambda q: q.distanceTo(cp))) < TOL \
                    and v_new.dotProduct(v_old) > 0
                if ok:
                    best = j
                    break
                j.deleteMe()
            if best:
                break
        if not best:
            raise RuntimeError('cannot place ' + old.fullPathName)
        name = old.fullPathName
        old.deleteMe()
        print('OK', name, '->', p.name, 'on', po.name)
        done += 1
    print(PREFIX, 'done', done, 'of', len(olds))


def _inside(bb, p, eps=0.01):
    return (bb.minPoint.x - eps <= p.x <= bb.maxPoint.x + eps and bb.minPoint.y - eps <= p.y <= bb.maxPoint.y + eps
            and bb.minPoint.z - eps <= p.z <= bb.maxPoint.z + eps)
