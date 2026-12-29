import os
from ms import *
# many variants of the single-slide ending per process; raw photos kept, scored later with the real scoring code
ST={'d':'Nd150','g':'Ng150','h':'Nh150','i':'Ni150'}
CB=[(120,23),(120,24),(121,23),(120,22),(119,23),(127,24),(128,28),(119,24),(121,24),(120,25)]; CB=CB[int(sys.argv[3])-1::3]
def ramp(n):
    if n<30: return [9,n-9] if n-9>=9 else [n]
    b=n//11; o=[9,10,b+0]; r=n-sum(o)-19; m=max(1,round(r/14)); q=[r//m+(1 if j<r%m else 0) for j in range(m)]; return [9,10]+q+[o[2],10,9]
def one(e,P):
    ap=4142; r=RL(e,ST[P['st']]); sp=Sp(r,ks=('C_Left','C_Right')); sp.n+=P['n0']; sp.gap=P['g0']; S=(5053+P.get('sx',0),20,-550+P.get('sz',0)); r.st()
    while not sp.step(bear(r,S),ap+210):
        if r.t()>4395: return None
    s=r.last; settle(r); tn(r); settle(r); b=r.fire(WB,tmin=s+P.get('d',46),tmax=s+P.get('d',46)+16,tol=.012,O=P.get('OB',(0,0,0)))
    settle(r); r.c('C_Left'); settle(r); spin(r,b+P['da']-P['la'],ks=('C_Right','C_Left'),gap=P['sg']); settle(r); r.am=Aim(lim=80,sl=16,K=320); a=r.fire(WA,tmin=b+P['da'],tmax=b+P['da']+14,tol=.012)
    r.st(); am=Aim(sl=10,lim=70); k=0; tp=b+207+P.get('tp',0)
    while r.t()<tp-P.get('nb',24):
        aa=ang(e); k+=1; x=y=0
        if k>10: x,y=am.go(wrap(P['Y']-aa[0]),P['Pi']-aa[1],True)
        r.st('Z',x,y)
    import random as R_; rg=R_.Random(int(sys.argv[3])); T1=time.time(); e.save('/srv/bz/w/N%s.State'%sys.argv[1]); lg=list(e.log); th=(r.t(),(s,b,a)); O2=[]
    print('nudge from',ang(e)[:2],r.t(),tp,flush=True)
    while len(O2)<len(CB):
        e.load('/srv/bz/w/N%s.State'%sys.argv[1]); e.c={}; e.log=list(lg); X_,Y_=CB[len(O2)%len(CB)]; xs=[0,0]+ramp(X_); ys=[0,0]+ramp(Y_); x=y=nx=ny=(X_,Y_); k=0
        while r.t()<tp: k+=1; r.st('Z',-(xs[k-1] if k<=len(xs) else 0),ys[k-1] if k<=len(ys) else 0)
        n=len(e.log); r.st('Z A'); r.st('Z A'); [r.st('Z') for _ in range(10)]; ph=e.rd(0x800B0598,0x3a0); i=photo_info(ph); print((X_,Y_),round(i['yaw'],5),round(i['pit'],5),flush=True); O2.append((ph,list(e.log),n,(x,y,nx,ny)))
        pickle.dump(O2,open('/srv/bz/j/ne%s.p'%sys.argv[1],'wb'))
    print(len(O2),'nudged',flush=True); os._exit(0)
if __name__=='__main__':
    v=sys.argv[1]; LS=[dict(st='d',g0=g,n0=n,da=da,la=la,sg=sg,sx=0,tp=tp,Y=Y,Pi=Pi,OB=(0,0,0)) for g,n,da,la,sg,tp,Y,Pi in eval(sys.argv[2])]; T0=time.time(); e=Biz('au'+v,secs=72); out=[]; d=0
    while time.time()-T0+d<60:
        t1=time.time(); P=LS.pop(0) if LS else None
        if P is None: break
        try: q=one(e,P)
        except AssertionError: break
        d=max(d,time.time()-t1)
        if q: i=photo_info(q[0]); out.append((P,)+q); print(v,round(i['yaw'],4),round(i['pit'],4),P['st'],[P[k] for k in('g0','n0','da','la','sg','sx','tp','OB')],q[2],[round(z,2) for z in q[4][-1][2:4]],[round(c) for c in i['E']],[(g[0],g[1],[round(c) for c in g[2]],round(g[3],2)) for g in i['g']],flush=True)
        pickle.dump(out,open('/srv/bz/j/ay%s.p'%v,'wb'))
    print(v,len(out),'took',round(d))
