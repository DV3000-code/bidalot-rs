CR, HUB = (213,237), (283,246)
c = comp('Moteur')
cr = P(*CR)
cas = uni(cy(*CR,-4.6,5.6,7.0), extr([P(200,221),P(226,225),P(262,235),P(262,256),P(236,262),P(205,259)], -3.6, 3.6), cy(258,244,-3.6,3.6,3.6))
for i in range(4): cut(cas, cut(cy(*CR, 4.9-.5*0-i*.0+.0, 5.0, 6.6-i*1.2), cy(*CR, 4.8, 5.2, 6.4-i*1.2)))
put(c, cp(cas), 'Carter', 'noir')
# allumage electronique a rotor interne rouge
bo = cut(cy(*CR,5.65,7.7,6.2), cy(*CR,6.15,9,5.65)); cut(bo, beam((cr[0]+4,7.3,cr[1]), (cr[0]+8,7.3,cr[1]), 2.6, 1.4)); cut(bo, cy(*CR,5,9,.7)); put(c, bo, 'Boîtier allumage', 'alu')
po = lambda t_, r_, y_: (cr[0]+r_*math.cos(t_), y_, cr[1]+r_*math.sin(t_))
sp = cut(cy(*CR,6.16,6.55,5.6), cy(*CR,5,9,1.4))
for k in range(3):
    t_ = math.radians(30+120*k); cut(sp, uni(cyl(po(t_-.13,5.0,5), po(t_-.13,5.0,9), .3), cyl(po(t_+.13,5.0,5), po(t_+.13,5.0,9), .3)))
    put(c, uni(cyl(po(t_,5.0,6.2), po(t_,5.0,6.56), .25), cyl(po(t_,5.0,6.56), po(t_,5.0,6.85), .48)), 'Vis stator %d' % (k+1), 'acier')
put(c, sp, 'Platine stator', 'alup')
for k, t_ in enumerate((math.radians(90), math.radians(210), math.radians(330))):
    ta = (-math.sin(t_), 0, math.cos(t_)); a_, b_ = po(t_,2.75,7.2), po(t_,5.2,7.2)
    fer = uni(beam(a_, b_, 1.0, 1.0), beam(a_, po(t_,3.15,7.2), 2.3, 1.0), beam(po(t_,4.85,7.2), b_, 2.3, 1.0)); cut(fer, cy(*CR,5,9,2.72))
    put(c, fer, 'Noyau bobine %d' % (k+1), 'acier')
    put(c, cut(beam(po(t_,3.2,7.25), po(t_,4.8,7.25), 2.0, 1.38), beam(po(t_,3,7.2), po(t_,5,7.2), 1.02, 1.02)), 'Bobinage %d' % (k+1), 'laiton')
t_ = math.radians(150); put(c, beam(po(t_,2.8,7.15), po(t_,4.6,7.15), 1.5, 1.15), 'Capteur', 'noir')
put(c, pipe([po(0,4.9,7.0), po(0,7.2,7.0), (cr[0]+9.5,7.0,cr[1]+1.5), (cr[0]+12,5.2,cr[1]+3.2)], .3, 1), 'Câble allumage', 'noir')
# cylindre incline, dans l'axe carter -> culasse
CA, CB = a, b = (cr[0],0,cr[1]), P3(180,184,0); L = dist(a, b); at = lambda t: lerp(a, b, t/L)
put(c, cut(cyl(at(6.2), at(15.2), 5.0), cp(cas)), 'Cylindre', 'noir')
for i in range(5):
    put(c, cut(cyl(at(8.6+i*1.35), at(9.0+i*1.35), 5.9), cyl(at(5), at(18), 5.0)), 'Ailette %d' % (i+1), 'noir')
put(c, uni(cyl(at(15.25), at(18.0), 5.4), cyl(at(18.0), at(18.9), 3.6)), 'Culasse', 'alu')
d = vec(a, b); d.normalize(); n = (-d.z, 0, d.x)
for k in range(6):
    t = k*math.pi/3; q = at(18.0); w = (q[0]+n[0]*4.4*math.cos(t), 4.4*math.sin(t), q[2]+n[2]*4.4*math.cos(t))
    put(c, cyl(w, (w[0]+d.x*.6, w[1], w[2]+d.z*.6), .55), 'Écrou culasse %d' % (k+1), 'acier')
