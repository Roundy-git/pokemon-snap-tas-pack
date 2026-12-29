import sys; A=sys.argv; sys.argv=['x','0','0','1378','1394']
from en5 import *
IX={k:{ST[k][i][0]:i for i in TOP[k]} for k in TOP}
def one(a):
    seed,secs=a; g=np.random.default_rng(seed); H={}; t0=time.time(); starts=[([1387,1213,735],[.4073,-1.3759,-.0111]),([1385,1215,734],[.394,-1.308,-.018])]
    near=lambda k,t:min(IX[k],key=lambda u:abs(u-t)); mem={}
    def f(tr,c):
        tr=tuple(tr)
        if tr not in mem or abs(mem[tr][0]-c[0])>.003: mem[tr]=(c[0],compose('cave',4,[ST[k][IX[k][t]][1] for k,t in zip('s56',tr)],eye(c[0],0)))
        s,mt=mem[tr][1]; e=eye(c[0],0); q=fast(s,e,at_of(e,c[1],c[2]),mt)
        if q.idx!=0 or not q.framed: return -1,0,None
        return .6*q.total+.4*(2*val(q.clr[0],q.tot[0])+val(q.clr[1],q.tot[1])+val(q.clr[2],q.tot[2])+5200),q.total,tuple(q.clr[:3])
    while time.time()-t0<secs:
        b,c=starts[seed%2]; tr=[near(k,t+int(g.integers(-4,5))) for k,t in zip('s56',b)]; v=np.array(c)+g.normal(size=3)*np.array([.003,.008,.008]); cur=f(tr,v); mem.clear()
        for i in range(500):
            tt=8*(1-i/500)**1.5+.3; t2=list(tr); w=v.copy()
            if g.random()<.12: h=int(g.integers(3)); t2[h]=near('s56'[h],t2[h]+int(g.choice([-2,-1,1,2])))
            else: w=v+g.normal(size=3)*np.array([.004,.012,.012])*g.choice([.05,.2,.6])*(g.random(3)<.6)
            d=f(t2,w)
            if d[1]>=6580: z=H.setdefault(tuple(t2),[0,None]); z[0]+=1; z[1]=(d[1],d[2],w.round(5).tolist())
            if d[0]>cur[0] or g.random()<np.exp((d[0]-cur[0])/tt): tr,v,cur=t2,w,d
    return H
if __name__=='__main__':
    s0=int(A[2])
    with Pool(4) as p: X=p.map(one,[(s0+i,float(A[1])) for i in range(4)])
    D={}
    for H in X:
        for k,z in H.items(): D.setdefault(k,[0,None]); D[k][0]+=z[0]; D[k][1]=z[1]
    for k,z in sorted(D.items(),key=lambda u:-u[1][0])[:25]: print(k,z)
    pickle.dump(D,open('/srv/jp/en6_%d.p'%s0,'wb'))
