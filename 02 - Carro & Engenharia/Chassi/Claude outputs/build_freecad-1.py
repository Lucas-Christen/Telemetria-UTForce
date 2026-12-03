# -*- coding: utf-8 -*-
"""
Macro FreeCAD - gera o chassi FSAE EV 2027 a partir de chassis_def.py

COMO USAR
  1. Coloque este arquivo e chassis_def.py na mesma pasta.
  2. FreeCAD -> Macro -> Macros... -> aponte a pasta -> execute este arquivo.
     (ou no console Python:  exec(open('/caminho/build_freecad.py').read()) )
  3. Para alterar a geometria, edite SOMENTE chassis_def.py e rode de novo.
     Nunca edite os tubos a mao - a simetria e garantida pelo espelhamento.
"""
import os, sys, math
import FreeCAD as App
import Part
from FreeCAD import Vector

HERE = os.path.dirname(__file__) if '__file__' in dir() else os.getcwd()
if HERE not in sys.path: sys.path.insert(0, HERE)
import chassis_def as cd
try: import importlib; importlib.reload(cd)
except Exception: pass

P, TUBES, N, NC, CORNER, M, HOOPS = cd.P, cd.TUBES, cd.N, cd.NC, cd.CORNER, cd.M, cd.HOOPS

# -------------------------------------------------- nos (lado esquerdo espelhado)
NODES = {}
for k, p in N.items():
    NODES[k+'_R'] = Vector(*p); NODES[k+'_L'] = Vector(-p[0], p[1], p[2])
for k, p in NC.items():
    NODES[k] = Vector(*p)

# -------------------------------------------------- perfis
def profile(cls, origin, tangent):
    kind, D, t = TUBES[cls]
    d = D - 2*t
    tg = Vector(*tangent); tg.normalize()
    ref = Vector(0, 1, 0)
    if abs(tg.dot(ref)) > 0.95: ref = Vector(0, 0, 1)
    u = tg.cross(ref); u.normalize()
    w = tg.cross(u)
    if kind == 'round':
        out = Part.Wire(Part.makeCircle(D/2.0, origin, tg))
        inn = Part.Wire(Part.makeCircle(d/2.0, origin, tg))
        return out, inn
    def sq(a):
        h = a/2.0
        pts = [origin + u*(su*h) + w*(sw*h) for su, sw in ((1,1),(-1,1),(-1,-1),(1,-1))]
        pts.append(pts[0])
        return Part.makePolygon(pts)
    return sq(D), sq(d)

def tube_from_wire(spine, cls, origin, tangent):
    out, inn = profile(cls, origin, tangent)
    so = spine.makePipeShell([out], True, True)
    si = spine.makePipeShell([inn], True, True)
    return so.cut(si)

def straight(a, b, cls):
    return tube_from_wire(Part.Wire([Part.makeLine(a, b)]), cls, a, b - a)

# -------------------------------------------------- arco dobrado peca unica
def hoop_wire(base, ckey, r):
    c = Vector(*CORNER[ckey]); cm = Vector(-c.x, c.y, c.z)
    pts = [NODES[base+'_R'], c, cm, NODES[base+'_L']]
    edges = []; cur = pts[0]
    for i in range(1, len(pts)-1):
        a, cn, b = cur, pts[i], pts[i+1]
        d1 = (a - cn); d1.normalize()
        d2 = (b - cn); d2.normalize()
        ang = math.acos(max(-1.0, min(1.0, d1.dot(d2))))
        t = r/math.tan(ang/2.0)
        t1 = cn + d1*t; t2 = cn + d2*t
        bis = d1 + d2; bis.normalize()
        cen = cn + bis*(r/math.sin(ang/2.0))
        midv = ((t1 + t2)*0.5 - cen); midv.normalize()
        mid = cen + midv*r
        if (t1 - cur).Length > 1e-6: edges.append(Part.makeLine(cur, t1))
        edges.append(Part.Arc(t1, mid, t2).toShape())
        cur = t2
    edges.append(Part.makeLine(cur, pts[-1]))
    return Part.Wire(edges)

