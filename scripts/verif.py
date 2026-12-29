B=[(o.component.name,b) for o in root.occurrences for b in o.component.bRepBodies]
print(len(B),'corps, invalides:',[b.name for c,b in B if not b.isValid or not b.isSolid])
res=[]; err=0
for i,(ca,a) in enumerate(B):
    for cb,b in B[i+1:]:
        if ca==cb or not a.boundingBox.intersects(b.boundingBox): continue
        t=T.copy(a)
        try: ok=T.booleanOperation(t,T.copy(b),I)
        except Exception as e: err+=1; continue
        if ok and t.faces.count and t.volume>0.05: res.append((round(t.volume,2),ca+'/'+a.name,cb+'/'+b.name))
print('paires non testees', err)
for x in sorted(res,reverse=True): print(x)
