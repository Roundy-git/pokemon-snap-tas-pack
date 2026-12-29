from drv import *
# drive C6b -> look back, save G<tag> at k=ks
tag,ka,kb,kr,ks,yw,pt=sys.argv[1],*map(int,sys.argv[2:6]),*map(float,sys.argv[6:8]); d=D('t8'+tag,sys.argv[8],secs=100)
r=lambda: 'R' if d.k<kr else ''
while d.k<ka: d.step(r())
for i in range(3): d.step(('C_Right '+r()).strip())
while d.k<kb: d.step(r())
for i in range(3): d.step(('C_Right '+r()).strip())
while d.k<kb+16: d.step(r())
while d.k<ks: d.steer(yw,pt,r(),mx=60,gain=400)
print(d.info()); d.save('G'+tag)
d.e.close(); sys.exit()
P=rs2.PATH; J=213-215
E=[P[i][:,:3] for i in range(3)]
res=[]
for yy in np.arange(-3.14,-1.4,.04):
    for pp in np.arange(-.3,.9,.04):
        for (kk,) in ((d.k,),):
            S=traj(d,yy,pp); C=d.contacts(S)[:4]
            if len(C)<2: continue
            c1,q1=C[0]; c2,q2=C[1]
            i1=int(c1-131)
            d1=np.linalg.norm(q1-E[0][min(i1,600)]); d3=np.linalg.norm(q1-E[2][min(i1,600)]); d3b=np.linalg.norm(q2-E[2][min(int(c2-131),600)]); d2b=np.linalg.norm(q2-np.array([1593,187,1660]))
            if d1<590 and d3>605 and d3b<595: res.append((round(yy,2),round(pp,2),c1,c2,q1.astype(int).tolist(),round(d1),round(d3),round(d3b),round(d2b)))
print(len(res)); 
for x in res[::max(1,len(res)//40)]: print(x)
d.e.close()
