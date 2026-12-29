from sr import *; import lure; run=lure.run
Q=[]
for n in ('N1','N2'):
    w=ldw('w_%s.p'%n); w.nrand=0
    for f in glob.glob('hv_%s_*.p'%n)+glob.glob('sr_%s_*.p'%n)+glob.glob('pol_%s_*.p'%n):
        for o in pickle.load(open(f,'rb')):
            z=replay(w,o[1],o[2]); 
            if o[0]>5000: Q.append((o[0],z,shot(z)))
print(len(Q)); r=np.array([q[2][0] for q in Q]); o=(C.c_float*12)()
for k in (1.0,1.06,1.12,1.18,1.22):
    C.c_float.in_dll(AL,'KPX').value=k; G=[]; T=[]
    for _,z,b in Q:
        G.append(AL.guess(C.byref(z),o)); T+=[(o[7+i],b[3].tot[i],o[4+i],b[3].clr[i],z.v[i].an) for i in range(3)]
    G=np.array(G); T=np.array(T); print(k,'bias',round((G-r).mean()),'sd',round((G-r).std()),'corr',round(np.corrcoef(G,r)[0,1],2),'tot ratio',round(np.median(T[:,1]/T[:,0]),3),'clr ratio',round(np.median(T[:,3]/np.maximum(1,T[:,2])),3))
for a in range(8):
    t=T[T[:,4]==a]
    if len(t): print(a,len(t),np.round(np.median(t[:,1]/t[:,0]),2),np.round(np.median(t[:,3]/np.maximum(1,t[:,2])),2))
