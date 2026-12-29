from b5 import *
# calibrate nudges from R states
k=int(sys.argv[1]); P0=pickle.load(open('/srv/bz/j/b52.p','rb'))[1]; v=pickle.load(open('/srv/bz/j/b7%d.p'%k,'rb'))[0][0]
e=Biz('b8%d'%k,secs=130); e.step(); t0=time.time(); out=[]
N=eval(sys.argv[2])
for n in N:
    if time.time()-t0>90: break
    v2=dict(v,z0=20,nud=n); L,ph,lg=branch(e,'R%d'%k,P0,v2); p=photo_info(ph); out.append((v2,p,lg)); print(k,n,[round(q,3) for q in p['E']],round(p['yaw'],6),round(p['pit'],6),flush=True)
pickle.dump(out,open('/srv/bz/j/b8%d.p'%k,'wb')); e.close()
