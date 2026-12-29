from rs import *; import time
from multiprocessing import Pool
def f(j): a,use,s,lo,hi=j; L.setmind(60.); v,x,q=anneal(a,use,lo,hi,2500,s); return v,x,a,use,q
if __name__=='__main__':
    t=time.time(); J=[(a,u,s,0,len(PR)-1) for u,a in ((0b01101,3),(0b01111,3),(0b00111,0),(0b00111,1),(0b00111,2),(0b01111,0),(0b11111,3)) for s in range(24)]
    R=Pool(4).map(f,J,chunksize=2); print(time.time()-t)
    for u,a in sorted({(r[3],r[2]) for r in R}):
        Z=sorted([r for r in R if r[3]==u and r[2]==a],key=lambda r:-r[0]); print(bin(u),a,[round(z[0]) for z in Z[:6]]); print(show(Z[0][4],a)); 
    pickle.dump(R,open('c1.p','wb'))
