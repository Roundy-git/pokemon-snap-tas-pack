"""whole chain from the start of the course with only the recorded buttons: cart, aim, throw, flight, landing"""
from cart import *; from recp import *
for lv,n in(('river','river3'),('beach','beach2')):
    co=course(lv); q=co.start(); it=None; last={}; go=False; P=[]; L_=[]
    for f,d in frames(n):
        r=parse(d)
        if not go and r['moveTime']<=0: continue
        go=True
        for k,p,z in r['items']:
            if z[1]!=1 and k in last and last[k][1]==1: L_.append((f,'game',np.round(p,2).tolist()))
            last[k]=(p,z[1])
        if q.t>=600: continue
        b=q.blk; kind=co.step(q,r['cur'],r['ix'],r['iy'])
        if kind in(0xA2,0xA3): it=co.throw(q,kind)
        if it is not None and it.state==1:
            e=co.itstep(q.blk,it)
            if it.state!=1: P.append((f,'sim',np.round(it.pos[:],2).tolist(),'game same frame',[np.round(p,2).tolist() for k,p,z in r['items']]))
    print(n,*P[:3],*L_[:3],sep='\n   ')
