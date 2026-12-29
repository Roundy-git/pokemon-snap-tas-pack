from b5 import *
k=int(sys.argv[1]); P0=pickle.load(open('/srv/bz/j/b52.p','rb'))[1]; V=[(z,s,l,y) for z in (8,10,12,14,16,18,20) for s in (6,8,10) for l in (40,70) for y in (2.917,2.9205)]; random.Random(1).shuffle(V); V=V[k::4]
e=Biz('b6%d'%k,secs=130); e.step(); t0=time.time(); out=[]
for z,s,l,y in V:
    if time.time()-t0>75: break
    v=dict(TZ=P0['TA']+z,sl=s,lim=l,YAW=y,PIT=-.0148); L,ph,lg=branch(e,'S2',P0,v); out.append((v,photo_info(ph),lg,L))
pickle.dump(out,open('/srv/bz/j/b6%d.p'%k,'wb')); e.close()
