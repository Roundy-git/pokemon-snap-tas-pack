import sys,os;B_=sys.argv; os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
import fol
def f(a):
    k,q,l,n,_=fol.ride(*a[:2],h0=0,b=a[2],kend=a[3]); return None if None in k[:3] else ([*(0 if x is None else x for x in k),q,l],a)
if __name__=='__main__':
    J=[(a,h1,b,ke) for a in range(180,216,3) for h1 in(.6,.7,.8,.9,1.05,1.2) for b in(5,20,35,50) for ke in range(138,149,2)]
    with mp.Pool(4) as p: X=[x for x in p.map(f,J,20) if x]
    a=np.array([x[0] for x in X],'f8'); T=pickle.load(open('R_l2.p','rb'))[:3]
    from scipy.spatial import cKDTree
    W=a*[1,1,1,.05,700,60]; d,nb=cKDTree(W).query(W,k=25); PA=a.copy(); NBR=nb[:,1:].astype('i4').copy(); C.setpool(P(PA),NBR.ctypes.data_as(ipp),len(PA),24); print(len(a)); J=[]
    for i in range(24): v=T[i%3][2].copy(); v[11]=v[18]=0; v[9]=(i*11)%78; J.append(((0,7,0),9+i,7.,(int(np.abs((PA-T[i%3][4]['k'])*[1,1,1,.05,300,30]).sum(1).argmin()),v),120.))
    with mp.Pool(4) as p: R=p.map(runp,J,1)
    opt(0,7,0); R.sort(key=lambda a:-a[1]); print([(round(r[1]),X[r[3]][1]) for r in R][:12]); show(R[:6]); pickle.dump([(*r,X[r[3]]) for r in R],open('R_fp.p','wb'))
