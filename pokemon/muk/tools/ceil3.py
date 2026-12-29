from ms import *; import time; from multiprocessing import Pool
def f(j): a,use,lo,hi,s,it=j; v,x,q=anneal(a,use,fidx(lo),fidx(hi),it,s); return x,v,j,q
def show(x,a,q):
    w=score(a,q)[2]; print(' ',a,x,'p%.3f lat%.0f dy%.0f'%(RK[int(q[0])],q[1],q[2]),'E',eye(q).round(),'clr',w[:,3].tolist(),'tot',w[:,2].tolist(),[(round(q[5+4*i]),round(q[6+4*i]),round(q[7+4*i]%6.283,2),divmod(int(q[8+4*i]),30)) for i in range(4) if w[i,3]>3])
if __name__=='__main__':
    t=time.time(); J=[(a,15,lo,lo+w,s,12000) for (a,lo,w) in [(1,.85,.08),(1,.9,.08),(1,.95,.05),(1,1.0,.08),(2,1.05,.15),(2,1.2,.15),(2,1.3,.12),(2,1.4,.2),(3,1.7,.29),(0,.9,.1)] for s in range(4)]
    with Pool(4) as p: R=p.map(f,J,chunksize=1)
    print(time.time()-t); pickle.dump(R,open('ceil3.p','wb'))
    G={}
    for r in R: G.setdefault(r[2][:3],[]).append(r)
    for k,v in G.items():
        print(k,[r[0] for r in v]); r=max(v,key=lambda r:r[0]); show(r[0],r[2][0],r[3])
