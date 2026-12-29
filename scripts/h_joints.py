MOBILES = ('Moteur','Échappement','Variateur tournant','Joue mobile','Billes','Biellettes supérieures','Biellettes arrière','Biellette pot','Lanceur','Biellette lanceur','Rotor allumage','Relais tournant','Roue avant','Roue arrière')
def face_axe(o, x, z):
    for b in o.bRepBodies:
        for f in b.faces:
            g = f.geometry
            if isinstance(g, C.Cylinder) and abs(g.axis.y) > .999 and abs(g.origin.x-x) < 1e-3 and abs(g.origin.z-z) < 1e-3: return f
    raise RuntimeError('axe introuvable '+o.component.name)
def lier(nom, a, b, ax=None, genre='pivot', face=None):
    oa, ob = OCC(a), OCC(b); J = root.asBuiltJoints
    if genre == 'rigide':
        ip = J.createInput(oa, ob, None); ip.setAsRigidJointMotion()
    elif genre == 'rotule':
        ip = J.createInput(oa, ob, F.JointGeometry.createByNonPlanarFace(face, F.JointKeyPointTypes.CenterKeyPoint)); ip.setAsBallJointMotion(F.JointDirections.ZAxisJointDirection, F.JointDirections.XAxisJointDirection)
    else:
        ip = J.createInput(oa, ob, F.JointGeometry.createByNonPlanarFace(face or face_axe(oa, *ax), F.JointKeyPointTypes.MiddleKeyPoint))
        (ip.setAsRevoluteJointMotion if genre == 'pivot' else ip.setAsSliderJointMotion)(F.JointDirections.ZAxisJointDirection)
    j = J.add(ip); j.name = nom; return j
def liaisons():
    global root
    design.designType = F.DesignTypes.ParametricDesignType; root = design.rootComponent; globals()['root'] = root
    for o in root.occurrences:
        if o.component.name not in MOBILES: o.isGrounded = True
    lier('Pivot Roue avant', 'Roue avant', 'Fourche', (0,27.5)); lier('Pivot Roue arrière', 'Roue arrière', 'Bras oscillant', RA)
    lier('Pivot Relais tournant', 'Relais tournant', 'Cadre', HBX)
    lier('Biellettes supérieures - cadre', 'Biellettes supérieures', 'Cadre', BA)
    lier('Biellettes supérieures - culasse', 'Moteur', 'Biellettes supérieures', HL)
    lier('Biellettes arrière - cadre', 'Biellettes arrière', 'Cadre', PA)
    lier('Biellettes arrière - carter', 'Moteur', 'Biellettes arrière', RL)
    ro = next(b for b in OCC('Moteur').bRepBodies if b.name.startswith('Siège')); lier('Rotule de pot', 'Échappement', 'Moteur', genre='rotule', face=next(f for f in ro.faces if isinstance(f.geometry, C.Sphere)))
    lier('Biellette pot - cadre', 'Biellette pot', 'Cadre', PC)
    lier('Biellette pot - pot', 'Échappement', 'Biellette pot', PM)
    lier('Pivot Variateur tournant', 'Variateur tournant', 'Moteur', CRX)
    lier('Billes sur variateur', 'Billes', 'Variateur tournant', genre='rigide')
    lier('Coulisse joue mobile', 'Joue mobile', 'Variateur tournant', CRX, 'coulisse')
    lier('Rotor sur vilebrequin', 'Rotor allumage', 'Variateur tournant', genre='rigide')
    lier('Lanceur - cadre', 'Lanceur', 'Cadre', LP); lier('Lanceur - biellette', 'Biellette lanceur', 'Lanceur', LQ); lier('Biellette lanceur - moteur', 'Biellette lanceur', 'Moteur', RL)
def ecarts(e):
    """ecart max (cm, sur les 4 coins) entre la position Fusion et la position calculee"""
    p, R = poses(e); out = {}
    for n, m in R.items():
        if n in ('Joue mobile','Variateur tournant','Rotor allumage'): continue
        a = OCC(n).transform2; w = 0
        for q in ((40,-8,20),(90,8,20),(40,8,60),(90,-8,60)):
            u, v = pt(q), pt(q); u.transformBy(a); v.transformBy(m); w = max(w, u.distanceTo(v))
        out[n] = round(w, 4)
    return out
