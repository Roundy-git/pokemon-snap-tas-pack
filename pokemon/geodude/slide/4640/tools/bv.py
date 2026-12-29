# where does the right Geodude end for different ball timings / aim points
from ms import *
ST={'d':'Nd150','g':'Ng150','h':'Nh150','i':'Ni150'}
v=sys.argv[1]; T0=time.time(); e=Biz('bv'+v,secs=80); d_=0; O=[]
for P in eval(sys.argv[2]):
    if time.time()-T0+d_>70: print('bv',v,'skip',P); continue
    t1=time.time(); r=RL(e,ST[P.get('st','d')]); sp=Sp(r,ks=('C_Left','C_Right')); sp.n+=P.get('n0',-3); sp.gap=P.get('g0',17); S=(5053+P.get('sx',0),20,-550+P.get('sz',0)); r.st(); bad=0
    while not sp.step(bear(r,S),4142+P.get('ts',210)):
        if r.t()>4395: bad=1; break
    if bad: print('bv',P,'none'); continue
    s=r.last; settle(r); tn(r); settle(r); dd=P.get('d',46); b=r.fire(WB,tmin=s+dd,tmax=s+dd+P.get('dx',16),tol=.012,O=P.get('OB',(0,0,0)))
    while r.t()<b+150: r.st()
    g=[q for q in geos(e) if hex(q['o'])[-5:]=='ed818' or 1]; g=[q for q in g if q['p'] and q['p'][2]>-1000 and q['p'][0]>4500]; O.append((P,s,b,[(q['p'],q['yaw']) for q in g])); d_=max(d_,time.time()-t1); print('bv',P,s,b-s,[(tuple(round(c) for c in q['p']),round(q['yaw'],2)) for q in g],r.th[-1][2:4],flush=True)
pickle.dump(O,open('j/bv%s.p'%v,'wb')); e.close()