q = at(18.9); q2 = (q[0]+d.x*1.4, 0, q[2]+d.z*1.4); q3=(q[0]+d.x*3.0, 0, q[2]+d.z*3.0)
put(c, cyl(q, q2, .8), 'Bougie', 'acier'); 
put(c, uni(cyl(q2, q3, 1.0), sph(q3, 1.0), cyl(q3, (q3[0]+2.5, 3, q3[2]-1), .9)), 'Antiparasite', 'rouge')
# admission et carburateur Dell'Orto type PHBG
m = at(9.0); cx0, _, cz0 = P3(237,210,0)
G = lambda x, y, z: (cx0+x, y, cz0+z)
bx = lambda x0, x1, y0, y1, z0, z1: beam(G(x0,(y0+y1)/2,(z0+z1)/2), G(x1,(y0+y1)/2,(z0+z1)/2), z1-z0, y1-y0)
cg = lambda a_, b_, r, r2=None: cyl(G(*a_), G(*b_), r, r2)
rn = pipe([m, (m[0]+4.6, 0, m[2]+1.6), G(-5.2,0,0), G(-3.3,0,0)], 1.65, 3)
cut(rn, cyl(at(5), at(18), 5.92), cp(cas), cg((-4.0,0,0),(0,0,0),1.42)); put(c, rn, 'Pipe d\'admission', 'pneu')
put(c, cut(cg((-3.95,0,0),(-3.45,0,0),1.85), cg((-6,0,0),(0,0,0),1.66)), 'Collier admission', 'inox')
k = uni(cg((-4.0,0,0),(-2.0,0,0),1.25), cg((-4.0,0,0),(-3.75,0,0),1.4), cg((-2.6,0,0),(3.3,0,0),1.55), cg((2.5,0,0),(3.3,0,0),1.8),
        cg((0,0,-.6),(0,0,2.75),1.45), bx(-1.7,1.7,-1.7,1.7,2.35,2.75), bx(-1.95,1.95,-1.6,1.6,-1.85,-.2), bx(-.55,.55,-1.75,1.75,.2,2.4))
