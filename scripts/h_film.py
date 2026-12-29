assert app.activeDocument.attributes.itemByName('claude', 'copie_video')
FPS, N1, N = 24, 336, 924            # 14 s : tour et eclate, puis variation, lanceur, cote allumage
ROUES = {'Roue avant': ((0,27.5),1), 'Roue arrière': (RA,1), 'Relais tournant': (HBX,4.3)}
ECL = {'Carénage':(-62,0,30), 'Coque réservoir-selle':(12,0,58), 'Garde-boue':(0,0,34), 'Commandes':(-34,0,48), 'Fourche':(-38,0,12),
 'Roue avant':(-66,0,-8), 'Roue arrière':(66,0,-6), 'Bras oscillant':(34,0,-2), 'Amortisseurs':(40,0,30), 'Moteur':(0,0,-38), 'Boîte à air':(6,0,-30), 'Manchon':(3,0,-34),
 'Berceau moteur':(0,-38,-14), 'Biellettes supérieures':(-6,-18,-14), 'Biellettes arrière':(4,-18,-16), 'Biellette pot':(4,30,-20), 'Lanceur':(16,-52,2), 'Biellette lanceur':(6,-46,-2), 'Rotor allumage':(0,22,-38),
 'Transmission':(0,-58,-6), 'Courroie':(0,-72,-6), 'Variateur tournant':(0,-66,-6), 'Billes':(0,-84,-6), 'Joue mobile':(0,-78,-6), 'Relais tournant':(0,-72,-6),
 'Échappement':(4,52,-34), 'Refroidissement':(-26,0,-34), 'Repose-pieds':(14,0,-30)}
ease = lambda t: 0 if t <= 0 else 1 if t >= 1 else t*t*t*(t*(6*t-15)+10)
def vitesse(f):
    s = f/FPS
    return 1-ease((s-4)/1) if s < 8 else ease((s-11.6)/.8)
def eclat(f):
    s = f/FPS
    return ease((s-5)/2.6) if s < 8.5 else 1-ease((s-9.1)/2.5)
def variation(s): return ease((s-1.8)/2.6)-ease((s-5.2)/1.6)+ease((s-7.4)/2.6)-ease((s-17.4)/1.3)
def appui(s): return ease((s-12.4)/.45)-ease((s-13.4)/1.1)+ease((s-14.9)/.45)-ease((s-15.9)/1.1)
def rayon(f):
    s = f/FPS-14; return E0+(E1-E0)*variation(s)*(1-.8*appui(s))
rap = lambda e: (EP-.3)/(e-.3)
# marche avant : angles positifs dans le plan (x,z). Pendant l'appui sur le lanceur la vitesse de la moto est constante et le moteur prend des tours
VM = 18.0
AV, AR = [0.0], [0.0]
for _f in range(N):
    s_ = _f/FPS-14; v_ = vitesse(_f); eb = E0+(E1-E0)*variation(s_)
    roue = VM/rap(eb)/4.3*v_
    AR.append(AR[-1]+roue); AV.append(AV[-1]+roue*4.3*rap(rayon(_f)))
CAM = [(0,None), (1.8,(-97,5,112,(53,-5,33.5))), (6.0,(-97,5,112,(53,-5,33.5))), (7.6,(-130,32,106,(50,-5,33.5))), (10.2,(-130,32,106,(50,-5,33.5))),
       (12.0,(-76,17,112,(66,-6,36))), (17.2,(-76,17,112,(66,-6,36))), (20.0,(62,9,112,(52,4,33))), (22.6,(74,8,100,(49,4,33))), (24.4,(125,14,365,(62,0,50)))]
def camera(f):
    s = f/FPS-14; x = eclat(f)
    if s <= 0: return (-125+360*f/N1, 13+7*x, 365+115*x, (62, 0, 50+6*x))
    K_ = [(0,(-125,13,365,(62,0,50)))]+CAM[1:]
    for (t0,a),(t1,b) in zip(K_, K_[1:]):
        if s <= t1:
            g = ease((s-t0)/(t1-t0)); return (a[0]+(b[0]-a[0])*g, a[1]+(b[1]-a[1])*g, a[2]+(b[2]-a[2])*g, lerp(a[3], b[3], g))
    return K_[-1][1]
def opacite(f):
    s = f/FPS-14; return 1-.93*ease((s-.8)/.8)*(1-ease((s-17.6)/.8))
OC_ = {o.component.name: o for o in root.occurrences}
_dern = [None]
def pose(f):
    e, x = rayon(f), eclat(f); av, ar = math.radians(AV[f]), math.radians(AR[f])
    p, R = poses(e, av)
    for n, ((x0, z0), k) in ROUES.items(): R[n] = mat_rot(x0, z0, ar*k)
    cl = round(e, 4)
    if cl != _dern[0]:
        _dern[0] = cl; poser(OC_['Courroie'].component, courroie(e, p), 'Courroie', 'pneu')
        poser(OC_['Manchon'].component, cut(manchon(p), cp(OC_['Boîte à air'].component.bRepBodies[0])), 'Manchon', 'pneu'); poser_billes(OC_['Billes'].component, e, 0)
    dx, dz = dep(p); R['Billes'] = plus(mat_rot(*CRX, av), dx, 0, dz)
    for n, d in ECL.items():
        m = R.get(n) or C.Matrix3D.create(); OC_[n].transform2 = plus(m, d[0]*x, d[1]*x, d[2]*x)
    op = opacite(f)
    for b in JOUE: b.opacity = op
    a, el, D_, t = camera(f); a, el = math.radians(a), math.radians(el)
    vp = app.activeViewport; cam = vp.camera; cam.isSmoothTransition = False
    cam.cameraType = C.CameraTypes.PerspectiveCameraType; cam.perspectiveAngle = math.radians(26)
    cam.target = pt(t); cam.eye = pt((t[0]+D_*math.cos(el)*math.cos(a), t[1]+D_*math.cos(el)*math.sin(a), t[2]+D_*math.sin(el))); cam.upVector = vec((0,0,1))
    vp.camera = cam; adsk.doEvents(); vp.refresh()
def image(f, d='frames/f%04d.png'):
    o = C.SaveImageFileOptions.create(S_DIR + d % f)
    o.width, o.height, o.isAntiAliased, o.isBackgroundTransparent = 1920, 1080, True, True
    assert app.activeViewport.saveAsImageFileWithOptions(o)
JOUE = [q for q in OC_['Joue mobile'].component.bRepBodies]+[q for q in OC_['Variateur tournant'].component.bRepBodies if q.name.startswith('Plateau')]
def lot(a, b):
    import time; t0 = time.time(); pose(a); image(a)
    for f in range(a, b):
        pose(f); image(f)
        if opacite(f) < 1:
            for q in JOUE: q.isLightBulbOn = False
            image(f, 'sans/f%04d.png')
            for q in JOUE: q.isLightBulbOn = True
    print(a, b, round(time.time()-t0), 's')
