def table(px): return sorted(P(*p) for p in px)
def section(w, zt, zb, nt, nb, N=24):
    zc, h, out = (zt+zb)/2, (zt-zb)/2, []
    for i in range(N):
        t = 2*math.pi*(i+.5)/N; co, si = math.cos(t), math.sin(t); n = nt if si > 0 else nb
        out.append((w*math.copysign(abs(co)**(2/n), co), zc + h*math.copysign(abs(si)**(2/n), si)))
    return out
def corps(xs, top, bot, wid, off, nt, nb):
    S = []
    for i, x in enumerate(xs):
        x2 = x + (-off if i == 0 else off if i == len(xs)-1 else 0)
        S.append((x2, section(smooth(wid,x)+off, smooth(top,x)+off, smooth(bot,x)-off, nt, nb)))
    return loft(S)
def lisse(pts, n=6):
    """courbe Catmull-Rom echantillonnee"""
    out = []; q = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(q)-2):
        for k in range(n):
            t = k/n; a,b,c_,d = q[i-1:i+3]
            out.append(tuple(.5*(2*b[j]+(c_[j]-a[j])*t+(2*a[j]-5*b[j]+4*c_[j]-d[j])*t*t+(3*b[j]-a[j]-3*c_[j]+d[j])*t**3) for j in (0,1)))
    return out + [pts[-1]]
def poly(px): return [P(*p) for p in px]
def deco(c, bande, bodies, name, mat='bleu'):
    for i, l in enumerate(bodies):
        boo(l, cp(bande), I)
        if l.faces.count: put(c, l, '%s %d' % (name, i+1), mat)

def coque():
    c = comp('Coque réservoir-selle')
    top = table([(161,116),(178,111),(205,107),(232,103),(262,100),(285,100),(300,104),(312,116),(322,132),(335,139),(362,139),(380,135),(392,122),(401,107),(412,99),(428,97),(450,100),(480,113),(500,124)])
    bot = table([(161,119),(200,146),(235,162),(290,157),(330,161),(365,169),(390,166),(430,153),(470,139),(500,128)])
    X = lambda p: P(p,130)[0]
    wid = [(X(161),5.5),(X(185),8.5),(X(230),13),(X(265),14.2),(X(295),13),(X(325),11),(X(365),12),(X(400),12.8),(X(440),11.5),(X(475),8),(X(500),3.2)]
    xs = [X(p) for p in (161,185,215,245,275,296,310,322,336,360,378,390,400,412,430,455,480,500)]
    ext = corps(xs, top, bot, wid, 0, 2.5, 4)
    inn = corps([xs[0]+1.0]+xs[1:-1]+[xs[-1]-1.5], top, bot, wid, -.4, 2.5, 4)
    gx, gz = P(276,151)
    for s in (-1, 1):
        cut(ext, ellipsoide((gx, 18.4*s, gz), (22.5, 7.4, 15.0)))
        cut(inn, ellipsoide((gx, 18.4*s, gz), (22.9, 7.8, 15.4)))
    bas = move(cp(inn), 0, 0, -1.3)
    for s in (-1, 1): cut(bas, ellipsoide((gx, 18.4*s, gz), (22.9, 7.8, 15.4)))
    sh = cp(ext); cut(sh, cp(inn), bas)
    f = getcomp('Cadre')
    for b in f.bRepBodies:
        if b.name in ('Poutre caisson','Tube goulotte','Traverse de selle') or b.name.startswith('Longeron sup'):
            T.booleanOperation(sh, T.copy(b), D)
    put(c, sh, 'Coque monobloc', 'blanc')
    # mousse de selle
    pad = corps(xs, top, bot, wid, .9, 2.5, 4); cut(pad, cp(ext))
    boo(pad, extr([P(328,60), P(381,60), P(381,139), P(328,146)], -8, 8), I)
    put(c, pad, 'Mousse de selle', 'noir')
    put(c, uni(cy(196,103,0,0.01,.01) if 0 else cyl(P3(192,112,0), P3(191,104.5,0), 2.6)), 'Bouchon de réservoir', 'alup')
    band = corps(xs, top, bot, wid, .07, 2.5, 4); cut(band, ext)
    for s, n in ((-1,'G'), (1,'D')):
        y0, y1 = sorted((2*s, 20*s))
        x, z = P(206,119); deco(c, band, text('BIDALOT', 2.3, x, z, y0, y1, flip=s>0, ang=.05*-s*-1 if s<0 else -.05), 'BIDALOT '+n)
        x, z = P(450,122); deco(c, band, text('1', 8.0, x, z, y0, y1, flip=s>0, ital=True), 'Numéro '+n)

