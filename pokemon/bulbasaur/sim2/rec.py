from ds import *
n,tag=sys.argv[1:3]; I,_,_=pickle_load(tag); g=G('rc'+tag,58); g.load(n); k=len(g.inp); T={}
for b,x,y in I[k:]:
    g.e.step(b,x,y)
    for m in g.mons():
        if m['id'] not in(1,132): continue
        a=AK.get(m['an']); b_=g.e.w(0x80366BAC); 
        dx=m['cx'][0]-m['loc'][0]; dy=m['cx'][1]-m['loc'][1]; dz=m['cx'][2]-m['loc'][2]; s,c=math.sin(m['yaw']),math.cos(m['yaw'])
        T.setdefault((a,round(m['at'],2)),[]).append((round(dx*c-dz*s,2),round(dy,2),round(dx*s+dz*c,2)))
pickle.dump(T,open('coll_%s.p'%tag,'wb')); g.e.close()
for a in sorted({k[0] for k in T if k[0] is not None}):
    print(a,[(k[1],max(set(v),key=v.count),len(set(v))) for k,v in sorted((k,v) for k,v in T.items() if k[0]==a)][::6])
