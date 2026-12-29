import sys,os;B_=sys.argv; os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
import fol; from scipy.spatial import cKDTree
AT0=int(os.environ.get('AT0','0'))
def f(a):
    k,q,l,n,_=fol.ride(*a[:2],h0=a[4],b=a[2],kend=a[3]); return None if None in k[:3] else ([*(0 if x is None else x for x in k),q,l],a,n)
if __name__=='__main__':
    H=eval(B_[1]); J=[(a,h1,b,ke,h0) for a in range(*eval(B_[2])) for h1 in(.7,.85,1.0,1.2) for b in(5,30) for ke in range(139,146,2) for h0 in H]
    with mp.Pool(4) as p: X=[x for x in p.map(f,J,20) if x]
    X=[x for x in X if abs(x[0][1]-189)<8 and abs(x[0][2]-169)<6 and abs(x[0][4]-2.222)<.008]; print(len(J),len(X)); D=range(-90,150,6)
    a=[];ba=[];ID=[]
    for x in X:
        for d in D: tt=1156+x[2]+d; a.append(x[0]); ba.append([100+15*math.sin((tt-1082)*2*pi/240+pi),(tt-AT0)%79]); ID.append((x[1],d))
    PA=np.array(a,'f8'); BAA=np.array(ba,'f8'); C.setba.argtypes=[dp]; C.setba(P(BAA)); W=np.c_[PA*[1,1,1,.05,700,60],BAA*[.15,.1]]; d,nb=cKDTree(W).query(W,k=25,workers=4); NBR=nb[:,1:].astype('i4').copy(); C.setpool(P(PA),NBR.ctypes.data_as(ipp),len(PA),24)
    T=pickle.load(open('R_fp.p','rb'))[:3]+pickle.load(open('R_l2.p','rb'))[:3]; J=[]; rng=np.random.default_rng(3)
    for i in range(int(os.environ.get("NS","24"))): v=T[i%6][2].copy(); v[11]=v[18]=0; J.append(((0,7,0),i+11,float(os.environ.get("SE","6")),(int(rng.integers(len(PA))),v),150.))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    opt(0,7,0); R.sort(key=lambda a:-a[1]); print([round(r[1]) for r in R]); Q=[]
    for r in R[:2]: v=r[2].copy(); v[9]=BAA[r[3]][1]; Q.append((r[0],r[1],v,r[3]))
    show(Q); [print("@",round(r[1]),ID[r[3]],PA[r[3]].round(4).tolist(),BAA[r[3]].round(1)) for r in R[:3]]
