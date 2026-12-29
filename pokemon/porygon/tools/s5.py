from po import *; import po
from multiprocessing import Pool
print([ (round(m,2),[round(v) for v in eye(m,c)]) for m in (4.6,4.8,4.99) for c in(0,1)]) if __name__=='__main__' else 0
H2=H.copy(); X=2200+2*np.arange(400); H2[:,X>2725]=-999; L.setg(H2.ctypes.data_as(fp),2200,1190,2)
po.gy=lambda x,z: float(H2[int((z-1190)/2+.5),int((x-2200)/2+.5)])
def go(a):
    s,lo,hi,w=a; L.setlim(lo,hi,.7); L.setw3(w); return a,search(s,11,2500)
if __name__=='__main__':
    Z=[(30+i,lo,lo+.012,w) for i,(lo,w) in enumerate((l,w) for l in (3.835,3.85,3.86,3.87,3.88,3.89,3.90,3.91) for w in(900,))]
    with Pool(4) as p: X=p.map(go,Z,chunksize=1)
    A=[]
    for a,R in X:
        T=R[(R[:,18]>=4)]; T=T[np.argsort(-T[:,13])]; A.append(T[:3]); print(a,len(R),len(T))
        for q in T[:2]: print('   ',q[13],'m',round(q[0],3),'c',round(q[1],2),[round(float(x),2) for x in q[2:12]],[round(x) for x in q[14:20]])
    A=np.concatenate(A); A=A[np.argsort(-A[:,13])]; np.save('s5.npy',A)
    for q,r in zip(A[:6],prun([po.ph(q) for q in A[:6]])): print(q[13],'REAL',r['score'],r['same'],r['clr'][:3],r['tot'][:3])
