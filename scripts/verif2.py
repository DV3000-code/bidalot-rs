import time
t0 = time.time()
def etat(e, tout):
    p, R = poses(e); L = []
    bb = getcomp('Boîte à air').bRepBodies[0]
    for o in root.occurrences:
        n = o.component.name
        if n == 'Courroie': L.append((n, 'Courroie', courroie(e, p))); continue
        if n == 'Manchon': L.append((n, 'Manchon', cut(manchon(p), cp(bb)))); continue
        if n == 'Billes':
            for q in billes(e, p): L.append((n, 'Bille', sph((q[0]+q[2], YP+.44, q[1]+q[3]), .42)))
            continue
        for b in o.component.bRepBodies:
            q = T.copy(b)
            if n in R: T.transform(q, R[n])
            L.append((n, b.name, q))
    mob = set(R) | {'Courroie','Manchon','Billes'}; res = []; err = 0
    for i, (ca, na, a) in enumerate(L):
        for cb, nb, b in L[i+1:]:
            if ca == cb or not (tout or ca in mob or cb in mob) or (ca in AVEC_MOTEUR and cb in AVEC_MOTEUR and not tout): continue
            if not a.boundingBox.intersects(b.boundingBox): continue
            t = T.copy(a)
            try: ok = T.booleanOperation(t, T.copy(b), I)
            except Exception: err += 1; continue
            if ok and t.faces.count and t.volume > .03: res.append((round(t.volume,2), ca+'/'+na, cb+'/'+nb))
    print('e', e, 'angle', round(math.degrees(p),2), 'recul/vertical', [round(v,2) for v in dep(p)], 'erreurs', err)
    for x in sorted(res, reverse=True): print('  ', x)
