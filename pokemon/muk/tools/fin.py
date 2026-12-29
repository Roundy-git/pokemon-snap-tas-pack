from ms import *; from multiprocessing import Pool
R=pickle.load(open('ceil3.p','rb')); BB=max([r for r in R if r[2][0]==2],key=lambda r:r[0])
def h(j):
    P,an,lo,hi,s=j; L.setfix(7); q=BB[3].copy()
    for i in range(3): q[5+4*i:9+4*i]=[P[i][0]-500,P[i][1]-4000,P[i][2],P[i][3]]
    q[16]=an; xx=(ct.c_double*1)(); L.anneal(2,q.ctypes.data_as(dp),7,fidx(lo),fidx(hi),2500,s,1,xx); return xx[0],j,q
if __name__=='__main__':
    P=[(986,-356,2.54,5),(916,1391,3.51,5),(-330,2931,1.51,0)]
    J=[(P,a,lo,lo+.04,1) for lo in(1.24,1.27,1.3,1.33,1.36,1.39,1.42) for a in(60+20,5)]
    with Pool(3) as p: O=p.map(h,J)
    for x,j,q in O: print(j[2],j[1],x,'p%.3f'%RK[int(q[0])],q[:5].round(3),eye(q).round(),score(2,q)[2][:,3])
