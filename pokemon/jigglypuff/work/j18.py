# d5 fixed to its real photo states; which singer / d6 states open 6580
import sys; A17=list(sys.argv); sys.argv=['x','rec_b4.p','b4','0']
from j12 import *
import math
D=pickle.load(open('st/odd.p','rb')); D={round(k[0]):v for k,v in D.items()}; L=pickle.load(open('/srv/jp/long.p','rb'))
def monr(x): return dict(id=39,anim=x[0],spec=x[1],pose=x[2],time=x[3],pos=tuple(x[4:7]),yaw=x[7])
SS={r[0]:monr((5,12,26,round(r[5]*2)/2,*r[1:5])) for r in L['s'] if 1384<=r[0]<=1391}
S6={r[0]:monr((3,0,24,round(r[5]*2)/2,*r[1:5])) for r in L['6'] if 730<=r[0]<=737}
S5={k:monr(D[k][2][1]) for k in (52,53,54)}
def run(a):
    sd,secs=a; g=np.random.default_rng(sd); H={}; BB={}; t0=time.time(); T=4982; ks,k6,k5=sorted(SS),sorted(S6),sorted(S5)
    while time.time()-t0<secs:
        tr=[ks[g.integers(len(ks))],k5[(1 if g.random()<.6 else int(g.integers(3)))],k6[g.integers(len(k6))]]; mem={}
        def f(tr,v):
            tr=tuple(tr)
            if tr not in mem or abs(mem[tr][0]-v[0])>.003: mem[tr]=(v[0],compose('cave',4,[SS[tr[0]],S5[tr[1]],S6[tr[2]]],eyeT(v[0],T)))
            s,mt=mem[tr][1]; e=eyeT(v[0],T); r=fast(s,e,at_of(e,v[1],v[2]),mt)
            if r.idx!=0 or not r.framed: return (-1,0,None)
            return (.6*r.total+.4*(5200+2*val(r.clr[0],r.tot[0])+val(r.clr[1],r.tot[1])+val(r.clr[2],r.tot[2])),r.total,tuple(r.clr[:3]))
        v=np.array([g.uniform(.38,.415),0,g.uniform(-.03,.01)]); v[1]=-1.304+(v[0]-.388)*-4.5+g.normal()*.02; c=f(tr,v)
        for i in range(700):
            tt=12*(1-i/700)**1.5+.3; t2=list(tr); w=v.copy()
            if g.random()<.15:
                if g.random()<.5: j=ks.index(t2[0])+int(g.choice([-2,-1,1,2])); t2[0]=ks[min(max(j,0),len(ks)-1)]
                else: j=k6.index(t2[2])+int(g.choice([-2,-1,1,2])); t2[2]=k6[min(max(j,0),len(k6)-1)]
            else: w=v+g.normal(size=3)*np.array([.004,.012,.012])*g.choice([.05,.2,.6])*(g.random(3)<.6); w[0]=np.clip(w[0],.375,.425)
            d=f(t2,w); q=tuple(t2)
            if d[1]>=6580: z=H.setdefault(q,[0,None]); z[0]+=1; z[1]=(d[1],d[2],w.round(5).tolist())
            if d[0]>BB.get(q[1],(0,))[0]: BB[q[1]]=(*d,q,w.round(5).tolist())
            if d[0]>c[0] or g.random()<np.exp((d[0]-c[0])/tt): tr,v,c=t2,w,d
    return H,BB
if __name__=='__main__':
    with Pool(4) as P: X=P.map(run,[(int(A17[2])+i,float(A17[1])) for i in range(4)])
    H={}
    for h,b in X:
        for k,z in h.items(): H.setdefault(k,[0,None]); H[k][0]+=z[0]; H[k][1]=z[1]
    for k,z in sorted(H.items(),key=lambda u:-u[1][0])[:20]: print(k,SS[k[0]]['time'],S6[k[2]]['time'],z)
    for k in S5: print(k,S5[k]['time'],max((b[k] for h,b in X if k in b),key=lambda q:q[0]))
    pickle.dump(H,open('st/j17_%s.p'%A17[2],'wb'))
