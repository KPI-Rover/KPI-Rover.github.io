"""Fusion-скрипт: замінює as-built з'єднання на rigid-з'єднання між кромками отворів.

Виклик через Fusion MCP: runpy.run_path(шлях)["run"](ONE, TWO, LIMIT, PARTNER=None), де ONE/TWO —
префікси імен компонентів as-built з'єднання. Деталь не повинна зрушити (перевіряється).
"""
import math
import adsk.core, adsk.fusion

C = adsk.core.Curve3DTypes.Circle3DCurveType
CENTER = adsk.fusion.JointKeyPointTypes.CenterKeyPoint


def circles(o):
    for b in o.bRepBodies:
        for e in b.edges:
            g = e.geometry
            if g and g.curveType == C and abs(g.normal.z) > 0.99:
                yield e, g


def key(g):
    return (round(g.center.x, 3), round(g.center.y, 3), round(g.center.z, 3))


def sample(o):
    b = o.bRepBodies.item(0)
    vs = b.vertices
    n = vs.count
    return [vs.item(i).geometry.copy() for i in (0, n // 3, 2 * n // 3)]


def err(o, before):
    return max(p.distanceTo(q) for p, q in zip(sample(o), before))


def run(ONE, TWO, LIMIT, PARTNER=None):
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    root = d.rootComponent
    todo = [j for j in root.allAsBuiltJoints
            if j.occurrenceOne.component.name.startswith(ONE) and j.occurrenceTwo.component.name.startswith(TWO)]
    done = 0
    for aj in todo[:LIMIT]:
        o1, o2 = aj.occurrenceOne, aj.occurrenceTwo
        if PARTNER:
            o2 = next(o for o in root.allOccurrences if o.component.name.startswith(PARTNER))
        c2 = {}
        for e, g in circles(o2):
            c2.setdefault(key(g), []).append((e, g))
        best = None
        for e, g in circles(o1):
            for e2, g2 in c2.get(key(g), []):
                if best is None or g.radius < best[1].radius:
                    best = (e, g, e2, g2)
        if best is None:
            print('NOPAIR', o1.fullPathName)
            continue
        e1, g1, e2, g2 = best
        before = sample(o1)
        name = o1.fullPathName
        aj.deleteMe()
        def add(flip, ang):
            ji = root.joints.createInput(adsk.fusion.JointGeometry.createByCurve(e1, CENTER),
                                         adsk.fusion.JointGeometry.createByCurve(e2, CENTER))
            ji.setAsRigidJointMotion()
            ji.isFlipped = flip
            ji.angle = adsk.core.ValueInput.createByReal(ang)
            j = root.joints.add(ji)
            return j, err(o1, before)
        res = []
        for flip in (False, True):
            j, er = add(flip, 0)
            if er < 1e-4:
                break
            after = sample(o1)
            j.deleteMe()
            res.append((flip, after))
        else:
            c, n = g2.center, g2.normal
            cands = []
            for flip, after in res:
                for p, q in zip(before, after):
                    a = c.vectorTo(p); b = c.vectorTo(q)
                    a.subtract(_scaled(n, a.dotProduct(n)))
                    b.subtract(_scaled(n, b.dotProduct(n)))
                    if a.length > 1e-2 and b.length > 1e-2:
                        ang = math.atan2(b.crossProduct(a).dotProduct(n), b.dotProduct(a))
                        cands += [(flip, ang), (flip, -ang)]
                        break
            j = None
            for flip, ang in cands:
                if j:
                    j.deleteMe()
                j, er = add(flip, ang)
                if er < 1e-4:
                    break
        print(('OK ' if er < 1e-4 else 'MOVED ') + name, round(er * 10, 4), 'mm', j.name)
        done += 1
    print('converted', done, 'of', len(todo))


def _scaled(n, s):
    v = n.copy()
    v.scaleBy(s)
    return v
