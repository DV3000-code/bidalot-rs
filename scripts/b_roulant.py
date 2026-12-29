rx, rz = RA
def wheel(name, x, z, Rm, rt, w, disc_side):
    c = comp(name)
    ty = tor(x, z, Rm, rt); cut(ty, cyx(x, z, -8, 8, 20.6))
    # rainures de bande de roulement
    for y in (-1.1, 1.1): cut(ty, cut(cyx(x, z, y-.15, y+.15, Rm+rt+1), cyx(x, z, y-1, y+1, Rm+math.sqrt(rt*rt-1.6)-.35)))
    put(c, ty, 'Pneu', 'pneu')
    rim = cyx(x, z, -w/2, w/2, 20.6)
    for s in (-1, 1): rim = uni(rim, cyx(x, z, s*(w/2-.15)-.25, s*(w/2-.15)+.25, 21.2))
    cut(rim, cyx(x, z, -9, 9, 18.9))
    rim = uni(rim, cyx(x, z, -3.2, 3.2, 4.3))
    for k in range(3):
        a = math.radians(90 + 120*k)
        R = lambda u, v: (x + u*math.cos(a) - v*math.sin(a), z + u*math.sin(a) + v*math.cos(a))
        sp = extr([R(2,-3), R(12,-3.1), R(16,-4.0), R(19.4,-6.6), R(19.4,6.6), R(16,4.0), R(12,3.1), R(2,3)], -1.3, 1.3)
        cut(sp, extr([R(7.5,-.9), R(8,-1.1), R(14,-1.3), R(17.6,-2.9), R(17.6,2.9), R(14,1.3), R(8,1.1), R(7.5,.9)], -3, 3))
        rim = uni(rim, sp)
    cut(rim, cyx(x, z, -9, 9, .85))
    put(c, rim, 'Jante 3 bâtons doubles', 'blanc')
    return c
def disc(x, z, y, R, r):
    d = cut(cyx(x, z, y-.2, y+.2, R), cyx(x, z, y-1, y+1, r))
    for k in range(18):
        a = k*math.pi/9; q = R - 1.2 - 1.1*(k % 3)
        cut(d, cyx(x+q*math.cos(a), z+q*math.sin(a), y-1, y+1, .35))
    return d
c = wheel('Roue avant', 0, 27.5, 23.4, 4.1, 5.8, -1)
put(c, disc(0, 27.5, -6.2, 11.5, 7.6), 'Disque avant', 'inox')
st = cut(cyx(0, 27.5, -6.0, -3.2, 7.9), cyx(0, 27.5, -9, 0, .85)); cut(st, cyx(0,27.5,-5.5,-3,6.6))
cut(st, *[cyx(5*math.cos(a), 27.5+5*math.sin(a), -9, 0, 1.2) for a in [k*math.pi/3 for k in range(6)]])
put(c, st, 'Porte-disque avant', 'noir')
c = wheel('Roue arrière', rx, rz, 23.0, 4.5, 6.6, 1)
put(c, disc(rx, rz, 6.4, 9, 5.8), 'Disque arrière', 'inox')
put(c, cut(cyx(rx, rz, 3.2, 6.2, 6.1), cyx(rx, rz, 0, 9, .85)), 'Porte-disque arrière', 'noir')
put(c, uni(cyx(rx, rz, -11.6, 11.6, .8), cyx(rx, rz, -12.4, -10.75, 1.5), cyx(rx, rz, 10.75, 12.4, 1.5)), 'Axe arrière', 'acier')

c = comp('Fourche')
yf = 9.5
for s, n in ((-1,'G'), (1,'D')):
    y = s*yf
    leg = uni(cyl(F3(2,y), F3(30,y), 2.3), cyl(F3(30,y), F3(32,y), 2.5), sph(F3(2,y), 2.3), cyx(0, 27.5, y-1.9, y+1.9, 2.4))
    cut(leg, cyx(0, 27.5, -20, 20, .8))
    put(c, leg, 'Fourreau '+n, 'alu')
    put(c, cyl(F3(32.02,y), F3(66,y), 1.6), 'Tube plongeur '+n, 'chrome')
    put(c, cyl(F3(66.02,y), F3(67.2,y), 1.8), 'Bouchon '+n, 'bleu')
put(c, uni(cyx(0, 27.5, -11.8, 11.8, .78), cyx(0,27.5,-12.3,-11.45,1.3), cyx(0,27.5,11.45,12.3,1.3)), 'Axe avant', 'acier')
for t, n in ((38.6,'Té inférieur'), (64.2,'Té supérieur')):
    b = beam(F3(t+1,-11.6,1.2), F3(t+1,11.6,1.2), 4.4 if 0 else 2.0, 6.2, ref=(fork(1,1)[0]-fork(1,0)[0],0,fork(1,1)[1]-fork(1,0)[1]))
    for s in (-1,1): cut(b, cyl(F3(t-3,s*yf), F3(t+4,s*yf), 1.6))
    put(c, b, n, 'noir')
put(c, uni(cyl(F3(38,0,3.6), F3(66.5,0,3.6), 1.2), cyl(F3(66.3,0,3.6), F3(67.6,0,3.6), 1.7)), 'Pivot de direction', 'acier')
# --- etrier avant
fa = math.atan2(fork(10)[1]-27.5, fork(10)[0])
def patte_av(L1, L2):
    g = fa - math.radians(24)                    # ligne de fourreau dans le repere de l'etrier
    F_ = lambda t: (t*math.cos(g), t*math.sin(g))
    return [(L1[0]-.7, L1[1]-.5), (L2[0]+.8, L2[1]-.5), F_(15.0), F_(8.6)]
