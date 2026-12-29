# rp.py tag secs n files.. : search over recorded real rides x start delay (bob+animation follow the delay)
import sys,os;B_=sys.argv; os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
from scipy.spatial import cKDTree
A=[];BA=[];ID=[]; DL=eval(os.environ.get('DL','list(range(-90,150,2))'))
def keff(i,p,k):
    q=PP[i][max(0,k-4):k+4]; return max(0,k-4)+int(np.linalg.norm(q-np.array(p[:3]),axis=1).argmin())
seen=set(); off=[]
for f in B_[4:]:
    for x in pickle.load(open(f,'rb')):
        for j,r in enumerate(x[2]):
            k=[]
            for i in range(4):
                p=r.get('P',{}).get(i+1); kk=r['k'][i]
                if p and 8<kk<len(PP[i])-3: e=keff(i,p,kk); off.append(e-kk); kk=e
                k.append(kk if kk<len(PP[i])-6 else 300)
            key=(*k,round(r['q'],5),round(r['l'],3),r['T'])
            if key in seen: continue
            seen.add(key)
            for d in DL: A.append([*k,r['q']+float(os.environ.get('QADD','0')),r['l']]); BA.append([100+15*math.sin((r['T']-1082+d)*2*pi/240+pi),(int(r['at'])+d)%79]); ID.append((x[0],j,d,f))
PA=np.array(A,'f8'); BAA=np.array(BA,'f8').copy(); C.setba.argtypes=[dp]; C.setba(P(BAA)); print('rows',len(PA),'k offsets',np.unique(off,return_counts=True))
W=np.c_[PA*[1,1,1,.05,700,60],BAA*[.15,.1]]; d,nb=cKDTree(W).query(W,k=25,workers=4); NBR=nb[:,1:].astype('i4').copy(); C.setpool(P(PA),NBR.ctypes.data_as(ipp),len(PA),24)
def photo2(x): v=x[2].copy(); v[9]=BAA[x[3]][1]; return v
if __name__=='__main__':
    tag,secs,n=B_[1],float(B_[2]),int(B_[3]); T=pickle.load(open('R_fp.p','rb'))[:3]+pickle.load(open('R_l2.p','rb'))[:3]; J=[]; rng=np.random.default_rng(3)
    for i in range(n): v=T[i%6][2].copy(); v[11]=v[18]=0; J.append(((0,7,0),i+11,secs,(int(rng.integers(len(PA))),v),150.))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    opt(0,7,0); R.sort(key=lambda a:-a[1]); print([round(r[1]) for r in R]); show([(r[0],r[1],photo2(r),r[3]) for r in R[:5]]); [print(round(r[1]),ID[r[3]],BAA[r[3]].round(1)) for r in R[:12]]; pickle.dump([(*r,ID[r[3]],PA[r[3]],BAA[r[3]]) for r in R],open('R_%s.p'%tag,'wb'))
