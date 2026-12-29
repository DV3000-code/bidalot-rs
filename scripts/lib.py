import adsk.core as C, adsk.fusion as F, math, os, tempfile
app = C.Application.get()
design = F.Design.cast(app.activeProduct)
assert app.activeDocument.attributes.itemByName('claude', 'bidalot'), 'mauvais document actif'
root = design.rootComponent
T = F.TemporaryBRepManager.get()
K = 0.36                      # cm par pixel de la photo de profil
TILT = math.atan2(21, 343)    # la moto est sur bequille : remise a plat
VI = C.ValueInput.createByReal
NEW = F.FeatureOperations.NewBodyFeatureOperation
U, D, I = (F.BooleanTypes.UnionBooleanType, F.BooleanTypes.DifferenceBooleanType,
           F.BooleanTypes.IntersectionBooleanType)

def P(px, py):
    dx, dy = (px - 82) * K, (266 - py) * K
    c, s = math.cos(TILT), math.sin(TILT)
    return (dx * c + dy * s, -dx * s + dy * c + 27.5)
def P3(px, py, y): a = P(px, py); return (a[0], y, a[1])
def pt(p): return C.Point3D.create(*p)
def vec(a, b=None):
    return C.Vector3D.create(*a) if b is None else C.Vector3D.create(*[b[i] - a[i] for i in range(3)])
def lerp(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(len(a)))
def dist(a, b): return math.dist(a, b)

LIB = app.materialLibraries.itemById('BA5EE55E-9982-449B-9D66-9F036540E140')
MAT = dict(blanc='Peinture - Brillant émaillé (blanc)', bleu='Peinture - Brillant émaillé (bleu)',
           noir='Plastique - Mat (noir)', noirb='Peinture - Brillant émaillé (noir)',
           pneu='Caoutchouc - Souple', alu='Aluminium - Satiné', alup='Aluminium - Poli',
           cadre='Peinture - Brillant émaillé (gris)', acier='Acier - Satiné', chrome='Chrome',
           bulle='Plastique - Translucide brillant (gris)', rouge='Peinture - Brillant émaillé (rouge)',
           inox='Acier inoxydable - Satiné', laiton='Laiton - Mat')
def comp(name):
    for o in root.occurrences:
        if o.component.name == name: o.deleteMe(); break
    o = root.occurrences.addNewComponent(C.Matrix3D.create()); o.component.name = name
    return o.component
def getcomp(name):
    return next(o.component for o in root.occurrences if o.component.name == name)
def put(c, body, name, mat):
    b = c.bRepBodies.add(body); b.name = name
    n = MAT[mat]
    b.appearance = design.appearances.itemByName(n) or design.appearances.addByCopy(LIB.appearances.itemByName(n), n)
    return b

def cyl(a, b, r, r2=None): return T.createCylinderOrCone(pt(a), r, pt(b), r if r2 is None else r2)
def cy(px, py, y0, y1, r): return cyl(P3(px, py, y0), P3(px, py, y1), r)
def cyx(x, z, y0, y1, r): return cyl((x, y0, z), (x, y1, z), r)
def sph(a, r): return T.createSphere(pt(a), r)
def tor(x, z, R, r, y=0): return T.createTorus(pt((x, y, z)), vec((0, 1, 0)), R, r)
def beam(a, b, h, w, ref=(0, 1, 0)):
    """section h (dans le plan de profil) x w (suivant ref)"""
    d = vec(a, b); L = d.length; d.normalize()
    r = vec(ref); n = d.crossProduct(r); n.normalize(); r = n.crossProduct(d); r.normalize()
    return T.createBox(C.OrientedBoundingBox3D.create(pt(lerp(a, b, .5)), d, r, L, w, h))
def boo(a, b, op):
    assert T.booleanOperation(a, b, op), 'booleen'
    return a
def cut(a, *bs):
    for b in bs: boo(a, b, D)
    return a
def uni(*bs):
    a = bs[0]
    for b in bs[1:]: boo(a, b, U)
    return a
