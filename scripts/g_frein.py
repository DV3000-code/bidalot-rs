def etrier(c, cx, cz, alpha, yd, s, Rd, rport, nom, patte):
    """etrier 2 pistons opposes ; s = cote exterieur (-1 gauche, +1 droite)"""
    ca, sa = math.cos(alpha), math.sin(alpha); k = Rd - 11.5
    L = lambda u, v: (cx + (u+k)*ca - v*sa, cz + (u+k)*sa + v*ca)
    Y = lambda d: yd + s*d                    # d>0 : vers l'exterieur
    def ex(px, d0, d1): a, b = sorted((Y(d0), Y(d1))); return extr([L(*p) for p in px], a, b)
    def cyl_(p, d0, d1, r, r2=None): q = L(*p); return cyl((q[0], Y(d0), q[1]), (q[0], Y(d1), q[1]), r, r2)
    L1, L2 = (7.7, 2.9), (11.7, 5.6)
    prof = [(6.7,-1.5),(7.6,-2.7),(11.2,-2.9),(12.9,-2.3),(13.5,-1.2),(13.5,1.6),(12.9,3.0),(11.4,3.4),(8.4,3.2),(6.9,2.4)]
    b = uni(ex(prof, -2.6, 2.7), cyl_((9.2,0), .3, 2.7, 2.65), cyl_(L2, .9, 2.7, .95), ex([(12.9,2.4),(12.6,5.6),(10.8,5.6),(10.2,2.6)], .9, 2.7), cyl_(L1, .9, 2.7, .95))
    b = uni(b, cyl_((9.2,0), 2.7, 3.15, 2.35, 2.2), cyl_((9.2,0), -2.6, -2.95, 2.1, 1.9))
    cut(b, cyl_((9.2,0), 3.0, 3.3, 1.75))
    cut(b, cyx(cx, cz, *sorted((Y(-.62), Y(.62))), Rd+.35))                    # passage du disque
    cut(b, cyx(cx, cz, *sorted((Y(-6), Y(.05))), rport+.15))                   # degagement porte-disque
    # nervures sur le pontet
    for v in (-.75, -.05, .65): cut(b, ex([(13.15,v),(13.15,v+.3),(14,v+.3),(14,v)], -2.0, 2.0))
    cut(b, cyl_(L1, 0, 4, .42), cyl_(L2, 0, 4, .42))
    put(c, b, 'Étrier 2 pistons '+nom, 'noir')
    put(c, cyl_((9.2,0), 3.0, 3.08, 1.7), 'Cache-piston '+nom, 'noirb')
    for i, (d0, d1) in enumerate(((-.60,-.22),(.22,.60))):
        q = ex([(8.75,-2.1),(11.2,-2.3),(11.2,2.3),(8.75,2.1)], d0, d1); put(c, q, 'Plaquette %s %d' % (nom, i+1), 'laiton')
    for i, p in enumerate(((12.5,-1.6),(12.4,2.4))):
        put(c, cut(cyl_(p, 2.71, 3.2, .5), cyl_(p, 3.0, 3.5, .25)), 'Vis assemblage %s %d' % (nom, i+1), 'acier')
    # purge + raccord de durite
    q0, q1 = L(13.51, .9), L(14.5, 1.1); yb = Y(1.6)
    put(c, uni(cyl((q0[0],yb,q0[1]), (q1[0],yb,q1[1]), .42), cyl(lerp((q0[0],yb,q0[1]),(q1[0],yb,q1[1]),.35), lerp((q0[0],yb,q0[1]),(q1[0],yb,q1[1]),.7), .68)), 'Raccord '+nom, 'alup')
    p0, p1 = L(13.0,-2.0), L(14.0,-2.5)
    put(c, cyl((p0[0],Y(1.6),p0[1]), (p1[0],Y(1.6),p1[1]), .28), 'Purge '+nom, 'laiton')
    # patte de fixation et vis
    y0, y1 = sorted((Y(2.72), Y(3.45)))
    pl = extr([L(*p) if len(p) == 2 else (p[0], p[1]) for p in patte(L1, L2)], y0, y1)
    pl = uni(pl, cyl_(L1, 2.72, 3.45, .95), cyl_(L2, 2.72, 3.45, .95)); cut(pl, cyl_(L1, 0, 5, .42), cyl_(L2, 0, 5, .42), cyl_((9.2,0), 2, 5, 2.4))
    for i, p in enumerate((L1, L2)):
        put(c, uni(cyl_(p, .95, 3.45, .4), cyl_(p, 3.46, 4.0, .75)), 'Vis étrier %s %d' % (nom, i+1), 'acier')
    return pl, (q1[0], yb, q1[1])
