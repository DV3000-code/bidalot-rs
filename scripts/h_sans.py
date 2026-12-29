import time
def lot_sans(a, b):
    t0 = time.time(); V = [q for q in OC_['Joue mobile'].component.bRepBodies]+[q for q in OC_['Variateur tournant'].component.bRepBodies if q.name.startswith('Plateau')]
    for q in V: q.isLightBulbOn = False
    pose(a); image(a, 'sans/f%04d.png')
    for f in range(a, b): pose(f); image(f, 'sans/f%04d.png')
    for q in V: q.isLightBulbOn = True
    print(a, b, round(time.time()-t0), 's')
