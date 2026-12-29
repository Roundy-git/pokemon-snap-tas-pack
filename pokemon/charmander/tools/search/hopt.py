import sys
sys.argv=[sys.argv[0]]+sys.argv[1:]
from rr import *
import glob,os
def one(j):
    f,k=j; b,y0,p0,T0,a,dly=pickle.load(open(f,'rb')); s=np.frombuffer(b,cr.SM).copy(); rng=np.random.default_rng(k+int(sys.argv[2])); out=[]
    lo=int(s[0]['T'])+12; L=[[(int(rng.integers(lo,lo+45)),y0+rng.uniform(-.09,.09),p0+rng.uniform(-.07,.06))] for _ in range(250)]+[[tuple(a)]]
    L=sorted(((evalx(s,q)[0],q) for q in L),key=lambda r:-r[0])
    v,P,n,e=ann(s,L[k][1],lo,float(sys.argv[1]),60,seed=k*7+int(sys.argv[2])); r=final(s,P); return f,r[0],P,r[2][0] if r[2] else 0
if __name__=='__main__':
    F=sys.argv[3:] or sorted(glob.glob('hb_*.p')); t0=time.time()
    with mp.get_context('fork').Pool(4) as pool: R=pool.map(one,[(f,k) for f in F for k in range(int(os.environ.get("KN","2")))],chunksize=1)
    B={}
    for f,v,P,Tp in R: B.setdefault(f,[]).append((v,P,Tp))
    try: O=pickle.load(open('hopt.p','rb'))
    except Exception: O={}
    for f in B: O[f]=sorted(O.get(f,[])+B[f],key=lambda r:-r[0])[:12]
    pickle.dump(O,open('hopt.p','wb'))
    for f in sorted(O,key=lambda f:-O[f][0][0])[:14]: print(f,[round(r[0]) for r in O[f][:4]],len(O[f][0][1]),[(int(x[0]),round(x[1],4),round(x[2],4)) for x in O[f][0][1]],'photo',O[f][0][2])
    print('%.0fs'%(time.time()-t0))
