from t6 import *
from t12 import BB
from t5 import spin
E1=EY[(EY[:,0]>11290)&(EY[:,0]<11470)]; GP=[(k,v[0]) for k,v in BB.items() if len(v[0])==3 and v[0][3][0]-v[0][2][0]<12 and v[0][2][2] and v[0][3][2]]
def cands(rmax=150):
    o=[]; w=lambda x:(x+np.pi)%(2*np.pi)-np.pi
    for P,ex in GP:
        gp=(ex[2][0]-ex[1][0],ex[3][0]-ex[2][0]); s2=ex[2][1]; q2=ex[2][2][0]; q3=ex[3][2][0]; D=ndraw(s2,ex[3][1])
        for r in range(rmax):
            a=back(s2,4*r); sp2=spin(a,q2)
            for j in range(0,min(gp[1],D//4)+1):
                sp3=spin(nth(a,D-4*j),q3)
                for k in range(188,205):
                    d3=w(sp3[1]+sp3[0]*(k+1)-np.arctan2(*(EM-PT[3][k])[[0,2]])); d2=w(sp2[1]+sp2[0]*(k+gp[1]+1)-np.arctan2(*(EM-PT[2][k+gp[1]])[[0,2]]))
                    if -.6<d3<.2 and -.3<d2<.7: o.append(((d3+.15)**2+(d2-.22)**2/2+((k-197)/14)**2/3,(P,r,j,gp,(spin(ex[1][1],0),sp2,sp3),k)))
    o.sort(key=lambda x:x[0]); seen={}
    for x in o: seen.setdefault(x[1][:3],x[1])
    return list(seen.values())
def g2(a): return sc(a[0],a[1],a[2],ey=E1,fine=a[3]),a[0]
if __name__=='__main__':
    C_=cands(); print('candidates',len(C_),len(GP),flush=True); t=time.time(); R=[]
    with mp.get_context('fork').Pool(4) as p:
        for x in p.imap_unordered(g2,[(c,12,1,0) for c in C_],4):
            R.append(x)
            if time.time()-t>45: break
        p.terminate()
    R.sort(key=lambda x:-x[0][0]); print(len(R),[x[0][0] for x in R[:10]],flush=True); Q=[]
    with mp.get_context('fork').Pool(4) as p:
        for x in p.imap_unordered(g2,[(x[1],60,2,1) for x in R[:80]],1):
            Q.append(x)
            if time.time()-t>95: break
        p.terminate()
    Q.sort(key=lambda x:-x[0][0]); pickle.dump((R,Q),open('t13.p','wb'))
    for x in Q[:14]: print(x[0][0],x[0][1],np.round(x[0][2]),np.round(x[0][3],3),x[0][4],'P,rs r j',x[1][:3],x[1][3])
