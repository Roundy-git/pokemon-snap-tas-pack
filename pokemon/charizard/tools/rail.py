from z3 import *
L=[l for l in pickle.load(open('/tmp/w/rail.p','rb')) if 700<=l[0]<=1075]
F=np.array([l[0] for l in L]);E=np.array([l[1] for l in L]);AT=np.array([l[2] for l in L]); D=(AT-E); D/=np.linalg.norm(D,axis=1)[:,None]
C=np.array([1084.59,201.34,170.11])
def fit():
    best=None
    for k in np.arange(0,150,2):
        piv=E+k*D; r=0;w=[]
        for p in(A,B):
            e=np.array(struct.unpack('>3f',p[8:20]));a=np.array(struct.unpack('>3f',p[20:32]));d=(a-e)/np.linalg.norm(a-e); q=np.linalg.norm(piv-(e+k*d),axis=1); r+=q.min(); w.append(F[q.argmin()])
        if best is None or r<best[0]: best=(r,k,w)
    return best
R=fit(); K=R[1]
def photo(f,dx,dy,t,base=B,h=302):
    i=np.abs(F-f).argmin(); piv=E[i]+K*D[i]; T=C+[0,h,0]
    d=T-piv; yaw=np.arctan2(d[0],d[2])+np.radians(dx); pit=np.arctan2(d[1],np.hypot(d[0],d[2]))+np.radians(dy)
    u=np.array([np.sin(yaw)*np.cos(pit),np.sin(pit),np.cos(yaw)*np.cos(pit)]); e=piv-K*u
    p=setf(base,8,*e,*(e+20*u)); cy=np.arctan2(e[0]-C[0],e[2]-C[2])%(2*np.pi)
    return setpk(p,0,yaw=cy,t=t),np.linalg.norm(e-C)
if __name__=='__main__':
    print('fit resid,K,frames',R,'range',F.min(),F.max())
    import time;t0=time.time(); J=[];Kk=[]
    for f in range(860,1076,24):
        for t in list(range(28,46,2))+list(range(78,92,3)):
            for dy in range(-3,4): p,dd=photo(f,0,dy,t+.4); J.append(p); Kk.append((f,round(dd),t,dy))
    r=prun(J); pickle.dump((Kk,r),open('/tmp/w/s1.p','wb')); D2={}
    for k,o in zip(Kk,r): D2.setdefault(k[:2],{}).setdefault(k[2],[]).append((o['score'],o['px'][0],o['clr'][0],o['tot'][0],k[3]))
    for k,v in D2.items(): print(k,' '.join('%d:%d(%d/%d,%d)'%((t,)+(lambda m:(m[0],m[2],m[3],m[4]))(max(x))) for t,x in v.items()))
    print(time.time()-t0)
