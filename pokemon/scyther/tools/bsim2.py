import math,numpy as np,pickle
import os
FL0,L=pickle.load(open('/tmp/sy/s1%s.p'%os.environ.get('RUN','d'),'rb')); TT=np.array([l[0] for l in L]); EE=np.array([l[2][:3] for l in L]); u=np.unique(TT,return_index=True)[1]; TT=TT[u];EE=EE[u]
o=TT<330; TT=TT[o];EE=EE[o]
def eyeT(t): return np.array([np.interp(t,TT,EE[:,i]) for i in range(3)])
X0,YH,Z0=L[0][3]; R=56.7; CO=66.7
class Scy:
    def __init__(s): s.y=YH; s.d=0; s.f=None
    def step(s,T): # movement of path + aux
        if s.d<148: s.y+=3.3; s.d+=3.3
        if s.f is not None:
            m,a=s.f
            if m==0:
                a+=4.95; s.y-=4.95
                if a>=30: 
                    s.y+=4.95; s.f=(1,4.95)
                else: s.f=(0,a)
            else:
                a+=4.95; s.y+=4.95; s.f=None if a>=30 else (1,a)
    def hit(s): s.f=(0,0.)
def sim(throws,Tend=200):
    """throws: list (T,yaw,elev,kind) kind 'b' pester 'a' apple. returns y(T), hits"""
    s=Scy(); it=[]; ys={}; hits=[]; cy=s.y+CO
    for T in range(0,Tend+1):
        for t,yw,el,k in throws:
            if t==T:
                e=eyeT(T); pv=e-eyeT(T-1); d=np.array([math.cos(el)*math.sin(yw),math.sin(el),math.cos(el)*math.cos(yw)]); it.append(dict(p=e.copy(),v=50*d+pv,k=k))
        s.step(T); ys[T]=s.y; c=np.array([X0,cy,Z0]); cy=s.y+CO
        for i in it[:]:
            v=i['v']*.5; sp=np.linalg.norm(v); vh=v/sp; w=c-i['p']; f2=vh@w; D2=w@w
            if f2>0 and D2-f2*f2<=R*R:
                f22=f2-math.sqrt(R*R-(D2-f2*f2))
                if f22<sp:
                    hits.append((T,i['k'],round(float(s.y),1))); s.hit()
                    if i['k']=='b': it.remove(i); continue
                    q=i['p']+f22*vh; n=(q-c)/np.linalg.norm(q-c); r=vh-2*(vh@n)*n; nv=r*sp*.5; nv[1]-=.6
                    if np.linalg.norm(nv)<10: nv=n*10
                    i['v']=nv; i['p']=q+nv*.5; continue
            i['v']=i['v']-[0,.6,0]; i['p']=i['p']+i['v']*.5
            if i['p'][1]<300: it.remove(i)
    return ys,hits
def aim(T,tgt,flat=True):
    e=eyeT(T); pv=e-eyeT(T-1); d0=np.array(tgt)-e; n=20.; a=.3
    for _ in range(25):
        d=d0-pv*.5*n; h=math.hypot(d[0],d[2]); a=math.atan2(d[1]+.15*n*(n+1),h); n=h/(25*math.cos(a))
    return math.atan2(d[0],d[2]),a,n
if __name__=='__main__':
    for T1 in (60,80,95):
        for up in range(-20,64,6):
            y,a,n=aim(T1,[X0,YH+148.5+CO+up,Z0]); ys,h=sim([(T1,y,a,'a')],330); print(T1,up,round(math.degrees(a)),round(n),h)