def cp(b): return T.copy(b)
def move(b, x=0, y=0, z=0):
    m = C.Matrix3D.create(); m.translation = vec((x, y, z)); T.transform(b, m); return b
def rotY(b, ang, x, z):
    m = C.Matrix3D.create(); m.setToRotation(ang, vec((0, 1, 0)), pt((x, 0, z))); T.transform(b, m); return b
def mir(b):
    m = C.Matrix3D.create(); m.setCell(1, 1, -1); b = cp(b); T.transform(b, m); return b

def _grab(feat, *junk):
    bs = [feat.bodies.item(i) for i in range(feat.bodies.count)]
    out = [T.copy(b) for b in bs]
    for b in bs: b.deleteMe()
    for j in junk: j.deleteMe()
    return uni(*out) if len(out) > 1 else out[0]
def extr(pts, y0, y1, spline=False, plan='xz'):
    """contour (x,z) extrude entre y0 et y1 ; plan='xy' : contour (x,y) entre z0 et z1"""
    pl = root.xZConstructionPlane if plan == 'xz' else root.xYConstructionPlane
    sk = root.sketches.add(pl)
    q = [sk.modelToSketchSpace(pt((p[0], 0, p[1]) if plan == 'xz' else (p[0], p[1], 0))) for p in pts]
    if spline:
        oc = C.ObjectCollection.create()
        for p in q: oc.add(p)
        s = sk.sketchCurves.sketchFittedSplines.add(oc); s.isClosed = True
    else:
        ln = sk.sketchCurves.sketchLines
        first = prev = ln.addByTwoPoints(q[0], q[1])
        for p in q[2:]: prev = ln.addByTwoPoints(prev.endSketchPoint, p)
        ln.addByTwoPoints(prev.endSketchPoint, first.startSketchPoint)
    ip = root.features.extrudeFeatures.createInput(sk.profiles.item(0), NEW)
    ip.setSymmetricExtent(VI(abs(y1 - y0)), True)
    b = _grab(root.features.extrudeFeatures.add(ip), sk)
    m = (y0 + y1) / 2
    return move(b, 0, m, 0) if plan == 'xz' else move(b, 0, 0, m)
def text(s, h, x, z, y0, y1, font='Arial', bold=True, ital=False, ang=0, flip=False):
    """texte centre en (x,z), extrude y0..y1 ; flip : lisible depuis +Y"""
    sk = root.sketches.add(root.xZConstructionPlane)
    W = h * len(s) * 2
    ip = sk.sketchTexts.createInput2(s, h)
    ip.setAsMultiLine(C.Point3D.create(-W/2, -h, 0), C.Point3D.create(W/2, h, 0),
                      C.HorizontalAlignments.CenterHorizontalAlignment, C.VerticalAlignments.MiddleVerticalAlignment, 0)
    ip.fontName = font
    ip.textStyle = (F.TextStyles.TextStyleBold if bold else 0) | (F.TextStyles.TextStyleItalic if ital else 0)
    t = sk.sketchTexts.add(ip)
    e = root.features.extrudeFeatures.createInput(t, NEW); e.setSymmetricExtent(VI(abs(y1 - y0)), True)
    xd, yd = sk.xDirection, sk.yDirection
    f = root.features.extrudeFeatures.add(e)
    bs = [f.bodies.item(i) for i in range(f.bodies.count)]; out = [T.copy(b) for b in bs]
    for b in bs: b.deleteMe()
    sk.deleteMe()
    c, sn = math.cos(ang), math.sin(ang); sg = -1 if flip else 1
    m = C.Matrix3D.create()
    X = vec((sg*c, 0, sn)); Z = vec((-sg*sn, 0, c)); n0 = xd.crossProduct(yd); n1 = X.crossProduct(Z)
    m.setToAlignCoordinateSystems(pt((0, 0, 0)), xd, yd, n0, pt((x, (y0+y1)/2, z)), X, Z, n1)
    for b in out: T.transform(b, m)
    return out
