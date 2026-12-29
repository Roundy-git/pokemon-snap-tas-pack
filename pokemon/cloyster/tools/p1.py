from T import *
import numpy as np,struct,math,pickle,sys
sys.path[:0]=['/tmp/w/emu']; import oracle
def rec_view(P):
    f=struct.unpack('>6f',P[8:32]); E=np.array(f[:3]); d=np.array(f[3:])-E; d/=np.linalg.norm(d); return E,math.atan2(d[0],d[2]),math.asin(d[1])
def reaim(P,y,p):
    E,_,_=rec_view(P); d=20*np.array([math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y)]); return oracle.setf(P,8,*E,*(E+d))
CAP=60; K23=116
def recs(P): return [(struct.unpack('>I',P[0x20+24*i:0x24+24*i])[0]>>13&63,)+tuple(round(v,1) for v in struct.unpack('>5f',P[0x24+24*i:0x38+24*i])) for i in range(4)]
def shoot(g,N,n,ty,tp,zi,P,y1,p1,ST=4,btn='A',png=None,zc=64):
    g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); px=py=0; i=0; hit=None; zk=0
    while i<P:
        k3=g.T-g.ev[3][0]; E,y,p=aim(g.e)
        if i==n: AT=(round(y,3),round(p,3)); g.step('R '+btn)
        elif ST<=i<n: px,py=drive(px,py,wr(ty-y),tp-p,cap=CAP); g.step('R',px,py)
        elif i<zi and i>n: 
            if i==n+1: px=py=0
            px,py=drive(px,py,wr(y1-y),p1-p); g.step('R',px,py)
        elif i>=zi:
            _,y,p=view(g.e)
            if zk==0: px=py=0
            if zk<9: g.step('Z R')
            else:
                ex=-wr(y1-y)/.0003125; ey=(p1-p)/.0001875; x=max(-zc,min(zc,ex*.35)); v=max(-zc,min(zc,ey*.35)); x=max(px-9,min(px+9,x)); v=max(py-9,min(py+9,v)); px,py=x,v
                g.step('Z R',int(x) if abs(x)>=7 else (int(math.copysign(7,ex)) if abs(ex)>5 else 0),int(v) if abs(v)>=7 else (int(math.copysign(7,ey)) if abs(ey)>5 else 0))
            zk+=1
        else: g.step('R')
        i+=1
        for k in (2,):
            m=mon(g,k); d=wr(m['yaw']-(g.T-g.ev[k][0])*math.pi/60)
            if i>n and hit is None and abs(d)>.25: hit=(k,g.T-g.ev[3][0])
    _,y,p=view(g.e); q=g.q(); T0=g.T; g.step('Z A R'); g.step('Z A R')
    for _ in range(6): g.step('Z R')
    b=bytes(g.e.rd(0x800B0598,0x3a0))
    if png: g.e.shot(png)
    return dict(at=AT,b=b,k3=T0-g.ev[3][0],T=T0,hit=hit,q=q,view=(y,p),inp=list(g.inp))
def show(J,r):
    b=r['b']; m=min(range(3),key=lambda i:(lambda d:min(d,59-d))(abs(oracle.getpk(b,i)[0]-(.8*(r['k3']-1+K23)%59)))); L=[b[0x20+24*i:0x38+24*i] for i in range(3)]; r['b']=b[:0x20]+L[m]+b''.join(L[i] for i in range(3) if i!=m)+b[0x68:]; O=oracle.prun([r['b']],n=1)[0]; print(J,'k3',r['k3'],'aim@throw',r.get('at'),'T',r['T'],'hit',r['hit'],'q%.4f'%r['q'][0],'view',np.round(rec_view(r['b'])[1:],4),'SCORE',O['score'],O['same'],O['clr'][:3],recs(r['b'])[:3],flush=True); return O
if __name__=='__main__':
    w=int(sys.argv[1]); N=sys.argv[2]; g=G('w%d'%w,112)
    for j,J in enumerate(eval(sys.argv[3])):
        if j%3!=w: continue
        TG=sys.argv[4] if len(sys.argv)>4 else 'p'
        r=shoot(g,N,*J,png='shots/%s%d.png'%(TG,j)); O=show(J,r); pickle.dump((N,J,r,O),open('shots/%s%d.p'%(TG,j),'wb'))
    g.e.close()
