import sys,time,pickle; sys.path[:0]=['/srv/sim/s','/srv/sim']
from cart import *; from lib import *; from search import *
from ps import LEN
C_={}
co=course('cave'); D=np.load('/srv/sim/gm.npz'); BAD=((D['t']>>30)&1)>0
def land(x,z): 
    i=int(round((x+4000)/20)); j=int(round((z+5000)/20)); return 0<=i<350 and 0<=j<400 and not BAD[j,i]
E=co.road(1,5,2); E=E[(E[:,3]>.33)&(E[:,3]<.68)]
E0=E
import glob,re
T_={a:sorted(float(re.search(r'_132_%d_(.*)\.pkl'%a,f).group(1)) for f in glob.glob('/mnt/project-files/snapsim/cache/pose_132_%d_*.pkl'%a)) for a in range(9)}
TW=[float(x) for x in sys.argv[5].split('-')] if len(sys.argv)>5 else None
PR=[float(x) for x in sys.argv[6].split('-')] if len(sys.argv)>6 else (.33,.68)
OK=np.nonzero((E[:,3]>PR[0])&(E[:,3]<PR[1]))[0]; OKS=set(OK.tolist())
def times(a): return [t for t in T_[a] if a!=7 or TW is None or TW[0]<=t<=TW[1]]
NN=2500; COOL=.25 if len(sys.argv)>4 and sys.argv[4]!='-' else 1.
def main(seed,secs,anims,mainan=(7,)):
    r=np.random.default_rng(sum(map(ord,str(seed)))); best=[]; t0=time.time()
    def geo(s): 
        P=[s['p%d'%k] for k in range(3)]
        for k in range(3):
            if not land(*P[k]): return False
            for j in range(k):
                if np.hypot(P[k][0]-P[j][0],P[k][1]-P[j][1])<119.7: return False
        return True
    def ev(s):
        e=E[s['e']]; eye=(float(e[0]),float(e[1]+s['b']-1.0),float(e[2]))
        M=[dict(id=132,anim=a,time=float(t),pose=14 if a==7 else 0,pos=(x,1000.,z),yaw=y) for (a,t),(x,z),y in zip(s['a'],[s['p0'],s['p1'],s['p2']],s['y'])]
        key=(tuple(s['a']),tuple(int(round(x/100)) for x in eye))
        if C_.get('k')!=key: C_['k']=key; C_['v']=compose('cave',1,M,eye)
        sc,m=C_['v']
        for k,x in enumerate(M): move(sc,m,k,x['pos'],x['yaw'])
        q=fast(sc,eye,at_of(eye,s['w'],s['t']),m); 
        v=q.total+sum(min(1,q.clr[i]/768)*q.clr[i]/max(1,q.tot[i])*9 for i in range(3)); 
        return v if q.focus==132 and q.idx==0 or 1 else 0
    def new():
        if len(sys.argv)>4 and sys.argv[4]!='-':
            o=pickle.load(open(sys.argv[4],'rb')); return dict(o[r.integers(min(len(o),12))][1])
        while 1:
            i=int(r.choice(OK)); e=E[i]; d=r.uniform(200,430); w=r.uniform(-1.4,.6); x,z=e[0]+np.sin(w)*d,e[2]+np.cos(w)*d; s=dict(e=int(i),b=r.uniform(0,80)-1,p0=(x,z),w=w,t=-.45,y=list(r.uniform(0,6.28,3)))
            for k in(1,2): a=w+r.uniform(-1.6,1.6); s['p%d'%k]=(x+np.sin(a)*122,z+np.cos(a)*122)
            s['a']=[(int(a),float(r.choice(times(a)))) for a in (r.choice(mainan),r.choice(anims),r.choice(anims))]
            if geo(s): return s
    while time.time()-t0<secs:
        c=max(((ev(s),i,s) for i,s in enumerate(new() for _ in range(3 if len(sys.argv)>4 and sys.argv[4]!='-' else 25))),key=lambda q:q[:2]); v,_,s=c; bv,bs=v,s; N=NN
        for it in range(N):
            f=(1-it/N)*COOL; n=dict(s,a=list(s['a']),y=list(s['y'])); g=.15+f
            c=r.random()
            if c<.25: n['w']+=r.normal()*.05*g; n['t']+=r.normal()*.05*g
            elif c<.45: k='p%d'%r.integers(3); n[k]=(n[k][0]+r.normal()*20*g,n[k][1]+r.normal()*20*g)
            elif c<.55: 
                dx,dz=r.normal(size=2)*20*g
                for k in('p0','p1','p2'): n[k]=(n[k][0]+dx,n[k][1]+dz)
            elif c<.7: k=r.integers(3); n['y'][k]+=r.normal()*.8*g
            elif c<.78: k=r.integers(3); a=n['a'][k][0] if r.random()<.6 else int(r.choice(mainan if k==0 else anims)); n['a'][k]=(a,float(r.choice(times(a))))
            else: n['e']=int(np.clip(n['e']+r.integers(-4,5),0,len(E)-1)); n['b']=float(np.clip(n['b']+r.normal()*12*g,-1,79))
            if n['e'] not in OKS or not geo(n): continue
            v2=ev(n)
            if v2>=v or r.random()<np.exp((v2-v)/(60*f+3)): v,s=v2,n
            if v>bv: bv,bs=v,s
        best.append((bv,bs)); 
    best.sort(key=lambda q:-q[0]); pickle.dump(best,open(f'/srv/sim/an_{seed}.p','wb')); 
    for v,s in best[:3]: print(round(v),s['a'],np.round(E[s['e']][3:],3),round(s['b']),[tuple(np.round(s['p%d'%k]).astype(int)) for k in range(3)],np.round(np.array(s['y'])%6.283,1),flush=True)
if __name__=='__main__': main(sys.argv[1],float(sys.argv[2]),[int(c) for c in sys.argv[3]])
