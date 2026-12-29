import adsk
OCC = lambda n: next(o for o in root.occurrences if o.component.name == n)
AVEC_MOTEUR = ('Moteur', 'Échappement')
def mat_rot(x, z, a):
    """rotation d'angle a dans le plan (x,z), sens x vers z"""
    m = C.Matrix3D.create(); m.setToRotation(-a, vec((0,1,0)), pt((x,0,z))); return m
def plus(m, x=0, y=0, z=0):
    t = m.translation; m.translation = vec((t.x+x, t.y+y, t.z+z)); return m
def poses(e, rot=0):
    """matrices de chaque piece mobile pour un rayon de courroie e"""
    p = angle(e) if e > E0+1e-6 else 0; dx, dz = dep(p); R = {}
    for n in AVEC_MOTEUR: R[n] = plus(C.Matrix3D.create(), dx, 0, dz)
    R['Variateur tournant'] = plus(mat_rot(*CRX, rot), dx, 0, dz)
    R['Joue mobile'] = plus(mat_rot(*CRX, rot), dx, 2*(e-E0)*TN, dz)
    for n, c0 in (('Biellettes supérieures',BA), ('Biellettes arrière',PA), ('Biellette pot',PC)): R[n] = mat_rot(*c0, p)
    R['Rotor allumage'] = plus(mat_rot(*CRX, rot), dx, 0, dz)
    al, g = lanceur(p) if p else (0, 0); R['Lanceur'] = mat_rot(*LP, al); R['Biellette lanceur'] = plus(mat_rot(*RL, g), dx, 0, dz)
    return p, R