k = uni(k, cg((1.1,-1.35,-.2),(1.1,-1.35,1.5),.55), cg((-1.0,1.5,-.8),(-1.0,2.0,-.8),.5), cg((.3,-1.4,-.55),(.3,-2.1,-.55),.45))
cut(k, cg((-5,0,0),(5,0,0),.98)); cut(k, cg((2.6,0,0),(4,0,0),.98,1.75))
put(c, k, 'Carburateur corps', 'alu')
put(c, cg((0,0,-1.2),(0,0,1.2),.93), 'Boisseau', 'alup')
cap = uni(bx(-1.65,1.65,-1.65,1.65,2.77,3.15), cg((0,0,3.15),(0,0,3.65),1.0,.8)); put(c, cap, 'Couvercle de boisseau', 'noir')
for i, (x_, y_) in enumerate(((-1.25,-1.25),(1.25,1.25))): put(c, cg((x_,y_,3.16),(x_,y_,3.38),.3), 'Vis couvercle %d' % (i+1), 'acier')
put(c, pipe([G(0,0,3.66), G(0,0,4.7), G(1.6,1.5,4.9), G(2.5,2.3,4.6)], .27, .8), 'Coude de câble', 'chrome')
put(c, uni(cyl(G(1.75,1.62,4.86), G(3.0,2.75,4.45), .48), cyl(G(3.0,2.75,4.45), G(3.6,3.3,4.2), .36)), 'Soufflet de câble', 'noir')
put(c, bx(-2.15,2.15,-1.8,1.8,-1.98,-1.87), 'Joint de cuve', 'laiton')
cv = uni(bx(-2.1,2.1,-1.75,1.75,-2.35,-2.0), bx(-1.9,1.9,-1.55,1.55,-3.35,-2.35), cg((0,0,-3.35),(0,0,-3.65),1.4,1.1)); put(c, cv, 'Cuve', 'noir')
put(c, T.createCylinderOrCone(pt(G(0,0,-3.66)), .62, pt(G(0,0,-4.05)), .55), 'Bouchon de cuve', 'noirb')
for i, (x_, y_) in enumerate(((-1.85,-1.5),(1.85,-1.5),(-1.85,1.5),(1.85,1.5))): put(c, cg((x_,y_,-2.36),(x_,y_,-2.6),.24), 'Vis cuve %d' % (i+1), 'acier')
for i, l_ in enumerate(text("DELL'ORTO", .5, cx0, cz0-2.85, -1.60, -1.551)): put(c, l_, 'Marquage cuve %d' % (i+1), 'alu')
put(c, uni(cg((.3,-2.12,-.55),(.3,-2.75,-.55),.2), cg((.3,-2.4,-.55),(.3,-2.75,-.55),.42)), 'Vis de ralenti', 'laiton')
put(c, uni(cg((1.1,-1.35,1.51),(1.1,-1.35,2.2),.35), cg((1.1,-1.35,2.2),(1.1,-1.35,2.3),.35)), 'Starter guide', 'laiton')
put(c, cut(uni(cg((1.9,-2.0,2.0),(1.9,-2.0,2.5),.1), cg((1.1,-2.15,2.35),(1.1,-2.15,2.36),.05)), cp(k)) if 0 else cg((-1.0,2.01,-.8),(-1.0,2.75,-.8),.27), 'Arrivée essence', 'laiton')
put(c, pipe([G(-1.0,2.45,-.8), G(-1.0,2.9,-.8), G(-1.6,2.9,2.0), G(-3.2,2.2,4.4)], .38, .5) if 0 else pipe([G(-1.0,2.76,-.8), G(-1.0,3.3,-.8), G(-2.2,3.2,1.6), G(-4.5,3.0,3.6)], .36, .5), 'Durite essence', 'bulle')
put(c, cut(cg((2.75,0,0),(3.2,0,0),2.3), cg((2,0,0),(4,0,0),2.12)), 'Collier de manchon', 'inox')
# bossages recevant les biellettes
for s_, n_ in ((-1,'G'),(1,'D')):
    y0, y1 = sorted((3.6*s_, 5.12*s_)); put(c, cut(cyx(*HL, y0, y1, 1.25), cyl(at(5), at(18.9), 5.4)), 'Bossage culasse '+n_, 'alu')
for s_, n_ in ((-1,'G'),(1,'D')):
    o_ = lambda a_, b_: sorted((a_*s_, b_*s_))
    put(c, cyx(*HL, *o_(5.121,6.35), .5), 'Vis culasse '+n_, 'acier')
    put(c, cut(cyx(*RL, *o_(3.0,5.7), 1.15), cp(cas)), 'Bossage arrière '+n_, 'alu')
    put(c, uni(cyx(*RL, *o_(5.7,6.65), .42), cyx(*RL, *o_(6.32,6.72), .8)), 'Vis arrière '+n_, 'acier')
put(c, cyx(*RL, -7.98, -6.725, .5), 'Axe de poussée lanceur', 'acier')
bx_ = comp('Boîte à air'); box = extr([P(286,160), P(326,160), P(313,190), P(286,190)], -3.9, 3.9); put(bx_, box, 'Boîte à air', 'alu')
mc_ = comp('Manchon'); poser(mc_, cut(manchon(0), cp(box)), 'Manchon de boîte à air', 'pneu')
# berceau exterieur : solidaire du cadre, le moteur recule derriere lui
c = comp('Berceau moteur')
yb = -14.2
for i, pp in enumerate(([(222,264),(317,197)], [(222,264),(202,254),(199,228),(213,203),(256,238)])):
    yy = yb-(i==0)*1.7
    b = pipe([P3(*p, yy) for p in pp], .8, 2.5)
    for p in (pp[0], pp[-1]): b = uni(b, cy(*p, yy-.9, yy+.9, 1.2))
    if i == 0:
        b = uni(b, bielle(P(283,221), HBX, 1.3, 1.9, -15.25, -14.65)); cut(b, cyx(*HBX, -20, 0, 1.16))
    put(c, b, 'Renfort %d' % (i+1), 'cadre')
for n_, p, y0, y1 in (('cadre',(317,197),-16.8,-5.9), ('basse',(222,264),-16.85,-13.25)):
    put(c, cy(*p, y0, y1, .54), 'Entretoise '+n_, 'acier')
