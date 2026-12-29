from b5 import *
k=int(sys.argv[1]); P0=pickle.load(open('/srv/bz/j/b52.p','rb'))[1]
z,l,y,cy=[(18,70,2.917,2.9158),(20,70,2.917,2.9142),(18,40,2.9205,2.9152),(20,40,2.917,2.91436)][k]
e=Biz('b7%d'%k,secs=130); e.step(); t0=time.time(); out=[]; rnd=random.Random(k+int(sys.argv[2])); Tp=P0['TP']
v=dict(TZ=P0['TA']+z,sl=8,lim=l,YAW=cy+.0005,PIT=-.0150); L,ph,th,lg=ride(e,dict(P0,**v),state='S2',save=(Tp-26,'R%d'%k)); n1=[i for i,q in enumerate(L) if q[0]>=Tp-26][0]; pre=lg[:n1]; out.append((v,photo_info(ph),lg,None))
while time.time()-t0<60:
    v2=dict(v,z0=20,sl=rnd.choice([3,5,8,12]),YAW=cy+rnd.uniform(-.0012,.0012),PIT=-.0152+rnd.uniform(-.0008,.0008)); L,ph,lg=branch(e,'R%d'%k,P0,v2); out.append((v2,photo_info(ph),pre+lg,None))
pickle.dump(out,open('/srv/bz/j/b7%d.p'%k,'wb')); e.close()
print(k,len(out),[[round(v,3) for v in o[1]['E']]+[round(o[1]['yaw'],5),round(o[1]['pit'],5)] for o in out[:5]])
