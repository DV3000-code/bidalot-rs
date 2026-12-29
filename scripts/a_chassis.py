c = comp('Cadre')
# --- poutre caisson, retrecie vers la colonne
side = [P(146,107), P(158,109), P(262,190), P(262,194), P(222,194), P(152,158), P(133,152)]
xs = [p[0] for p in side]; x0, x1, x2 = min(xs)-1, P(158,130)[0], max(xs)+1
b = extr(side, -5, 5)
boo(b, extr([(x0,-2.6),(x1,-4.6),(x2,-4.6),(x2,4.6),(x1,4.6),(x0,2.6)], 0, 130, plan='xy'), I)
ih = [fork(40,3.6), fork(63,3.6)]
steer = lambda t: (fork(t,3.6)[0], 0, fork(t,3.6)[1])
cut(b, cyl(steer(35), steer(70), 2.7), cy(205,173,-6,6,1.5))
put(c, b, 'Poutre caisson', 'cadre')
put(c, cut(cyl(steer(41.5), steer(63), 2.7), cyl(steer(40), steer(65), 2.1)), 'Colonne de direction', 'cadre')
g = uni(cut(cy(205,173,-5.0,5.0,2.0), cy(205,173,-6,6,1.0)))
put(c, g, 'Bague de poutre', 'noir')
# --- tube de remplissage derriere la colonne
put(c, uni(cyl(P3(164,117,0), P3(161,101,0), 2.0), cyl(P3(161,101,0), P3(160.4,98,0), 2.4)), 'Tube goulotte', 'cadre')
SEAT, HUB, PIV = (350,153), (283,246), (322,243)
for s, n in ((-1,'G'), (1,'D')):
    y = 5*s
    st = cut(beam(P3(*SEAT, y), P3(*HUB, y), 2.5, 2.0), cy(*HUB,-9,9,1.1))
    put(c, st, 'Montant arrière '+n, 'cadre')
    r = beam(P3(258,192.5, y*.72), P3(318.5,196, y), 2.3, 1.6); cut(r, cp(st))
    put(c, r, 'Longeron horizontal '+n, 'cadre')
    f = beam(P3(236,192, y*.72), P3(281,244, y), 2.5, 1.8); cut(f, cp(st))
    put(c, f, 'Montant avant '+n, 'cadre')
    u = beam(P3(161,108, 2.6*s), P3(*SEAT, y), 1.8, 1.6)
    put(c, u, 'Longeron supérieur '+n, 'cadre')
    # platine de pivot de bras
    pl = extr([P(293,222), P(301,219), P(328,238), P(328,248), P(317,249), P(288,236)], y-.35*1, y+.35)
    cut(pl, cy(*PIV, -9, 9, .8), cp(st))
    if s > 0: pl = uni(pl, cyx(*PC, 5.0, 6.37, .95)); cut(pl, cyx(*PC, 4, 9, .45))
    if s < 0: pl = uni(pl, bielle(P(311,235), LP, 1.2, 1.15, -5.35, -4.65), cyx(*LP, -5.95, -4.65, 1.1)); cut(pl, cyx(*LP, -9, 0, .62), cp(st))
    put(c, pl, 'Platine de pivot '+n, 'cadre')
    p2 = extr([P(278,248), P(290,248), P(291,273), P(285,274)], y-.3, y+.3)
    cut(p2, cy(*HUB,-9,9,1.1), cy(287.5,269,-9,9,.45)); put(c, p2, 'Patte inférieure '+n, 'cadre')
    lo_ = lambda a_, b_: sorted((a_*s, b_*s))
    p3 = uni(bielle(PA, P(262,219.5), 1.2, .9, *lo_(4.05,4.7)), cyx(*PA, *lo_(4.05,5.7), 1.0)); cut(p3, cp(f), cyx(*PA, -9, 9, .45))
    put(c, p3, 'Patte moteur '+n, 'cadre')
put(c, cut(cy(*HUB,-6,6,2.6), cy(*HUB,-7,7,1.2)), 'Boîtier de relais', 'cadre')
put(c, cy(*SEAT,-6.2,6.2,1.3), 'Traverse de selle', 'cadre')
put(c, cy(318,196,-4,4,.8), 'Traverse médiane', 'cadre')

c = comp('Bras oscillant')
AX = (425,245)
YA = 9.5
hoop = pipe([P3(403,239,-YA), P3(352,203,-7.2), P3(346,199,-4.5), P3(346,199,4.5), P3(352,203,7.2), P3(403,239,YA)], 1.35, 3.5)
arms = []
for s in (-1,1):
    a = beam(P3(*PIV, s*YA), P3(440,245.3, s*YA), 4.4, 2.4)
    sl = uni(beam(P3(420,245,s*YA), P3(434,245.2,s*YA), 1.7, 4), cy(420,245,s*YA-2,s*YA+2,.85), cy(434,245.2,s*YA-2,s*YA+2,.85))
    cut(a, sl, cy(372,244,s*YA-2,s*YA+2,.6)); arms.append(a)
tubeP = uni(cy(*PIV,-10.7,-5.6,2.2), cy(*PIV,-10.7,-5.6,2.2))
sw = uni(arms[0], hoop, arms[1], cy(*PIV,-10.7,10.7,1.9),
         beam(P3(331,243.5,-9), P3(331,243.5,9), 1.5, 3.6, ref=(1,0,0)))
for s in (-1,1):
    sw = uni(sw, cyl(P3(354,205,s*7.9), P3(331,240,s*9.0), 1.1), cyl(P3(358,207,s*8.1), P3(371,240,s*9.3), 1.1))
    e = extr([P(404,240), P(417,240), P(414,229), P(407,229)], s*YA-.35, s*YA+.35)
    sw = uni(sw, e, cy(410.5,230,s*YA-.35,s*YA+.35,1.3))
cut(sw, cy(*PIV,-12,12,.8), cy(410.5,230,-12,12,.5),
    T.createBox(C.OrientedBoundingBox3D.create(pt((P(*PIV)[0],0,P(*PIV)[1])), vec((1,0,0)), vec((0,1,0)), 6, 10.9, 6)))
put(c, sw, 'Bras oscillant treillis', 'cadre')
put(c, uni(cy(*PIV,-11.2,11.2,.78), cy(*PIV,-11.8,-10.75,1.3), cy(*PIV,10.75,11.8,1.3)), 'Axe de bras', 'acier')
print('ok', [ (o.component.name, o.component.bRepBodies.count) for o in root.occurrences])
