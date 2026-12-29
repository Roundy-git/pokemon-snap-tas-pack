import pickle,struct,math,numpy as np,sys,collections
exec(open('cal2.py').read().split("D=pickle.load")[0]); from multiprocessing import Pool
ps=np.arange(1.1,1.26,.0025)
def eye(p,la): q=np.zeros(25); q[0]=(p-.005)/.005; q[1]=la; return rs2.eye(q)
A0_=np.array([eye(p,0.) for p in ps]); A1_=np.array([eye(p,1.) for p in ps]); rs2.L.setshp(0.); rs2.L.setmind(0.)
def conf(b):
    E=np.array(struct.unpack('>6f',b[8:32])); e=E[:3]+BO; q=np.zeros(25); q[3]=math.atan2(E[3]-E[0],E[5]-E[2]); q[4]=math.asin((E[4]-E[1])/20)
    t=[np.dot(e-a,c-a)/np.dot(c-a,c-a) for a,c in zip(A0_,A1_)]; r=[np.linalg.norm(a+(c-a)*tt-e) for a,c,tt in zip(A0_,A1_,t)]; i=int(np.argmin(r)); q[0]=(ps[i]-.005)/.005; q[1]=t[i]; q[20]=q[24]=-1; idx={}
    for k in range(3):
        l=struct.unpack('>I5f',b[0x20+24*k:0x38+24*k]); x,z=l[2]+BO[0],l[4]+BO[2]
        c=sorted((np.min(np.hypot(PT[m][lo:hi,0]-x,PT[m][lo:hi,2]-z)),m,lo+int(np.argmin(np.hypot(PT[m][lo:hi,0]-x,PT[m][lo:hi,2]-z)))) for m,lo,hi in ((0,215,300),(1,40,100),(2,255,320))); idx.setdefault(c[0][1],(c[0][2],l[1],l[0]>>13&63))
    if len(idx)<3: return None
    for m in range(3): ii,tm,an=idx[m]; q[5+4*m:9+4*m]=[ii,0,0,rs2.A0[an]+min(63,int(tm))]
    return q
if __name__=='__main__':
    S={d['b']:(d['sc'],d['same']) for d in pickle.load(open('rule3.p','rb')) if len(d['clr'])>=3}
    for t in ('ya','yb','yc','xa','xb','xc','z1'):
        R=pickle.load(open('land_%s.p'%t,'rb'))[1]; O=prun(R,n=2); S.update({b:(o['score'],o['same']) for b,o in zip(R,O)})
    X=[(conf(b),*v) for b,v in S.items()]; X=[x for x in X if x[0] is not None and x[1]>4000]; pickle.dump(X,open('cdx.p','wb')); T=[]
    for cx in range(-4,5):
        for cy in (-1,0,1):
            for cm in (9,10,11):
                rs2.L.setcd(cx,cy); rs2.L.setcen(1,cm); ok=0; hi=lo=0; D=[]
                for q,sc,sa in X:
                    big=(sc-sa)/2>1800; s=max(rs2.score(m,q)[0] for m in (1,2)); sb=s>4500
                    ok+=sb==big; hi+=sb and not big; lo+=big and not sb
                    if sb and big: D.append(sc-s)
                T.append((ok,cx,cy,cm,'sim big wrongly',hi,'missed big',lo,'real-sim',np.percentile(D,[10,50,90]).round()))
    T.sort(key=lambda t:-t[0]); print(len(X)); [print(*t) for t in T[:12]]; print([t for t in T if t[1:4]==(0,0,10)])
