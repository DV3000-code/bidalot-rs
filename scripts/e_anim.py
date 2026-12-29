import adsk, os
OCC = lambda n: next(o for o in root.occurrences if o.component.name == n)
def separer():
    """regroupe les pieces tournantes dans leurs propres composants"""
    tr = OCC('Transmission')
    ra = OCC('Roue arrière')
    for n in ('Couronne arrière', 'Porte-couronne'):
        b = tr.component.bRepBodies.itemByName(n)
        if b: b.moveToComponent(ra)
    for cn, bs in (('Variateur tournant', ('Variateur','Écrou variateur')), ('Relais tournant', ('Poulie réceptrice','Axe de relais','Pignon de sortie'))):
        if any(o.component.name == cn for o in root.occurrences): continue
        o = root.occurrences.addNewComponent(C.Matrix3D.create()); o.component.name = cn
        for n in bs: tr.component.bRepBodies.itemByName(n).moveToComponent(o)
FPS, N = 24, 336
CRX, HBX = P(213,237), P(283,246)
ROT = {'Roue avant': ((0,27.5),1), 'Roue arrière': (RA,1), 'Variateur tournant': (CRX,8.6), 'Relais tournant': (HBX,4.3)}
ECL = {'Carénage':(-62,0,30), 'Coque réservoir-selle':(12,0,58), 'Garde-boue':(0,0,34), 'Commandes':(-34,0,48), 'Fourche':(-38,0,12),
 'Roue avant':(-66,0,-8), 'Roue arrière':(66,0,-6), 'Bras oscillant':(34,0,-2), 'Amortisseurs':(40,0,30), 'Moteur':(0,0,-38),
 'Berceau moteur':(0,-38,-14), 'Biellettes moteur':(0,-18,-16), 'Transmission':(0,-58,-6), 'Variateur tournant':(0,-72,-6), 'Relais tournant':(0,-72,-6),
 'Échappement':(4,52,-34), 'Refroidissement':(-26,0,-34), 'Repose-pieds':(14,0,-30)}
ease = lambda t: 0 if t <= 0 else 1 if t >= 1 else t*t*t*(t*(6*t-15)+10)
def vitesse(f):
    s = f/FPS
    return 1-ease((s-4)/1) if s < 8 else ease((s-11.6)/.8)
def eclat(f):
    s = f/FPS
    return ease((s-5)/2.6) if s < 8.5 else 1-ease((s-9.1)/2.5)
ANG = [0.0]
for _f in range(N): ANG.append(ANG[-1] + 2.6*vitesse(_f))
def pose(f):
    e = eclat(f)
    for n, d in ECL.items():
        m = C.Matrix3D.create()
        if n in ROT:
            (x, z), k = ROT[n]; m.setToRotation(-math.radians(ANG[f]*k), vec((0,1,0)), pt((x,0,z)))
        t = m.translation; m.translation = vec((t.x+d[0]*e, t.y+d[1]*e, t.z+d[2]*e))
        OCC(n).transform2 = m
    a = math.radians(-125 + 360*f/N); el = math.radians(13 + 7*e)
    vp = app.activeViewport; cam = vp.camera; cam.isSmoothTransition = False
    t = (62, 0, 50 + 6*e); D_ = 365 + 115*e
    cam.cameraType = C.CameraTypes.PerspectiveCameraType; cam.perspectiveAngle = math.radians(26)
    cam.target = pt(t); cam.eye = pt((t[0]+D_*math.cos(el)*math.cos(a), t[1]+D_*math.cos(el)*math.sin(a), t[2]+D_*math.sin(el))); cam.upVector = vec((0,0,1))
    vp.camera = cam; adsk.doEvents(); vp.refresh()
def image(f):
    o = C.SaveImageFileOptions.create(S_DIR + 'frames/f%04d.png' % f)
    o.width, o.height, o.isAntiAliased, o.isBackgroundTransparent = 1920, 1080, True, True
    assert app.activeViewport.saveAsImageFileWithOptions(o)
def repos():
    for n in ECL: OCC(n).transform2 = C.Matrix3D.create()

def pivots():
    """mode parametrique + liaisons pivot"""
    global root
    design.designType = F.DesignTypes.ParametricDesignType; root = design.rootComponent
    for o in root.occurrences:
        if o.component.name not in ROT: o.isGrounded = True
    fr = OCC('Cadre')
    for n, ((x, z), k) in ROT.items():
        o = OCC(n)
        best = next(f for b in o.bRepBodies for f in b.faces if isinstance(f.geometry, C.Cylinder) and abs(f.geometry.origin.x-x) < 1e-3 and abs(f.geometry.origin.z-z) < 1e-3)
        ip = root.asBuiltJoints.createInput(o, fr, F.JointGeometry.createByNonPlanarFace(best, F.JointKeyPointTypes.MiddleKeyPoint))
        ip.setAsRevoluteJointMotion(F.JointDirections.ZAxisJointDirection)
        root.asBuiltJoints.add(ip).name = 'Pivot ' + n