def carenage():
    c = comp('Carénage')
    top = table([(47,116),(50,108),(58,95),(76,76),(98,57),(118,47),(136,43),(150,45),(166,50)])
    bot = table([(47,121),(52,133),(62,150),(82,173),(110,200),(140,222),(166,236)])
    X = lambda p: P(p,130)[0]
    wid = [(X(47),2.6),(X(49),5.6),(X(53),8.6),(X(60),11.4),(X(76),14.2),(X(98),16.4),(X(118),17.2),(X(140),17.2),(X(166),16.6)]
    xs = [X(p) for p in (47,48.5,51,56,64,76,90,106,124,145,166)]
    ext = corps(xs, top, bot, wid, 0, 2.0, 2.3)
    inn = loft([(x+.75, section(smooth(wid,x)-.4, smooth(top,x)-.4, smooth(bot,x)+.4, 2.0, 2.3)) for x in xs[1:]])
    sh = cut(cp(ext), inn)
    bord = lisse([(150,52),(146,66),(124,81),(111,101),(112,123),(128,141),(154,151),(158,166),(152,196),(148,214),(126,205),(101,184),(79,157),(63,138),(50,125),(40,116)])
    cut(sh, extr(poly([(152,20)] + bord + [(30,320),(300,320),(300,20)]), -30, 30))
    # passage de roue et de fourche
    cut(sh, extr(poly([(56,129),(79,154),(100,165),(180,165),(180,260),(56,260)]), -12.6, 12.6))
    haut = extr(poly([(70,10),(74,80)] + lisse([(76,77),(100,73),(125,68),(150,58)]) + [(180,50),(180,10)]), -30, 30)
    put(c, boo(cp(sh), cp(haut), I), 'Bulle', 'bulle')
    put(c, cut(sh, haut), 'Tête de fourche', 'blanc')
    band = corps(xs, top, bot, wid, .07, 2.0, 2.3); cut(band, ext)
    for s, n in ((-1,'G'), (1,'D')):
        y0, y1 = sorted((8*s, 25*s))
        x, z = P(127,161); deco(c, band, text('BIDALOT', 2.1, x, z, y0, y1, flip=s>0), 'BIDALOT '+n)
        x, z = P(134,180); deco(c, band, text('RS', 4.6, x, z, y0, y1, flip=s>0, ital=True), 'RS '+n)
    def face(bs):
        m = C.Matrix3D.create(); m.setToRotation(-math.pi/2, vec((0,0,1)), pt((0,0,0)))
        for b in bs: T.transform(b, m)
        return bs
    zf = P(60,96)[1]
    # texte ecrit dans XZ a y<0 puis tourne : -Y -> -X
    deco(c, band, face(text('1', 9.0, 0, P(66,90)[1], -30, 12)), 'Numéro avant')
    deco(c, band, face(text('BIDALOT', 1.9, 0, P(51,109)[1], -30, 12)), 'BIDALOT avant')
    for s, n in ((-1,'G'), (1,'D')):
        put(c, pipe([F3(52,2.0*s,1.0), P3(100,112,4.5*s), P3(63,108,6*s)], .6, 4), 'Araignée '+n, 'noir')

def gardeboue():
    c = comp('Garde-boue')
    def aile(x, z, R, r, a0, a1, tip0, tip1):
        t = cut(tor(x, z, R, r), tor(x, z, R, r-.3)); q = []; N = 30
        for i in range(N+1):
            u = i/N; a = math.radians(a0+(a1-a0)*u)
            e = max(0, 1-u/.22)**2*tip0 + max(0, 1-(1-u)/.22)**2*tip1
            q.append((x+(25.0+e)*math.cos(a), z+(25.0+e)*math.sin(a)))
        for i in range(N+1):
            a = math.radians(a1+(a0-a1)*i/N); q.append((x+36*math.cos(a), z+36*math.sin(a)))
        return boo(t, extr(q, -12, 12), I)
    put(c, aile(0, 27.5, 23.4, 6.0, 24, 126, 1.5, 3.6), 'Garde-boue avant', 'blanc')
    put(c, aile(rx, rz, 23.0, 6.15, 62, 184, 3.6, 1.0), 'Garde-boue arrière', 'blanc')
    for s, n in ((-1,'G'), (1,'D')):
        a = F3(27.5, 7.4*s); put(c, beam((a[0], 4.9*s, a[2]), (a[0], 7.18*s, a[2]), 2.5, .5, ref=(1,0,0)), 'Patte garde-boue '+n, 'noir')
def reposepieds():
    c = comp('Repose-pieds')
    for s, n in ((-1,'G'), (1,'D')):
        y = 12.6*s; y2 = 12.6*s
        pl = extr(poly([(306,205),(314,203),(330,222),(327,230),(319,229)]), y-.3, y+.3)
        put(c, cut(pl, cy(310.5,207,-30,30,.45)), 'Platine '+n, 'alu')
        put(c, cy(310.5,207, min(5.9*s,13.3*s), max(5.9*s,13.3*s), .5), 'Fixation '+n, 'acier')
        put(c, uni(cy(325,225, min(12.95*s,22*s), max(12.95*s,22*s), 1.0), cy(325,225, min(21.6*s,22.2*s), max(21.6*s,22.2*s), 1.35)), 'Repose-pied '+n, 'noir')
