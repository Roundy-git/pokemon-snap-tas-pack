from drv import *
import rs2
tag,st,kr,ks=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); d=D('a5'+tag,st,secs=100)
while d.k<ks: d.steer(-2.5,.12,'R' if d.k<kr else '',mx=60,gain=400)
print(d.info()); E3=rs2.PATH[2][:,:3]; p1=np.array([1301,208,1730.]); p2=np.array([1604,184,1703.]); hb=(40,90,140,190); res=[]; T=373.5
for yy in np.arange(-3.5,-1.7,.03):
    for pp in np.arange(-.3,.9,.03):
        S=traj(d,yy,pp); C=d.contacts(S)[:5]
        for m in range(len(C)-1):
            c1,q1=C[m]; c2,q2=C[m+1]
            if not (400<=c1<=404 and 417<=c2<=425): continue
            i3=lambda c: E3[int(max(244,244+c-T))]
            n=lambda a,b: np.linalg.norm(a-b)
            if m and n(C[m-1][1],i3(C[m-1][0]))<610 and C[m-1][0]>374: continue
            if n(q1,p1)>590 or n(q1,p2)>590 or n(q1,i3(c1))<610 or n(q2,i3(c2))>590: continue
            J=int(c1-d.k-2); X=S[:J+1,:3]; kk=d.k+2+np.arange(J+1)
            P3=np.array([i3(k) for k in kk]); cl=min(min(np.linalg.norm(X-p-[0,h,0],axis=1).min() for h in hb) for p in (p1,p2,P3))
            if cl<105: continue
            res.append((round(cl),round(float(yy),2),round(float(pp),2),int(c1),int(c2),q1.astype(int).tolist(),q2.astype(int).tolist(),round(n(q1,p1)),round(n(q1,p2)),round(n(q1,i3(c1))),round(n(q2,i3(c2))),m))
res.sort(key=lambda r:-r[0]); print(len(res)); [print(x) for x in res[:16]]; d.e.close()