# -------------------------------------------------- montagem
doc = App.newDocument('Chassi_FSAE_EV_2027')
GRP = {}
_SECAO = {c: ('%s %.1f x %.1f' % ('tubo redondo' if k == 'round' else 'tubo quadrado', d, t))
          for c, (k, d, t) in TUBES.items()}
for c in TUBES:
    g = doc.addObject('App::DocumentObjectGroup', 'Bitola_' + c)
    g.Label = 'Bitola %s - %s' % (c, _SECAO[c])
    GRP[c] = g

def place(shape, name, cls, rotulo=None):
    # Name e o identificador interno do FreeCAD (so alfanumerico); Label e o que
    # aparece na arvore.  Sem definir o Label, a arvore mostrava o nome
    # sanitizado com underscore, ou o nome padrao do importador de STEP.
    o = doc.addObject('Part::Feature', name)
    o.Label = rotulo if rotulo else name
    o.Shape = shape
    o.ViewObject.ShapeColor = {'A': (0.77, 0.19, 0.19),
                               'B': (0.17, 0.42, 0.72),
                               'C': (0.18, 0.52, 0.35)}[cls]
    GRP[cls].addObject(o)

def safe(s):
    return ''.join(ch if ch.isalnum() else '_' for ch in s)[:40]

n = 0
for typ, dat, cls, app, lbl in M:
    if typ == 'S':
        for sfx in ('_R', '_L'):
            place(straight(NODES[dat[0]+sfx], NODES[dat[1]+sfx], cls),
                  safe(lbl)+sfx, cls, f'{lbl} {sfx[1]}'); n += 1
    elif typ == 'X':
        place(straight(NODES[dat[0]+'_R'], NODES[dat[0]+'_L'], cls), safe(lbl), cls, lbl); n += 1
    elif typ == 'L':
        place(straight(NODES[dat[0]+'_R'], NODES[dat[1]+'_R'], cls), safe(lbl), cls, lbl); n += 1
    elif typ in ('D', 'E'):
        s0, s1 = ('_L', '_R') if typ == 'D' else ('_R', '_L')
        place(straight(NODES[dat[0]+s0], NODES[dat[1]+s1], cls), safe(lbl), cls, lbl); n += 1

for base, ckey, cls, app, lbl in HOOPS:
    w = hoop_wire(base, ckey, P['BEND_R'])
    tg = Vector(*CORNER[ckey]) - NODES[base+'_R']
    place(tube_from_wire(w, cls, NODES[base+'_R'], tg), safe(lbl), cls, lbl); n += 1

# EIXOS: o projeto e Y-para-cima, o FreeCAD e Z-para-cima.  Sem girar, o carro
# entra em pe sobre a traseira e as vistas padrao saem todas erradas.  A mesma
# rotacao de build_car.py: (x, y, z) -> (x, -z, y).
#
# Num sistema destro, direita x cima = para TRAS.  Como a vista Front mostra a
# face em -Y = X x Z, ela mostra necessariamente a TRASEIRA do veiculo.  A
# escolha aqui foi manter Right = lado direito; entao Rear e que mostra o bico.
_rot = App.Rotation(App.Vector(1, 0, 0), 90)
for _o in doc.Objects:
    if hasattr(_o, 'Placement') and _o.TypeId == 'Part::Feature':
        _o.Placement = App.Placement(_rot.multVec(_o.Placement.Base), _rot)

doc.recompute()
try:
    import FreeCADGui
    FreeCADGui.ActiveDocument.ActiveView.viewAxonometric()
    FreeCADGui.SendMsgToActiveView('ViewFit')
except Exception:
    pass
App.Console.PrintMessage('Chassi gerado: %d tubos\n' % n)