# parallelogramme deformable : biellettes egales et paralleles
c = comp('Biellettes supérieures')
for s_, n_ in ((-1,'G'),(1,'D')):
    o_ = lambda a_, b_: sorted((a_*s_, b_*s_))
    b1 = bielle(BA, HL, 2.5, 1.35, *o_(5.15,5.75)); cut(b1, cyx(*BA, -9, 9, 1.7), cyx(*HL, -9, 9, .53), cyx(*lerp(BA,HL,.56), -9, 9, .75))
    put(c, b1, 'Biellette supérieure '+n_, 'alup')
    put(c, cut(cyx(*BA, *o_(5.02,6.0), 1.68), cyx(*BA, -9, 9, .82)), 'Silentbloc supérieur '+n_, 'pneu')
put(c, uni(cyx(*BA, -6.2, 6.2, .8), cyx(*BA, -6.9, -6.05, 1.25), cyx(*BA, 6.05, 6.9, 1.25)), 'Axe supérieur', 'acier')
c = comp('Biellettes arrière')
for s_, n_ in ((-1,'G'),(1,'D')):
    o_ = lambda a_, b_: sorted((a_*s_, b_*s_))
    b2 = bielle(PA, RL, 1.15, 1.15, *o_(5.73,6.27)); cut(b2, cyx(*PA, -9, 9, .44), cyx(*RL, -9, 9, .44), cyx(*lerp(PA,RL,.5), -9, 9, .5))
    put(c, b2, 'Biellette arrière '+n_, 'alup')
    put(c, uni(cyx(*PA, *o_(4.0,6.65), .42), cyx(*PA, *o_(6.32,6.72), .8)), 'Vis patte cadre '+n_, 'acier')
c = comp('Biellette pot')
b3 = bielle(PC, PM, 1.15, 1.15, 6.4, 6.94); cut(b3, cyx(*PC, 0, 9, .44), cyx(*PM, 0, 9, .44), cyx(*lerp(PC,PM,.5), 0, 9, .5))
put(c, b3, 'Biellette de pot', 'alup')
put(c, uni(cyx(*PC, 4.7, 7.3, .42), cyx(*PC, 6.98, 7.4, .8)), 'Vis biellette pot cadre', 'acier')
# lanceur : pedale, axe de renvoi, bras et biellette de poussee vers le moteur
LD = P(291,207)
q = extr([P(319,222), P(324,222), P(324,227), P(319,227)], -12.29, -11.75); q = uni(q, bielle(LP, P(320,223), 1.2, 1.0, -12.29, -11.75)); cut(q, cyx(*LP, -20, 0, .62))
put(getcomp('Cadre'), q, 'Palier de lanceur', 'cadre')
c = comp('Lanceur')
put(c, uni(cyx(*LP, -14.2, -4.7, .6), cyx(*LP, -14.45, -13.9, .95)), 'Axe de renvoi', 'acier')
ba = uni(bielle(LP, LQ, 1.1, .8, -7.9, -7.2), cyx(*LP, -8.3, -6.6, 1.0)); cut(ba, cyx(*LP, -20, 0, .605), cyx(*LQ, -20, 0, .41)); put(c, ba, 'Bras de poussée', 'alup')
pe = uni(bielle(LP, LD, 1.15, .85, -13.85, -13.2), cyx(*LD, -14.6, -13.2, .6)); cut(pe, cyx(*LP, -20, 0, .605), cyx(*lerp(LP,LD,.5), -20, 0, .42)); put(c, pe, 'Pédale de lanceur', 'alup')
ca = uni(cyx(*LD, -19.6, -14.61, .85), cyx(*LD, -19.9, -19.6, 1.05))
for k in range(4): cut(ca, cut(cyx(*LD, -15.6-k, -15.3-k, 1.2), cyx(*LD, -21, -13, .72)))
put(c, ca, 'Caoutchouc de pédale', 'pneu')
c = comp('Biellette lanceur')
LB = math.dist(RL, LQ); wb = lambda t_, y_=-6.9: (lambda q_: (q_[0], y_, q_[1]))(lerp(RL, LQ, t_/LB))
YB = -7.55
r_ = uni(cyx(*RL, -7.9, -7.2, 1.0), cyl(wb(.7,YB), wb(LB-1.9,YB), .36)); cut(r_, cyx(*RL, -20, 0, .52))
ch_ = uni(beam(wb(LB-2.2,YB), wb(LB-1.4,YB), 1.3, .7), beam(wb(LB-1.5,-8.1), wb(LB+.6,-8.1), 1.3, .3), beam(wb(LB-1.5,-7.0), wb(LB+.6,-7.0), 1.3, .3), beam(wb(LB-1.5,YB), wb(LB-1.2,YB), 1.3, 1.4))
cut(ch_, cyx(*LQ, -20, 0, .41)); put(c, uni(r_, ch_), 'Biellette de poussée', 'acier'); put(c, cyx(*LQ, -8.4, -6.75, .4), 'Axe de chape', 'chrome')

