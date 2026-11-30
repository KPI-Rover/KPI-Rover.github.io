"""Fusion-скрипт: замінює гвинти з циліндричною головкою на L1 потайними ISO 10642.

Бібліотечний гвинт вставляється вручну (Insert → Fastener), один екземпляр будь-де.
Скрипт копіює його компонент у `Fasteners L1`, прив'язує кромку верхньої грані головки до кромки
отвору L1 (головка врівень з плитою) і видаляє старий гвинт. Кінець потайного гвинта збігається
з кінцем старого (довжина потайного рахується з головкою), це перевіряється.

Виклик через Fusion MCP: runpy.run_path(шлях)["run"](LIMIT).
"""
import adsk.core, adsk.fusion

C = adsk.core.Curve3DTypes.Circle3DCurveType
CENTER = adsk.fusion.JointKeyPointTypes.CenterKeyPoint
OLD = 'screw_DIN7985_M3x12'
PLATE = 'Plywood-A5'
NEW = 'ISO 10642 - M3 x 12'


def circles(o, r_mm=None):
    for b in o.bRepBodies:
        for e in b.edges:
            g = e.geometry
            if g and g.curveType == C and abs(g.normal.z) > 0.99 and \
                    (r_mm is None or abs(g.radius * 20 - r_mm) < 0.05):
                yield e, g


def key(p):
    return (round(p.x, 3), round(p.y, 3), round(p.z, 3))


def run(LIMIT):
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    root = d.rootComponent
    occs = list(root.allOccurrences)
    lib = [o for o in occs if NEW in o.component.name]
    new_comp = lib[0].component
    fast = next(o for o in occs if o.fullPathName == 'Level-1:1+Fasteners L1:1')
    plate = next(o for o in occs if o.component.name == PLATE)
    holes = {}
    for e, g in circles(plate):
        holes.setdefault(key(g.center), e)
    olds = [o for o in occs if o.component.name == OLD and o.fullPathName.startswith('Level-1:1+')]
    done = 0
    for old in olds:
        if done >= LIMIT:
            break
        cs = list(circles(old, 3.0))
        face = [(e, g) for e, g in cs if key(g.center) in holes]
        if not face:
            continue  # гвинт кришки АКБ, не в плиті
        e2 = holes[key(face[0][1].center)]
        tip = next(g.center for e, g in cs if key(g.center) != key(face[0][1].center))
        nat = d.allComponents.itemByName('Fasteners L1').occurrences.addExistingComponent(
            new_comp, adsk.core.Matrix3D.create())
        p = nat.createForAssemblyContext(fast)
        heads = list(circles(p, 5.54))
        ptip = lambda: next(g.center for e, g in circles(p, 2.4))
        e1 = max(heads, key=lambda h: h[1].center.distanceTo(ptip()))[0]
        best = None
        for flip in (False, True):
            ji = root.joints.createInput(adsk.fusion.JointGeometry.createByCurve(e1, CENTER),
                                         adsk.fusion.JointGeometry.createByCurve(e2, CENTER))
            ji.setAsRigidJointMotion()
            ji.isFlipped = flip
            j = root.joints.add(ji)
            er = ptip().distanceTo(tip)
            if er < 0.01:
                best = (j, er)
                break
            j.deleteMe()
        if best is None:
            raise RuntimeError('tip mismatch for ' + old.fullPathName)
        name = old.fullPathName
        old.deleteMe()
        print('OK', name, '->', p.name, round(best[1] * 10, 3), 'mm')
        done += 1
    print('swapped', done)
