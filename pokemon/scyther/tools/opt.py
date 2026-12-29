import sys
W=sys.argv[1]; seed=int(sys.argv[2]); SEC=float(sys.argv[3]); dips=[float(x) for x in sys.argv[4].split(',')]; sys.argv=['x']
from sy import *; import time
from geom import LP,RR
FL.setsc.argtypes=[ct.c_double]; FL.setsc(1.004); FL.setk(.4)
if W=='A': T,C=T4,C4; lp=LP[0].copy(); rb=RR[.5][RR[.5][:,0]<1]; box=(-1500,1600,-1500,1500); BB=B; mr=(.5,.95)
else:
    T,C=pickle.load(open('/tmp/w/terrB.p','rb')); lp=LP[1]+[0,-2000,0,2000,0]; R=pickle.load(open('/tmp/sy/railb0.p','rb')); rb=np.array([(c,*m) for b,c,l,m,o in R if b==0x800f5ab0]); box=(-300,2600,-700,2600); BB=B[:1]+bytes([4])+B[2:]; mr=(.5,.99)
C=np.array(C)
lo=T.min(1);hi=T.max(1); n=(hi[:,0]>box[0])&(lo[:,0]<box[1])&(hi[:,2]>box[2])&(lo[:,2]<box[3])&(lo[:,1]<1030); setter(T[n],C[n])
def eye(m): return np.array([np.interp(m,rb[:,0],rb[:,i]) for i in(1,2,3)])
lp=lp[np.argsort(lp[:,0])]; YU=np.unwrap(lp[:,4])
RISE=151.8
def Dof(p,dip): p=p%1; return np.array([np.interp(p,lp[:,0],lp[:,i]) for i in(1,2,3)])+[0,RISE-dip,0], np.interp(p,lp[:,0],YU)
def full(q): # m,p,dip,k,ox,oy
    d,y=Dof(q[1],q[2]); e=eye(q[0]); c=d+[0,95,0]-e; L=np.linalg.norm(c); return [*e,math.atan2(c[0],c[2])+q[4],math.asin(c[1]/L)+q[5],int(q[3]),y%(2*math.pi)],d
def ev(X):
    a=[full(q) for q in X]; o=evn(np.array([x[0] for x in a]),np.array([x[1] for x in a])); s,t=score(o); cl=o[:,3]; v=np.minimum(1,cl/np.maximum(t,1)); f=np.where((o[:,4]>0)&(v>=.6),1,0)*3000+1000*v*(.2+.8*np.minimum(cl,768)/768); return s,f,o,t
if __name__=='__main__':
    rng=np.random.default_rng(seed); T0=time.time(); H=[]; n=0
    while time.time()-T0<SEC:
        N=400; X=np.stack([rng.uniform(*mr,N),rng.uniform(0,1,N),rng.choice(dips,N),rng.integers(0,172,N),rng.normal(0,.07,N),rng.normal(0,.07,N)],1); s,f,o,t=ev(X); sg=np.array([.02,.04,0,8,.03,.03]); 
        for it in range(22):
            i=np.argsort(-f)[:25]; X=X[i];s=s[i];f=f[i]; Y=X[rng.integers(0,25 if it<8 else 8,100)]+rng.normal(0,1,(100,6))*sg; Y[:,0]=Y[:,0].clip(*mr); Y[:,3]=Y[:,3].round().clip(0,171); a,b,_,_=ev(Y); X=np.vstack([X,Y]);s=np.r_[s,a];f=np.r_[f,b]; sg=sg*.86; sg[3]=max(sg[3],.8)
        i=np.argmax(f); H.append((int(s[i]),float(f[i]),X[i].round(4).tolist()))
    H.sort(reverse=True); pickle.dump(H,open('/tmp/w/opt_%s_%d.p'%(W,seed),'wb')); print(W,dips,len(H),[(h[0],round(h[1]),h[2]) for h in H[:5]],flush=True)
