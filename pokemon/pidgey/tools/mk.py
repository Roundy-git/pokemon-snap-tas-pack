import pickle
objs,L=pickle.load(open('/tmp/w/tr1.p','rb')); names={}
H={0x802ccfc0:0,0x802ccfd4:1,0x802ccfe8:2,0x802ccffc:3}
T={}
for n,t,mt,cp,E,P in L:
    for p in P:
        if p['P'] is None: continue
        z0={0:1}; T.setdefault(p['obj'],[]).append((n,p['P'],p['Y'],p['t'],H.get(p['hdr'],-1),p['flags']&1,E[2],p['dist'],p['path']))
out={}
for o,r in T.items():
    i=next(k for k,x in enumerate(r) if x[4]==0); r=r[i:]; t0=r[0][0]
    print(hex(o),'trig tick',t0,'eyez',r[0][6],'dist',r[0][7],'first pos',r[0][1])
    seg=None
    for x in r:
        if x[4]!=seg: seg=x[4]; print('  +%d anim%d'%(x[0]-t0,seg),[round(q,1) for q in x[1]],round(x[2],3),round(x[3],2))
    print('  last +%d'%(r[-1][0]-t0),[round(q) for q in r[-1][1]])
    out[o]=[(x[0]-t0,)+x[1:5] for x in r]
names=dict(zip(['a','c','e'],sorted(out)))
pickle.dump({k:out[o] for k,o in names.items()},open('/tmp/w/tr.p','wb')); print({k:hex(v) for k,v in names.items()})
print([ (l[1],l[2],l[3],[round(q,1) for q in l[4]]) for l in L[::200]])