def half(o, n, L=200.0):
    """demi-espace (boite) du cote +n du plan passant par o"""
    d = vec(n); d.normalize()
    r = vec((0, 0, 1)) if abs(d.z) < .9 else vec((1, 0, 0))
    w = d.crossProduct(r); w.normalize()
    ce = (o[0]+d.x*L/2, o[1]+d.y*L/2, o[2]+d.z*L/2)
    return T.createBox(C.OrientedBoundingBox3D.create(pt(ce), d, w, L, L, L))
def pipe(pts, r, bend=3.0):
    """tube cintre : cylindres + portions de tore (sans PipeFeature, qui plante Fusion)"""
    parts = []; cur = pts[0]
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i-1], pts[i], pts[i+1]
        u, v = vec(b, a), vec(b, c); lu, lv = u.length, v.length; u.normalize(); v.normalize()
        th = u.angleTo(v)
        if math.pi - th < 0.02: continue
        t = min(bend / math.tan(th/2), lu*.48, lv*.48); R = t * math.tan(th/2)
        p1 = lerp(b, a, t/lu); p2 = lerp(b, c, t/lv)
        if dist(cur, p1) > 1e-3: parts.append(cyl(cur, p1, r))
        if R > r*1.05:
            w = vec((u.x+v.x, u.y+v.y, u.z+v.z)); w.normalize(); k = R/math.sin(th/2)
            o = (b[0]+w.x*k, b[1]+w.y*k, b[2]+w.z*k); n = u.crossProduct(v); n.normalize()
            q = T.createTorus(pt(o), n, R, r)
            boo(q, half(o, (-u.x,-u.y,-u.z)), I); boo(q, half(o, (-v.x,-v.y,-v.z)), I)
            parts.append(q)
        else:
            parts += [cyl(p1, b, r), sph(b, r), cyl(b, p2, r)]
        cur = p2
    parts.append(cyl(cur, pts[-1], r))
    return uni(*parts)
def loft(secs):
    """secs : liste de (x, [(y,z)...]) ; sections closes par spline"""
    junk = []; ip = root.features.loftFeatures.createInput(NEW)
    for x, pts in secs:
        ci = root.constructionPlanes.createInput()
        ci.setByPlane(C.Plane.create(pt((x, 0, 0)), vec((1, 0, 0))))
        pl = root.constructionPlanes.add(ci); sk = root.sketches.add(pl); junk += [sk, pl]
        oc = C.ObjectCollection.create()
        for y, z in pts: oc.add(sk.modelToSketchSpace(pt((x, y, z))))
        s = sk.sketchCurves.sketchFittedSplines.add(oc); s.isClosed = True
        ip.loftSections.add(sk.profiles.item(0))
    ip.isSolid = True
    return _grab(root.features.loftFeatures.add(ip), *junk)
def interp(tab, x):
    if x <= tab[0][0]: return tab[0][1]
    for (a, va), (b, vb) in zip(tab, tab[1:]):
        if x <= b: return va + (vb - va) * (x - a) / (b - a)
    return tab[-1][1]
def smooth(tab, x):
    """interpolation cubique monotone"""
    n = len(tab)
    if x <= tab[0][0]: return tab[0][1]
    if x >= tab[-1][0]: return tab[-1][1]
    d = [(tab[i+1][1]-tab[i][1])/(tab[i+1][0]-tab[i][0]) for i in range(n-1)]
    m = [d[0]] + [0 if d[i-1]*d[i] <= 0 else 2*d[i-1]*d[i]/(d[i-1]+d[i]) for i in range(1, n-1)] + [d[-1]]
    i = max(j for j in range(n-1) if tab[j][0] <= x)
    h = tab[i+1][0]-tab[i][0]; t = (x-tab[i][0])/h
    return ((2*t**3-3*t*t+1)*tab[i][1]+(t**3-2*t*t+t)*h*m[i]+(-2*t**3+3*t*t)*tab[i+1][1]+(t**3-t*t)*h*m[i+1])
FA, RA = (0.0, 27.5), P(425, 245)      # axes de roues
FD = vec((*P(82, 266),), None) if False else None
def fork(t, off=0.0):
    """point sur la ligne de fourche, t cm au-dessus de l'axe ; off : recul"""
    a, b = P(82, 266), P(144, 89); L = math.dist(a, b); ux, uz = (b[0]-a[0])/L, (b[1]-a[1])/L
    return (a[0]+ux*t+uz*off, a[1]+uz*t-ux*off)