# variateur : joues coniques, V ouvert vers l'exterieur
def cone(y0, r0, y1, r1): return cyl(P3(*CR,y0), P3(*CR,y1), r0, r1)
fy = lambda r_: .65 + (r_-E0)*TN
Ri, Re = 2.75, 6.2
c = comp('Variateur tournant')
v = uni(cone(YI+fy(Ri), Ri, YI+fy(Re), Re), cy(*CR, YI+fy(Re), YI+1.75, Re), cy(*CR, YI+1.75, YI+3.5, 5.3), cy(*CR, YP-.05, YI+3.5, 1.3), cy(*CR, YI+3.4, -4.62, 1.0))
put(c, v, 'Joue fixe et cloche', 'alup')
pb = cut(cy(*CR, YP-.4, YP-.03, 5.2), cy(*CR, YP-1, YP+1, 1.31))
for k in range(6):
    t_ = k*math.pi/3+.3; q0, q1 = [(CRX[0]+r_*math.cos(t_), CRX[1]+r_*math.sin(t_)) for r_ in (2.3,4.4)]
    cut(pb, uni(beam((q0[0],YP-.2,q0[1]), (q1[0],YP-.2,q1[1]), .6, 1), cyx(*q0,YP-.7,YP+.3,.3), cyx(*q1,YP-.7,YP+.3,.3)))
put(c, pb, 'Plateau à billes', 'inox')
put(c, uni(cy(*CR, YP-1.0, YP-.41, 1.2), cy(*CR, YP-.5, YP-.41, 1.6)), 'Écrou variateur', 'acier')
c = comp('Rotor allumage')
ro = cut(cy(*CR,6.7,8.2,2.55), cy(*CR,7.9,9,1.55), cy(*CR,5,9,.62)); cut(ro, *[cyl(po(k*math.pi/2+.4,2.05,7.6), po(k*math.pi/2+.4,2.05,9), .2) for k in range(4)])
put(c, ro, 'Rotor', 'rouge'); put(c, beam(po(0,1.75,8.215), po(0,2.5,8.215), .16, .03), 'Repère d\'avance', 'blanc')
put(c, cy(*CR,5.66,8.6,.6), 'Bout de vilebrequin', 'acier'); put(c, cut(cy(*CR,7.91,8.45,1.05), cy(*CR,5,9,.61)), 'Écrou rotor', 'acier')
c = comp('Joue mobile')
j_ = uni(cone(YI-fy(Ri), Ri, YI-fy(Re), Re), cy(*CR, YP+.06, YI-fy(Re), Re))
cut(j_, cone(YP+.05, 4.4, YP+.93, 2.0), cy(*CR, YP-1, YV+3, 1.34))
put(c, j_, 'Joue mobile', 'alup')
c = comp('Billes'); poser_billes(c, E0, 0)
c = comp('Courroie'); poser(c, courroie(E0, 0), 'Courroie', 'pneu')
c = comp('Relais tournant')
h = P(*HUB); yv = YV
pc = lambda y0, r0, y1, r1: cyl(P3(*HUB,yv+y0), P3(*HUB,yv+y1), r0, r1)
gy = lambda r_: .72 + (r_-EP)*TN
p = uni(pc(-.5,9.7,.5,9.7), pc(gy(9.7),9.7,gy(11.6),11.6), pc(gy(11.6),11.6,1.2,11.6), pc(-gy(9.7),9.7,-gy(11.6),11.6), pc(-gy(11.6),11.6,-1.2,11.6), pc(-1.8,7.4,-1.1,7.4))
cut(p, cut(pc(-1.3,9.2,-.55,9.2), pc(-1.3,7.4,-.5,7.4)), cut(pc(.55,9.2,1.3,9.2), pc(.5,3.6,1.3,3.6)))
cut(p, *[cyx(h[0]+5.4*math.cos(k*math.pi/6), h[1]+5.4*math.sin(k*math.pi/6), yv-3, yv+3, .95) for k in range(12)])
cut(p, *[cyx(h[0]+2.9*math.cos(k*math.pi/3), h[1]+2.9*math.sin(k*math.pi/3), yv-3, yv+3, .5) for k in range(6)])
put(c, cut(p, cy(*HUB,-20,20,1.1)), 'Poulie réceptrice', 'alup')
put(c, uni(cy(*HUB,-15.4,7.6,1.08), cy(*HUB,-12.4,-11.02,1.7)), 'Axe de relais', 'acier')
def boucle(a, ra, b, rb, y, w, ep):
    """courroie/chaine : enveloppe exterieure moins interieure"""
    def hull(e):
        t1, t2 = tangents(a, ra+e, b, rb+e)
        q = extr([t1[0], t1[1], t2[1], t2[0]], y-w/2, y+w/2)
        return uni(q, cyx(*a, y-w/2, y+w/2, ra+e), cyx(*b, y-w/2, y+w/2, rb+e))
    o = hull(ep); return cut(o, hull(0))
