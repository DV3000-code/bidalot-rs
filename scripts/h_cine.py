# cinematique variateur / moteur (cm, radians)
CR, HUB = (213,237), (283,246)
CRX, HBX = P(*CR), P(*HUB)
BA, HL = P(205,173), P(194,193)              # biellettes superieures : cadre, culasse
VB = (HL[0]-BA[0], HL[1]-BA[1])              # vecteur commun a toutes les biellettes
RL = P(258,240); PA = (RL[0]-VB[0], RL[1]-VB[1])   # arriere : carter, cadre
PM = P(299,262); PC = (PM[0]-VB[0], PM[1]-VB[1])   # pot : pot, cadre
LP = P(311,222)                              # axe du lanceur
RB, LEAN = 5.0, math.radians(50)
LQ = (LP[0]-RB*math.sin(LEAN), LP[1]+RB*math.cos(LEAN))    # bout du bras interieur, moteur en avant
YV, E0, E1, EP, TN = -9.3, 3.5, 5.3, 10.7, math.tan(math.radians(14))
YI = YV - (E1-E0)/2*TN                       # centre courroie cote moteur au ralenti
def dep(p):
    c_, s_ = math.cos(p), math.sin(p)
    return (VB[0]*c_-VB[1]*s_-VB[0], VB[0]*s_+VB[1]*c_-VB[1])
def longueur(e, p):
    d_ = dep(p); C_ = math.dist((CRX[0]+d_[0], CRX[1]+d_[1]), HBX); a_, b_ = e-.3, EP-.3; q_ = math.asin((b_-a_)/C_)
    return 2*C_*math.cos(q_) + a_*(math.pi-2*q_) + b_*(math.pi+2*q_)
LC = longueur(E0, 0)
def angle(e):
    lo, hi = 0, .8
    for _ in range(45):
        m_ = (lo+hi)/2
        if longueur(e, m_) > LC: lo = m_
        else: hi = m_
    return lo
def courroie(e, p):
    """courroie trapezoidale (2 couches) entre le variateur deplace et la poulie"""
    d_ = dep(p); a = (CRX[0]+d_[0], CRX[1]+d_[1]); b = HBX; pr = []
    ux, uz = b[0]-a[0], b[1]-a[1]; L_ = math.hypot(ux, uz); ba_ = math.atan2(uz, ux); al = math.acos((e-EP)/L_)
    N_ = [(math.cos(ba_+s*al), math.sin(ba_+s*al)) for s in (1,-1)]
    tg = [(-math.sin(ba_+s*al)*s, math.cos(ba_+s*al)*s) for s in (1,-1)]     # sens s'eloignant de la poulie
    for w_, h0, h1 in ((.80,.8,.25), (1.06,.3,0)):
        an = lambda c0, r_: cut(cyx(*c0, YV-w_/2, YV+w_/2, r_-h1), cyx(*c0, YV-2, YV+2, r_-h0))
        s1 = an(a, e)
        for t_ in tg: boo(s1, half((a[0],0,a[1]), (t_[0],0,t_[1])), I)
        we = half((b[0],0,b[1]), (tg[0][0],0,tg[0][1])); boo(we, half((b[0],0,b[1]), (tg[1][0],0,tg[1][1])), I)
        s2 = cut(an(b, EP), we); pr += [s1, s2]
        for n_ in N_:
            f_ = lambda c0, r_: (c0[0]+n_[0]*(r_-(h0+h1)/2), YV, c0[1]+n_[1]*(r_-(h0+h1)/2))
            pr.append(beam(f_(a,e), f_(b,EP), h0-h1, w_))
    q = uni(*pr); m_ = C.Matrix3D.create()
    dy = YI + (e-E0)*TN - YV                  # la joue interieure est fixe : la courroie se decale un peu
    m_.setToRotation(math.asin(dy/L_), vec((0,0,1)), pt((b[0],0,b[1])))
    p_ = pt((a[0],YV,a[1])); p_.transformBy(m_)
    if abs(p_.y-YV-dy) > .02: m_.setToRotation(-math.asin(dy/L_), vec((0,0,1)), pt((b[0],0,b[1])))
    T.transform(q, m_); return q
BOX = None
def manchon(p):
    d_ = dep(p); o_ = P3(237,210,0); g_ = lambda x: (o_[0]+d_[0]+x, 0, o_[2]+d_[1])
    q = pipe([g_(2.7), g_(5.6), lerp(P3(269,209,0), (P3(269,209,0)[0]+d_[0],0,P3(269,209,0)[2]+d_[1]), .6), P3(276,181,0), P3(286,179.3,0)], 2.1, 3.5)
    return cut(q, cyl(g_(2.0), g_(3.31), 1.82))
def billes(e, p):
    d_ = dep(p); r_ = 2.35 + 1.9*(e-E0)/(E1-E0)
    return [(CRX[0]+d_[0], CRX[1]+d_[1], r_*math.cos(k*math.pi/3+.3), r_*math.sin(k*math.pi/3+.3)) for k in range(6)]
YP = YI-2.95      # face interne du plateau a billes
def poser_billes(c_, e, p, rot=0):
    for b_ in list(c_.bRepBodies): b_.deleteMe()
    for k, (x_, z_, a_, b_) in enumerate(billes(e, p)):
        a2, b2 = a_*math.cos(rot)-b_*math.sin(rot), a_*math.sin(rot)+b_*math.cos(rot)
        put(c_, sph((x_+a2, YP+.44, z_+b2), .42), 'Bille variateur %d' % (k+1), 'chrome')
def poser(c_, corps, nom, mat):
    for b_ in list(c_.bRepBodies): b_.deleteMe()
    put(c_, corps, nom, mat)

def lanceur(p):
    """angle du lanceur et de sa biellette pour un angle p du parallelogramme"""
    d_ = dep(p); M_ = (RL[0]+d_[0], RL[1]+d_[1]); l_ = math.dist(LQ, RL); lo, hi = -.8, .3
    q_ = lambda a: (LP[0]+(LQ[0]-LP[0])*math.cos(a)-(LQ[1]-LP[1])*math.sin(a), LP[1]+(LQ[0]-LP[0])*math.sin(a)+(LQ[1]-LP[1])*math.cos(a))
    for _ in range(45):
        m_ = (lo+hi)/2
        if math.dist(q_(m_), M_) > l_: lo = m_
        else: hi = m_
    Q_ = q_(lo); g_ = math.atan2(Q_[1]-M_[1], Q_[0]-M_[0]) - math.atan2(LQ[1]-RL[1], LQ[0]-RL[0])
    return lo, g_