def F3(t, y, off=0.0): a = fork(t, off); return (a[0], y, a[1])
def backup():
    em = design.exportManager
    em.execute(em.createFusionArchiveExportOptions(S_DIR + 'bidalot_secours.f3d', root))
# dossier de travail (images, journal, secours) : <dossier temporaire>/bidalot_rs
S_DIR = os.path.join(tempfile.gettempdir(),'bidalot_rs').replace(os.sep,'/')+'/'
for _d in ('frames','sans','corr'): os.makedirs(S_DIR+_d,exist_ok=True)
def view(eye, target=None, fit=True, ext=None):
    vp = app.activeViewport; cam = vp.camera; cam.isSmoothTransition = False
    bb = root.boundingBox; a, b = bb.minPoint, bb.maxPoint
    t = target or ((a.x+b.x)/2, (a.y+b.y)/2, (a.z+b.z)/2)
    cam.target = pt(t); cam.eye = pt((t[0]+eye[0]*300, t[1]+eye[1]*300, t[2]+eye[2]*300)); cam.upVector = vec((0,0,1))
    cam.cameraType = C.CameraTypes.OrthographicCameraType
    if ext: cam.viewExtents = ext
    vp.camera = cam
    if fit and not ext: vp.fit()
    vp.refresh()
rx, rz = RA
def tube_var(P_, n=3):
    """tube a section variable : P_ = [((x,y,z), rayon)], loft de cercles perpendiculaires a une courbe lisse"""
    Q = [P_[0]] + P_ + [P_[-1]]; S = []
    def cr(a,b,c_,d,t): return .5*(2*b+(c_-a)*t+(2*a-5*b+4*c_-d)*t*t+(3*b-a-3*c_+d)*t**3)
    for i in range(1, len(Q)-2):
        for k in range(n):
            t = k/n; q = Q[i-1:i+3]
            S.append((tuple(cr(*[w[0][j] for w in q], t) for j in range(3)), cr(*[w[1] for w in q], t)))
    S.append(P_[-1]); junk = []; ip = root.features.loftFeatures.createInput(NEW)
    for i, (p, r) in enumerate(S):
        d = vec(S[max(i-1,0)][0], S[min(i+1,len(S)-1)][0]); d.normalize()
        ci = root.constructionPlanes.createInput(); ci.setByPlane(C.Plane.create(pt(p), d))
        pl = root.constructionPlanes.add(ci); sk = root.sketches.add(pl); junk += [sk, pl]
        sk.sketchCurves.sketchCircles.addByCenterRadius(sk.modelToSketchSpace(pt(p)), r)
        ip.loftSections.add(sk.profiles.item(0))
    ip.isSolid = True
    return _grab(root.features.loftFeatures.add(ip), *junk), S
def bielle(A, B, ra, rb, y0, y1, trou=0):
    """platine a deux oeillets, A et B en (x,z)"""
    b = uni(extr([*[p for p in tangents(A, ra, B, rb)[0]], *[p for p in reversed(tangents(A, ra, B, rb)[1])]], y0, y1),
            cyx(*A, y0, y1, ra), cyx(*B, y0, y1, rb))
    if trou:
        m = lerp(A, B, .56); cut(b, cyx(*m, y0-1, y1+1, trou))
    return b
def tangents(a, ra, b, rb):
    dx, dz = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dz); base = math.atan2(dz, dx); al = math.acos((ra-rb)/L)
    return [((a[0]+ra*math.cos(base+s*al), a[1]+ra*math.sin(base+s*al)), (b[0]+rb*math.cos(base+s*al), b[1]+rb*math.sin(base+s*al))) for s in (1,-1)]
def ellipsoide(c0, a):
    s = T.createSphere(pt((0,0,0)), 1.0); m = C.Matrix3D.create()
    for i in range(3): m.setCell(i, i, a[i]); m.setCell(i, 3, c0[i])
    assert T.transform(s, m); return s