yc = -6.55
def pignon(x, z, R, n, y, e=.45):
    s = cyx(x, z, y-e/2, y+e/2, R)
    for k in range(n):
        t = 2*math.pi*(k+.5)/n; cut(s, cyx(x+R*math.cos(t), z+R*math.sin(t), y-1, y+1, .36))
    return s
put(c, cut(pignon(*h, 2.7, 13, yc), cyx(*h, -20, 20, 1.1)), 'Pignon de sortie', 'acier')
c = getcomp('Roue arrière')
s = pignon(rx, rz, 14.6, 56, yc)
cut(s, cyx(rx, rz, -9, 9, .85), *[cyx(rx+11*math.cos(k*math.pi/6), rz+11*math.sin(k*math.pi/6), -9, 0, 1.6) for k in range(12)])
cut(s, *[cyx(rx+6.6*math.cos((k+.5)*math.pi/4), rz+6.6*math.sin((k+.5)*math.pi/4), -9, 0, .9) for k in range(8)])
put(c, s, 'Couronne arrière', 'alup')
put(c, cut(cyx(rx, rz, -6.3, -3.2, 5.0), cyx(rx, rz, -9, 0, .85)), 'Porte-couronne', 'noir')
c = comp('Transmission')
# chaine : deux plaques exterieures + ame
ch = boucle(h, 2.45, (rx,rz), 14.35, yc, .9, .75)
cut(ch, cyx(*h, yc-.24, yc+.24, 3.3), cyx(rx, rz, yc-.24, yc+.24, 15.2))
put(c, ch, 'Chaîne', 'laiton')

