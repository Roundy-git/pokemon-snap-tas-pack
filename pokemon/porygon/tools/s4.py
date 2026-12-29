from po2 import *; import po
from multiprocessing import Pool
from scipy import ndimage as nd
HW=wide(); lab,n=nd.label(HW>-900); HL=np.where(lab==2,HW,-999).astype('f4').copy(); L.setg(HL.ctypes.data_as(fp),1700,1190,4)
po.gy=lambda x,z: float(HL[int((z-1190)/4+.5),int((x-1700)/4+.5)])
def go(a):
    s,lo,hi,c=a; L.setlim(lo,hi,c); L.setw3(1100); return a,search(s,23,2200)
if __name__=='__main__':
    Z=[(20,3.86,3.95,.6),(21,3.92,4.02,.3),(22,4.0,4.12,.3),(23,4.1,4.22,.3),(24,4.2,4.32,0),(25,4.3,4.45,0),(26,4.2,4.35,.6),(27,3.9,4.0,.8)]
    with Pool(4) as p: X=p.map(go,Z,chunksize=1)
    A=[]
    for a,R in X:
        T=R[(R[:,18]>=4)]; T=T[np.argsort(-T[:,13])]; A.append(T[:3]); print(a,len(R),len(T))
        for q in T[:2]: print('   ',q[13],'m',round(q[0],3),'c',round(q[1],2),[round(float(x),2) for x in q[2:12]],[round(x) for x in q[14:20]])
    A=np.concatenate(A); A=A[np.argsort(-A[:,13])]; np.save('s4.npy',A)
    for q,r in zip(A[:8],prun([po.ph(q) for q in A[:8]])): print(q[13],'REAL',r['score'],r['same'],r['clr'][:3],r['tot'][:3])
