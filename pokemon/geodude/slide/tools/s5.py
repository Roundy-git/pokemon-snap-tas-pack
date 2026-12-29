from s2 import *
# best aim for each logged moment of a real run: fast scorer on exact eye via a custom eye grid
f=sys.argv[1]; C=pickle.load(open(f,'rb'))
def best(E,sa,sb,n=700,seed=1):
    g=np.tile(np.array(E,'f8'),(5,EGA.shape[1],1)).copy(); keep.append(g); L.sete3(g.ctypes.data_as(dp),5,EGA.shape[1],.835,.0025)
    for i,s in((0,sa),(1,sb)): setst(i,[s])
    r=np.random.default_rng(seed); y0=math.atan2(sb[2]-E[0],sb[4]-E[2]); y1=math.atan2(sa[2]-E[0],sa[4]-E[2]); d=math.hypot(sb[2]-E[0],sb[4]-E[2]); p0=math.atan2(sb[3]+45-E[1],d); b=(-1e9,)
    for k in range(n):
        if k<n//2 or b[0]<0: q=[.9,.5,0,y0+(y1-y0)*r.uniform(-.2,.9),p0+r.uniform(-.08,.1)]
        else: s_=10**-r.uniform(0,1.6); q=[.9,.5,0,b[2][3]+.05*s_*r.normal(),b[2][4]+.05*s_*r.normal()]
        v=score(1,q,[0,0])
        if v[0]>b[0]: b=(v[0],v[1],q,v[2])
    return b
if __name__=='__main__':
    seen=set()
    for c in C[-32:]:
        if c[0] in seen: continue
        seen.add(c[0]); an=lambda pose,moving:0
        yb=c[2]; dy=abs(yb-4.4596)>.02; sb=(5 if dy else 4,c[3],*c[1],yb,0); sa=(4,c[6],*c[4],c[5],0)
        b=best(c[9][2],sa,sb); print(c[0],round(yb,2),round(c[8][1],3),'best',int(b[1]) if b[0]>0 else b[:2],[round(x,3) for x in b[2][3:]] if b[0]>-1e8 else '',[int(x) for x in b[3][:,3]] if b[0]>-1e8 else '')
