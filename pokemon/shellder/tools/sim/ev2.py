# ev2.py secs files : each ride at k1 in 140..145, time shift D free (bob and animation both follow it)
import sys,os;B_=sys.argv; os.environ['QR']='(0,0,0)'; src=open('/tmp/sh/s/sp.py').read().split("if __name__=='__main__'")[0]; exec(src)
T=pickle.load(open('R_fp.p','rb'))[:1]+pickle.load(open('R_l2.p','rb'))[:1]
def ev(a):
    global PA,NBR
    r,secs,seed=a; PA=np.tile(np.array([*r['k'],r['q'],r['l']],'f8'),(30,1)); PA[:,1]=np.minimum(PA[:,1],300); NBR=np.zeros((30,24),'i4'); C.setpool(P(PA),NBR.ctypes.data_as(ipp),30,24); opt(0,7,0); B=(-1,)
    v=T[seed%2][2].copy(); v[11]=v[18]=0; ix=ct.c_int(0); s=C.annp(seed,secs,P(v),ct.byref(ix),1,120.); return s,v
if __name__=='__main__':
    X=[]
    for f in B_[2:]: X+=pickle.load(open(f,'rb'))
    J=[(r,float(B_[1]),s) for x in X for r in x[2][3:8:2] for s in(0,1)]
    with mp.Pool(4) as p: R=p.map(ev,J,1)
    O_=[]
    for i,x in enumerate(X): z=R[6*i:6*i+6]; b=max(range(6),key=lambda j:z[j][0]); r=x[2][3+b//2*2]; O_.append((round(z[b][0]),x[0],r['k'],round(r['q'],4),round(r['l'],3),'bob %.0f at %d'%(100+15*math.sin(z[b][1][8]),z[b][1][9]),z[b][1][12:15].astype(int).tolist()))
    for o in sorted(O_,key=lambda a:-a[0]): print(*o)
