from b4 import *
import random
def branch(e,st,P0,var):
    P=dict(P0); P.update(var); L,ph,th,lg=ride(e,P,state=st); return L,ph,lg
if __name__=='__main__':
    k=int(sys.argv[1]); e=Biz('b5%d'%k,secs=170); e.step(); t0=time.time()
    base_s=["b=4,tA=83","b=4,tA=83,d=2","b=3,tA=83","b=5,tA=83"][k]; P=base(**eval('dict(Tp=4172,tB=185,c=234,%s)'%base_s)); P0=dict(P); ts=P['TA']+6
    L,ph,th,lg=ride(e,P,save=(ts,'S%d'%k)); n1=[i for i,l in enumerate(L) if l[0]>=ts][0]; p=photo_info(ph); out=[({},p)]; pre=lg[:n1]
    print(k,base_s,[round(v,2) for v in p['E']],p['g'][0][1],p['g'][1][1],flush=True); rnd=random.Random(k)
    while time.time()-t0<float(sys.argv[2]):
        v=dict(TZ=P['TA']+rnd.randrange(8,44,2),sl=rnd.choice([6,8,10]),YAW=2.918+rnd.uniform(-.002,.004),lim=rnd.choice([40,55,70]),PIT=-.0148)
        L,ph,lg=branch(e,'S%d'%k,P0,v); p=photo_info(ph); out.append((v,p,lg))
    pickle.dump((base_s,P0,pre,out),open('/srv/bz/j/b5%d.p'%k,'wb')); e.close()
    for o in out[1:]:
        g=sorted(o[1]['g'],key=lambda g:g[2][2]); print(o[0]['TZ']-P['TA'],o[0]['sl'],o[0]['lim'],[round(v,2) for v in o[1]['E']],[q[1] for q in g])
