from b5 import *
k=int(sys.argv[1]); P0=pickle.load(open('/srv/bz/j/b52.p','rb'))[1]; r=random.Random(k+500); XE={12:4891.2,14:4889.5,16:4888.0,18:4886.7,20:4885.5,22:4884.3}
e=Biz('b10%d'%k,secs=130); e.step(); t0=time.time(); out=[]
while time.time()-t0<70:
    z=r.choice([12,14,16,18,20,22]); v=dict(TZ=P0['TA']+z,sl=r.choice([5,6,8,10]),lim=r.choice([40,55,70]),YAW0=2.918+r.uniform(-.03,.03),PIT0=-.015+r.uniform(-.03,.03),YAW=2.9185+.00117*(XE[z]-4889.5)+r.uniform(-.0006,.0006),PIT=-.0151+r.uniform(-.0004,.0004)); L,ph,lg=branch(e,'S2',P0,v); out.append((v,photo_info(ph),lg))
pickle.dump(out,open('/srv/bz/j/b10%d.p'%k,'wb')); e.close(); print(len(out),len({round(o[1]['E'][0],2) for o in out}))
