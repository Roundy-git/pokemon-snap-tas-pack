# lp.py tag secs n nlineups files : local dense pools around best lineups, exact positions only
import sys,os;B_=sys.argv; os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
from scipy.spatial import cKDTree
C.lpool.argtypes=[ct.c_uint64,dp,ct.c_int,ct.c_double,dp,dp,ct.c_int,dp]
def mk(cands,w=5,nr=40000,sig=1.):
    A=[];B=[]
    for s,(p,k) in enumerate(cands):
        O_=np.zeros((300000,6));R=np.zeros((300000,14));tg=np.array([*k[:4],w],'f8');m=C.lpool(s+5,P(np.array(p,'f8')),nr,sig,P(tg),P(O_),300000,P(R));A.append(O_[:m].copy());B.append(R[:m].copy())
    a=np.concatenate(A);b=np.concatenate(B);_,u=np.unique(np.round(a*[1,1,1,.25,2000,100]).astype('i4'),axis=0,return_index=True);return a[u],b[u]
def setp(a):
    global PA,NBR; W=a*[1,1,1,.05,700,60]; d,nb=cKDTree(W).query(W,k=25,workers=4); PA=a.copy(); NBR=nb[:,1:].astype('i4').copy(); C.setpool(P(PA),NBR.ctypes.data_as(ipp),len(PA),NBR.shape[1])
if __name__=='__main__':
    tag,secs,n,top=B_[1],float(B_[2]),int(B_[3]),int(B_[4]); T=[]
    for f in B_[5:]: T+=pickle.load(open(f,'rb'))
    if 'p' in (T[0][4] if len(T[0])>4 else {}): c=[(x[4]['p'],x[4]['k']) for x in sorted(T,key=lambda a:-a[1])[:top]]
    else: c=[(PB[x[3]],PA[x[3]]) for x in div([x for x in T if x[1]>5000],top)]
    a,b=mk(c); print('local pool',len(a)); setp(a); cfg=(0,7,0); V=sorted(T,key=lambda a:-a[1])[:6]; J=[]
    for i in range(n): v=V[i%len(V)][2].copy(); v[11]=v[18]=0; v[9]=(v[9]+(0 if i%3 else 26*i))%78.9; J.append((cfg,50+i,secs,(int(np.abs((PA-PA[0]*0-(V[i%len(V)][4]['k'] if len(V[i%len(V)])>4 else Z['a'][V[i%len(V)][3]]))*[1,1,1,.05,300,30]).sum(1).argmin()),v),90.))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    opt(*cfg); print(sorted([round(r[1]) for r in R])[::-1]); R.sort(key=lambda a:-a[1]); show(R[:5]); R=[(*r,dict(k=a[r[3]],p=b[r[3]])) for r in R]; pickle.dump(R,open('R_%s.p'%tag,'wb'))
