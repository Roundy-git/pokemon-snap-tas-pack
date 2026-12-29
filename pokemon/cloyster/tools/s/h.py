import sys; sys.argv=['x']
from F import *
import multiprocessing as mp
R=pickle.load(open('trk_B3_95_2.p','rb'))
def mk(i,H,dk,d2=0,d1=0):
    r=dict(R[i]); r['eye']=[r['eye'][0],H,r['eye'][2]]; m={}
    for j,(k,kk) in enumerate(((1,268+i),(2,118+i),(3,i))):
        kk=kk-dk+(d2 if k==2 else d1 if k==1 else 0); m[k]=(*PP[k-1][kk],kk*math.pi/60,.8*kk%59)
    r['m']=m; return r
if __name__=='__main__':
    print(R[136]['m'],mk(136,85,0)['m'])
    J=[];K=[]
    for i in (130,136):
        for a in((85,0),(100,0),(114,0),(114,4),(114,8),(114,0,-6),(114,0,6),(114,0,0,6),(114,0,0,-6)):
            for s in(1,2): J.append((mk(i,*a),7,0,s,900)); K.append((i,a))
    with mp.Pool(4) as p: X=p.map(job,J,1)
    B={}
    for k,x in zip(K,X): B[k]=max(B.get(k,0),round(x[0]))
    print(B)