pl, ra_ = etrier(c, 0, 27.5, math.radians(24), -6.2, -1, 11.5, 7.9, 'avant', patte_av)
for b_ in c.bRepBodies:
    if b_.name == 'Fourreau G': cut(pl, T.copy(b_))
put(c, pl, 'Patte étrier avant', 'alu')
put(c, pipe([ra_, (ra_[0]+3.5, ra_[1]-.2, ra_[2]+2.5), F3(24,-7.6,5.6), F3(37,-7,-3.4), F3(56,-8.5,-4.2), F3(59,-14.3,-3.6)], .3, 3), 'Durite de frein', 'noir')
sup = next(o for o in root.occurrences if o.component.name == 'Bras oscillant').component
for b_ in [x for x in sup.bRepBodies if 'arrière' in x.name]: b_.deleteMe()
pl, rr_ = etrier(sup, rx, rz, math.radians(80), 6.4, 1, 9.0, 6.1, 'arrière',
   lambda L1, L2: [(rx-4.8,rz+9.8,0), (rx-3.3,rz+10.7,0), (rx-1.0,rz+6.0,0), (rx+.2,rz+2.22,0), (rx-2.6,rz+2.22,0)])
put(sup, pl, 'Patte étrier arrière', 'alu')

c = comp('Commandes')
for s, n in ((-1,'G'), (1,'D')):
    A = F3(61.5, s*yf); 
    put(c, cut(cyl(F3(60.3,s*yf), F3(62.8,s*yf), 2.5), cyl(F3(59,s*yf), F3(64,s*yf), 1.6)), 'Collier bracelet '+n, 'noir')
    a = F3(61.5, s*11.6, .6); b = F3(60.0, s*27.5, 6.5)
    put(c, cyl(a, b, 1.1), 'Demi-guidon '+n, 'noirb')
    g0, g1 = lerp(a, b, .42), lerp(a, b, 1.02)
    put(c, uni(cut(cyl(g0, g1, 1.7), cyl(lerp(a,b,.3), lerp(a,b,1.0), 1.1)), cyl(g0, lerp(a,b,.45), 2.3)), 'Poignée '+n, 'rouge')
    m = lerp(a, b, .30)
    put(c, cut(uni(cyl(lerp(a,b,.2), lerp(a,b,.4), 1.8), beam((m[0]-1,m[1],m[2]), (m[0]-4,m[1],m[2]+.3), 1.6, 3.6)), cyl(a, b, 1.1)), 'Cocotte '+n, 'noir')
    put(c, pipe([(m[0]-3.4,m[1]+s*.5,m[2]), (g0[0]-5,g0[1]+s*3,g0[2]), (g1[0]-5,g1[1]-s*1,g1[2])], .45, 2), 'Levier '+n, 'alup')
q, q2 = P3(121,90,0), P3(128,82,0)
put(c, cyl(q, q2, 4.0), 'Compte-tours', 'noir')
put(c, cyl(q2, lerp(q,q2,1.03), 3.6), 'Cadran', 'blanc')
put(c, cyl(F3(66.4,0,-.6), lerp(q,q2,.5), .7), 'Support compte-tours', 'noir')

c = comp('Amortisseurs')
for s, n in ((-1,'G'), (1,'D')):
    y = 12.6*s
    lo, hi = P3(410.5,230,y), P3(364,171,y); L = dist(lo, hi)
    at = lambda t: lerp(lo, hi, t/L)
    oe = lambda e_: cyx(e_[0], e_[2], y-1.3, y+1.3, 1.5)
    put(c, uni(oe(lo), cyl(at(.8), at(L*.10), 1.5), cyl(at(L*.10), at(L*.13), 1.7, 2.2), cyl(at(L*.13), at(L*.56), 2.2), cyl(at(L*.56), at(L*.575), 2.2, 2.0)), 'Corps à gaz '+n, 'inox')
    put(c, cut(cyl(at(L*.576), at(L*.61), 2.3), cyl(at(0), at(L), 1.62)), 'Bague joint '+n, 'noir')
    put(c, uni(cyl(at(L*.576), at(L*.90), 1.6), cyl(at(L*.90), at(L*.93), 1.75, 1.4), cyl(at(L*.93), at(L-.8), 1.3), oe(hi)), 'Tube supérieur '+n, 'alup')
    for t_ in (.16, .53): put(c, cut(cyl(at(L*t_), at(L*t_+.35), 2.27), cyl(at(0), at(L), 2.2)), 'Liseré %s%d' % (n, t_*100), 'bleu')
    v_ = at(L*.84); put(c, cut(uni(cyl(v_, (v_[0], v_[1]+2.3*s, v_[2]), .38), cyl((v_[0], v_[1]+2.3*s, v_[2]), (v_[0], v_[1]+2.75*s, v_[2]), .5)), cyl(at(0), at(L), 1.6)), 'Valve de gaz '+n, 'laiton')
    put(c, uni(cyx(lo[0], lo[2], min(9.9*s,14.4*s), max(9.9*s,14.4*s), .5), cyx(lo[0], lo[2], 14.0*s-.4, 14.0*s+.4, .95)), 'Vis basse '+n, 'acier')
    put(c, uni(cyx(hi[0], hi[2], min(5*s,14.4*s), max(5*s,14.4*s), .6), cyx(hi[0], hi[2], 14.0*s-.4, 14.0*s+.4, .95)), 'Vis haute '+n, 'acier')
f = getcomp('Cadre')
for s, n in ((-1,'G'), (1,'D')):
    b = beam(P3(349,154,5*s), P3(366,172,5*s), 2.4, 1.0)
    cut(b, cyx(P(364,171)[0], P(364,171)[1], -15, 15, .6))
    old = f.bRepBodies.itemByName('Support amortisseur '+n)
    if old: old.deleteMe()
    put(f, b, 'Support amortisseur '+n, 'cadre')
print('ok')
