from drv import *
import rs2
tag,st,kr,ks,yw,pt=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:5]),*map(float,sys.argv[5:7]); d=D('t8'+tag,st,secs=100)
while d.k<ks: d.steer(yw,pt,'R' if d.k<kr else '',mx=60,gain=400)
print(d.info()); d.save('H'+tag)
E=[P[:,:3] for P in rs2.PATH]; res=[]
for yy in np.arange(-3.3,-1.8,.02):
    for pp in np.arange(-.35,.8,.02):
        S=traj(d,yy,pp); C=d.contacts(S)[:4]
        if len(C)<2: continue
        c1,q1=C[0]; c2,q2=C[1]; f=lambda i,c,q: np.linalg.norm(q-E[i][int(c-131)])
        if c1>460 or c2>500: continue
        d1,d3,d3b,d2b=f(0,c1,q1),f(2,c1,q1),f(2,c2,q2),np.linalg.norm(q2-np.array([1593,187,1660]))
        J=int(c1-d.k-2); kk=np.clip(d.k+2+np.arange(J+1)-131,0,600)
        cl=lambda i: min(np.linalg.norm(S[:J+1,:3]-E[i][kk]-[0,hh,0],axis=1).min() for hh in (40,90,140,190))
        if not 397<=c1<=406: continue
        k1,k3=cl(0),cl(2)
        if min(k1,k3)>110 and d1<585 and d3>610 and d3b<590 and d2b<590 and 13<=c2-c1<=26: res.append((round(min(k1,k3)),round(float(yy),2),round(float(pp),2),int(c1),int(c2),q1.astype(int).tolist(),q2.astype(int).tolist(),round(d1),round(d3),round(d3b),round(d2b)))
res.sort(key=lambda r:-r[0]); print(len(res))
for x in res[:14]: print(x)
d.e.close()
