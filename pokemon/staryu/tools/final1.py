import os,sys; os.environ['STSO']='/srv/st/st2.so'
from cs import *
import A, multiprocessing as mp
from A import gnd
CYT=pickle.load(open('/srv/st/cyt.p','rb'))
X.psrch.argtypes=[ct.POINTER(CC)]+[ct.c_float]*4+[ct.c_int,ct.c_long,ct.c_int,ct.c_int,ct.c_int,ct.c_double,ct.c_double]+[ct.c_int]*5+[ct.POINTER(ct.c_int)]
X.hitj.argtypes=[ct.POINTER(CC),ct.c_int]
SPOTS={b_:A.spots(b_) for b_ in (4,5)}
def getspot(b_,m,j): return min((s for s in SPOTS[b_] if s[1]==j),key=lambda s:abs(s[0]-m))
def load(D): c=CC(); ct.memmove(ct.byref(c),D['c'],len(D['c'])); return c
X.psrch2.argtypes=[ct.POINTER(CC)]+[ct.c_float]*4+[ct.c_int,ct.c_long,ct.c_int,ct.c_int,ct.c_int,ct.c_double,ct.c_double]+[ct.c_int]*5+[ct.POINTER(ct.c_int)]; X.setpw.argtypes=[ct.c_double]
def ps(a):
    D,sp,b_,n0,n1,seed,it,iv=a; o=(ct.c_int*5000)(); X.setpw(PW); s1=int((.35+.1*(seed%4))*n1); n=X.psrch2(ct.byref(load(D)),D['sm'],D['sm'],D['sR'],D['lat'],seed,it//40,b_,sp[1],sp[2],sp[0],2e-5,n0,n1,s1,40,500,o)
    return [(o[10*i],[(o[10*i+2+2*q],o[10*i+3+2*q]) for q in range(o[10*i+1]) if o[10*i+3+2*q]>o[10*i+2+2*q]]) for i in range(n)]
PW=1.6
RATE={1:.0685,2:.03845,3:.0667}
def stars(D,n,iv,sp,b_):
    """simulate the stars along one dash schedule; returns eye at the glitch step and star list"""
    RATE.update({k:D['rate'][k] for k in (1,2)} if len(D['stars'])==3 and D['rate'][1]>.03 else {})
    c=load(D); s=D['sm']; pd=s; phi=D['phi']; lat=D['lat']; S={}
    for k,q in D['stars'].items():
        r=math.hypot(q['x']-D['eye'][0],q['z']-D['eye'][2]); g=gnd(q['x'],q['z'])[1]
        md='orb' if abs(r-500)<1 and abs((math.atan2(q['x']-D['eye'][0],q['z']-D['eye'][2])-phi-(k-1)*math.pi/9+math.pi)%(2*math.pi)-math.pi)<.03 else 'wait' if abs(r-500)<1 else 'app'
        S[k]=[md,q['x'],q['z'],q['yaw'],q['at'],q['y']-g,int(q['anim']!=0x8013dd40),math.atan2(q['x']-D['eye'][0],q['z']-D['eye'][2])]
    j=sp[1]; jl=lat if j else 1-lat; dv=(sp[3]-sp[4])*jl
    for i in range(n):
        X.cstep(ct.byref(c),s,lat); s=pd; pd=D['sR'] if any(a<=i<b for a,b in iv) else D['sm']; phi-=math.radians(4)
        e=rail(c.blk,c.m,lat); 
        if i==n-1: e=e+dv
        for k,q in S.items():
            q[4]=q[4]+.7; tgt=100 if q[0]!='orb' else -50
            if q[0]=='app':
                dx,dz=e[0]-q[1],e[2]-q[2]; d=math.hypot(dx,dz); q[1]+=19.8*dx/d; q[2]+=19.8*dz/d; q[3]=math.atan2(e[0]-q[1],e[2]-q[2])
                if d-19.8<500 and i<n-1: q[0]='wait'; q[7]=math.atan2(q[1]-e[0],q[2]-e[2])
            else:
                q[3]+=RATE[k]
                if q[0]=='orb': az=phi+(k-1)*math.pi/9
                else:
                    az=q[7]; v=(phi-az)%(2*math.pi)-2*math.pi
                    if k!=1: v=(phi-az)%(2*math.pi)-2*math.pi
                    if -math.pi/36<v<0: q[0]='orb'
                q[1]=e[0]+500*math.sin(az); q[2]=e[2]+500*math.cos(az)
            df=q[5]-tgt; q[5]=tgt if abs(df)<20 else q[5]-math.copysign(20,df)
    E=(e[0],e[1]+100,e[2]); out=[]
    for k in (1,2,3):
        q=S[k]; g=gnd(q[1],q[2])[1]; out.append((q[1],g+q[5],q[2],q[3],q[6] if q[4]<93 else 0,q[4]%93,q[0],math.hypot(q[1]-E[0],q[2]-E[2])))
    return E,out,phi%(2*math.pi)
def best(E,mons,nit=260,rng=None,main=None):
    rng=rng or np.random.default_rng(1); b=(-1,); ms=[m[:6] for m in mons]
    for m in ([main] if main is not None else range(len(ms))):
        q=ms[m]; dx,dy,dz=q[0]-E[0],q[1]-E[1],q[2]-E[2]; h=math.hypot(dx,dz)
        for oy in (60,130,200):
          for oz in (-.08,.08):
            v=[math.atan2(dx,dz)+oz,min(.77,math.atan2(dy+oy,h))]; r=A.score(E,v[0],v[1],ms); cs=r[0]; sg=.12
            if cs>b[0]: b=(cs,v[0],v[1],r)
            for k in range(nit//3):
                w=[v[0]+rng.normal()*sg,v[1]+rng.normal()*sg*.7]; sg*=.96
                if w[1]>.785: continue
                r=A.score(E,w[0],w[1],ms); T=30*(1-3*k/nit)
                if r[0]>=cs-T*rng.random():
                    cs=r[0]; v=w
                    if cs>b[0]: b=(cs,v[0],v[1],r)
    return b
def ev1(a):
    D,b_,sp,n,iv=a; E,st_,phi=stars(D,n,iv,sp,b_); r=best(E,st_,120); return r[0],b_,sp[0],sp[1],n,iv,phi,r[1],r[2],r[3][1],r[3][2][:,3].tolist(),[(x[6],round(x[7]),round(x[3]%6.283,2),x[4],round(x[5],1)) for x in st_],E,st_
if __name__=='__main__':
    tag=sys.argv[1]; D=pickle.load(open('D_%s.p'%tag,'rb')); W_=[(5,.0814,0,60,125),(5,.0616,0,50,110),(4,.9993,1,15,50),(5,.1229,0,70,140),(5,.1605,0,80,160)]
    if len(sys.argv)>2: W_=[W_[int(x)] for x in sys.argv[2].split(',')]
    it=int(sys.argv[3]) if len(sys.argv)>3 else 1500000
    with mp.Pool(4) as p:
        R=[]
        for b_,m,j,n0,n1 in W_:
            sp=getspot(b_,m,j); H=sum(p.map(ps,[(D,sp,b_,n0,n1,s+1,it,2+s%2) for s in range(8)],1),[]); H=list({(n,tuple(map(tuple,iv))):0 for n,iv in H}); 
            r=p.map(ev1,[(D,b_,sp,n,iv) for n,iv in H],4); r.sort(key=lambda x:-x[0]); print(tag,b_,m,'hits',len(H),'n',sorted({h[0] for h in H})[:1],sorted({h[0] for h in H})[-1:],flush=True); R+=r
            for x in r[:4]: print('  %.0f n%d %s phi%.2f view %.2f %.2f main%d clr%s'%(x[0],x[4],x[5],x[6],x[7]%6.283,x[8],x[9]+1,x[10]),x[11])
    R.sort(key=lambda x:-x[0]); pickle.dump(R[:300],open('F_%s.p'%tag,'wb'))
