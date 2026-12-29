from sq import *
from concurrent.futures import ThreadPoolExecutor
w=world(co.start(SW)); S=[]
for k in range(1500):
    wstep(w,0,0,0)
    if k>=250 and k%50==0: S.append(cpw(w))
def f(i):
    o=np.zeros((4000,12),np.float32); n=VL.mc(co.c,C.byref(S[i]),50,C.c_double(4),C.c_ulonglong(i+1),o.ctypes.data_as(C.c_void_p),4000); return o[:n]
with ThreadPoolExecutor(4) as ex: A=list(ex.map(f,range(len(S))))
for s,a in zip(S,A):
    print(s.step,'m %.3f eye(%d,%d)'%(s.c.m,s.c.eye[0],s.c.eye[2]+(4000 if s.c.blk else 0)),end=' ')
    for m in range(5):
        q=a[(a[:,0]==m)&(a[:,1]>-950)&(a[:,2]>3300)]
        if len(q): print(NMN[m],len(q),'x',int(q[:,1].min()),int(q[:,1].max()),'z',int(q[:,2].min()),int(np.median(q[:,2])),int(q[:,2].max()),end=' | ')
    print()
np.save('mc1.npy',np.concatenate(A))
