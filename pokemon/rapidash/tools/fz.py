from ph import *
import rs2, time
from multiprocessing import Pool
rs2.L.setshp.argtypes=[ct.c_double]; rs2.L.setshp(0.); rs2.L.setmind(0.)
A5=rs2.A0[5]; A4=rs2.A0[4]; PT=rs2.PATH
NN=500; RR=3
def mk(i1,i2,i3,c1,c3,k,p,la,yw,pt,f1): 
    q=np.zeros(25); q[0]=(p-.005)/.005; q[1]=la; q[3]=yw; q[4]=pt; t1=int((k-c1)/2); t3=int((k-c3)/2); q[5:9]=[i1,0,0,A5+t1]; q[9:13]=[i2,0,0,A5+t1]; q[13:17]=[i3,0,0,A5+t3]; q[17:21]=[*f1,2.41,A4+int((k-413)/2)%100]; return q
def torec(a):
    i1,i2,i3,c1,c3,k,p,la,yw,pt,f1=a; q=np.zeros(25); q[0]=(p-.005)/.005; q[1]=la; E=rs2.eye(q); f=lambda i,j,t,o:(o,5,t,*[float(v) for v in PT[i][j,:4]])
    gy=-38.7+(128-f1[1])*.2 if 0 else -38.7
    return rec(dict(E=E,P=[(0x270,4,(k-413)/2,f1[0],gy,f1[1],2.41),f(0,i1,(k-c1)/2,0x6030),f(1,i2,(k-c1)/2,0x8d30),f(2,i3,(k-c3)/2,0xba30)]),yw,pt,0xba30)
def job(a):
    cfg,k,p,la,seed=a; rng=np.random.RandomState(seed); f1=cfg[5]; out=[]
    for r in range(RR):
        b=(-1,); y0,p0,w=-3.10,.117,.06
        for n in range(NN):
            if n%(NN//4)==0 and n: y0,p0=b[1:3]; w*=.45
            y,pi=y0+rng.uniform(-w,w),p0+rng.uniform(-w,w)*.7; v,_,_=rs2.score(2,mk(*cfg[:5],k,p,la,y,pi,f1))
            if v>b[0]: b=(v,y,pi)
        out.append((b[0],(*cfg[:5],k,p,la,b[1],b[2],f1)))
    return out
if __name__=='__main__':
    C=eval(sys.argv[1]); T=time.time(); J=[(c,k,p,la,s) for s,(c,k,p,la) in enumerate((c,k,p,la) for c in C for k in range(442,470,2) for p in np.arange(1.752,1.79,.004) for la in eval(sys.argv[2]))]
    R=[]; 
    with Pool(4) as P:
        for o in P.imap_unordered(job,J,chunksize=4): R+=o
    R.sort(key=lambda r:-r[0]); print(len(J),'%.0f s'%(time.time()-T),[round(r[0]) for r in R[:12]]); top=R[:int(sys.argv[3])]
    O=prun([torec(r[1]) for r in top],n=3); Z=sorted(zip([o['score'] for o in O],top,O),key=lambda z:-z[0])
    for z in Z[:8]: print(z[0],round(z[1][0]),z[1][1][:6],['%.3f'%v for v in z[1][1][6:10]],z[1][1][10],z[2]['same'],z[2]['clr'][:4],z[2]['tot'][:4])
    pickle.dump(Z,open(sys.argv[4],'wb'))