c = comp('Échappement')
R_ = [((190,212),0,1.75),((183.5,219),0,1.8),((180.5,232),0,1.9),((180,247),.2,2.05),((185,262),.7,2.3),((197,273),1.5,2.75),((212,278.5),2.5,3.5),((228,281),3.6,4.35),((244,281.5),4.9,4.8),((258,280.5),6.4,4.6),((271,278),8.0,3.7),((284,275),9.2,2.75),((299,272),10.0,1.9),((316,270),10.5,1.3),((334,269),10.75,1.2),((352,268.5),10.8,1.2)]
body, S = tube_var([(P3(*p, y), r) for p, y, r in R_])
fut = cyl(lerp(CA,CB,.2), lerp(CA,CB,.9), 5.95)
RO, _r = S[6]; dr = vec(S[5][0], S[7][0]); dr.normalize(); fr_ = lambda t_, y_=0: (RO[0]+dr.x*t_, RO[1]+dr.y*t_+y_, RO[2]+dr.z*t_)
bas = half(RO, (dr.x,dr.y,dr.z)); tub = cp(body); cut(tub, bas, sph(RO, 2.63), fut)
boo(body, half(RO, (dr.x,dr.y,dr.z)), I); body = uni(body, sph(RO, 2.6))
sg = uni(cyl(fr_(-2.9), fr_(-2.0), 2.1, 3.15), cyl(fr_(-2.0), fr_(.75), 3.15), beam(fr_(-1.4,-4.2), fr_(-.9,-4.2), 1.2, 1.6), beam(fr_(-1.4,4.2), fr_(-.9,4.2), 1.2, 1.6), beam(fr_(-1.4,-3), fr_(-.9,-3), 1.2, 1.6), beam(fr_(-1.4,3), fr_(-.9,3), 1.2, 1.6))
cut(sg, sph(RO, 2.63), fut, cp(cas)); sg = uni(sg, tub); put(getcomp('Moteur'), sg, 'Siège de rotule de pot', 'inox')
put(c, body, 'Pot de détente à rotule', 'acier')
for sy, n_ in ((-1,'G'),(1,'D')):
    pa = cut(beam(fr_(4.3, sy*3.2), fr_(4.8, sy*3.2), 1.2, 3.6), cp(body)); put(c, pa, 'Patte ressort '+n_, 'acier')
    for k in range(9): put(c, T.createTorus(pt(fr_(-.1+k*.42, sy*4.2)), dr, .42, .13), 'Ressort %s%d' % (n_, k+1), 'chrome')
    put(c, uni(cyl(fr_(-.88, sy*4.2), fr_(.0, sy*4.2), .13), cyl(fr_(3.2, sy*4.2), fr_(4.28, sy*4.2), .13)), 'Crochets ressort '+n_, 'chrome')
for i, k_ in enumerate((12, 18, 24, 30, 36)):
    p, r = S[k_]; d_ = vec(S[k_-1][0], S[k_+1][0]); d_.normalize()
    put(c, cut(T.createTorus(pt(p), d_, r, .1), cp(body)), 'Cordon de soudure %d' % (i+1), 'inox')
s0, s1 = P3(351,268.5,10.8), P3(414,264.5,11.2); w_ = lambda t_: lerp(s0, s1, t_)
put(c, cut(uni(cyl(w_(0), w_(.10), 1.4, 2.9), cyl(w_(.10), w_(.14), 3.05)), cp(body)), 'Embout avant', 'alup')
put(c, cyl(w_(.1401), w_(.94), 2.95), 'Silencieux', 'noirb')
put(c, uni(cyl(w_(.9401), w_(.98), 3.05), cyl(w_(.98), w_(1.0), 3.05, 2.6)), 'Embout arrière', 'alup')
put(c, cut(cyl(w_(1.001), w_(1.10), 1.3), cyl(w_(1.0), w_(1.2), 1.0)), 'Sortie', 'acier')
lg = uni(cyx(*PM, 6.97, 8.9, .9), beam(P3(299,262,8.6), P3(299,270.5,9.4), 2.0, .6)); cut(lg, cp(body), cyx(*PM, 0, 12, .43))
put(c, lg, 'Patte de pot', 'acier')
put(c, uni(cyx(*PM, 5.95, 8.8, .42), cyx(*PM, 5.95, 6.37, .8)), 'Vis biellette pot', 'acier')

c = comp('Refroidissement')
r0, r1 = P3(157,170,0), P3(166,231,0)
rad = beam(r0, r1, 3.0, 17.5); put(c, rad, 'Faisceau radiateur', 'noir')
for t0, t1, n in ((-.09,0,'haute'), (1,1.09,'basse')):
    put(c, beam(lerp(r0,r1,t0), lerp(r0,r1,t1), 3.8, 18.5), 'Boîte à eau '+n, 'alu')
for k in range(9):
    q = lerp(r0, r1, (k+.5)/9); d2 = vec(r0, r1); d2.normalize()
    m = (q[0]-d2.z*-1.6*-1, 0, q[2]+d2.x*1.6*-1)
    fx, fz = (d2.z*1.62, -d2.x*1.62)      # vers l'avant
    put(c, cyl((q[0]+fx, -8.4, q[2]+fz), (q[0]+fx, 8.4, q[2]+fz), .13), 'Ailette radiateur %d' % (k+1), 'alu')
print('ok', math.hypot(rx, 0), rz)
