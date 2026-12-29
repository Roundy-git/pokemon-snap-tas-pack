import sys,os; os.environ['RUN']='d'; sys.path[:0]=['/tmp/sy','/tmp/w/emu']; a_=sys.argv; sys.argv=['x','A','1','1','0']
from opt import *
import bsim2 as bs
rng=np.random.default_rng(int(a_[1]) if len(a_)>1 else 0)
off=np.array([74.5,425.7,296.7])-bs.eyeT(64)
def cd(p0,T): e=bs.eyeT(T+(p0-.027)/.00478); D,yw=Dof(p0,0); c=D+[0,95,0]-e; return e,D,yw,math.atan2(c[0],c[2]),math.asin(c[1]/np.linalg.norm(c))
KY=KP=0
def shot(p0,Tb,gap,yo,po,ph,dbg=0):
    e,D,yw,cy,cp=cd(p0,Tb); ya=cy+yo; el=.405+1.25*po; q=e.copy(); v=50*np.array([math.cos(el)*math.sin(ya),math.sin(el),math.cos(el)*math.cos(ya)])+(bs.eyeT(Tb)-bs.eyeT(Tb-3))/3; s=np.array([D[0],D[1]+bs.CO,D[2]]); hit=None
    for t in range(1,40):
        w=v*.5
        if np.linalg.norm(q+w*.5-s)<bs.R+4: hit=Tb+t; break
        q=q+w; v=v-[0,.6,0]
    P=Tb+gap; T=int(2*math.floor((P-ph)/2)+ph); dT=(T-hit) if hit else 99; dep=4.95*(dT if dT<=7 else 14-dT) if 0<dT<14 else 0
    e2=cd(p0,T)[0]; k=T-129
    return [*e2,ya+.046+.0021*(gap-21),.364+po,k,yw],D-[0,dep,0],hit,dep,k
def batch(N,sa,st,sg,sf,u=.12,p=0,Tm=144.5,gm=21.,bias=0):
    Q=[];DD=[];H=0
    for _ in range(N):
        ph=rng.uniform(0,2); q,D,h,dep,k=shot(.027+rng.normal(0,sf),int(round(Tm+rng.normal(0,st))),int(round(gm+rng.normal(0,sg))),u+rng.normal(0,sa),p+rng.normal(0,sa),int(ph)); H+=h is not None
        if q[5]<0 or q[5]>171: q[5]=0
        q[5]=int(q[5]); Q.append(q);DD.append(D)
    o=evn(np.array(Q),np.array(DD)); s,_t=score(o); return s,H/N
def rep(n,s,H): print(n,'hit %.2f'%H,' '.join('%d+:%.1f%%'%(c,100*np.mean(s>=c)) for c in (4400,4440,4460,4480,4500,4520)),'max',s.max(),flush=True)
if __name__=='__main__':
    q,D,h,dep,k=shot(.027,144,21,.116,0,0); print('calib',np.round(q,3).tolist(),D.round(1),h,dep,k)
    for u in (.08,.1,.12,.14):
        for g in (20,21,22,23): rep((u,g),*batch(700,.003,.6,.5,.002,u=u,gm=g))
