# ev.py : score real ride rows. usage ev.py secs files
import sys,os;B_=sys.argv; os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
T=pickle.load(open('R_fp.p','rb'))[:1]+pickle.load(open('R_l2.p','rb'))[:1]
def ev(a):
    global PA,NBR
    r,secs,seed=a; PA=np.tile(np.array([*[k if k<200 or i else k for i,k in enumerate(r['k'])],r['q'],r['l']],'f8'),(30,1)); PA[:,1]=np.minimum(PA[:,1],300); NBR=np.zeros((30,24),'i4'); C.setpool(P(PA),NBR.ctypes.data_as(ipp),30,24); opt(0,7,0)
    s=max(-1,min(1,(r['E'][1]-100)/15)); b=math.asin(s)%(2*pi); LB[8]=b;_u[8]=b+1e-6; LB[9]=int(r['at']);_u[9]=LB[9]+.5; C.setopt(0,7,P(LB),P(_u)); B=(-1,)
    for j in range(2):
        v=T[j%len(T)][2].copy(); v[11]=v[18]=0; v[8]=b; v[9]=LB[9]+.2; v[13]%=60; ix=ct.c_int(0); s=C.annp(seed+j,secs,P(v),ct.byref(ix),1,120.)
        if s>B[0]: B=(s,v,PA[0].copy())
    return B
if __name__=='__main__':
    X=[]
    for f in B_[2:]: X+=pickle.load(open(f,'rb'))
    J=[(r,float(B_[1]),7) for x in X for r in x[2][3:9:2]]
    with mp.Pool(4) as p: R=p.map(ev,J,1)
    n=len(J)//len(X); 
    for i,x in enumerate(X): print(x[0],[(r['k'][0],round(s[0]),s[1][12:15].astype(int).tolist()) for r,s in zip(x[2][3:9:2],R[i*n:i*n+n])],x[2][5]['k'],round(x[2][5]['q'],4))
