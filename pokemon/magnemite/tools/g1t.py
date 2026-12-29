from sg2 import *
import glob,numpy as np
w=int(sys.argv[1]); P=[]
o=dict(OP,fc=False,way=2,T0=8,TW0=110,TW=130)
for f in glob.glob('p9_c2_[23]_3*.p'):
    na=int(f.split('_')[2]); P+=[(v,)+tuple(o9.decaw(None,q,na,o)[0][:3]) for v,q in pickle.load(open(f,'rb')) if v>4950]
P.sort(key=lambda r:-r[0]); U=[]
for r in P:
    if all(abs(r[1]-u[1])>1 or abs(r[2]-u[2])>.02 for u in U): U.append(r)
U=U[:30]
if w==0: print(len(P),len(U),[(int(u[0]),u[1],round(float(u[2]),2),round(float(u[3]),2)) for u in U])
c=Run('g1t%d'%w,'c2'); e=c.e; n0=len(c.log); L0=list(c.log); xy=(c.x,c.y); base=S+'c2.State'
import time; t0=time.time()
for j,(v,t,y,p) in enumerate(U):
    if j%3!=w or time.time()-t0>75: continue
    e.load(base); c.log=list(L0); c.x,c.y=xy
    while len(c.log)-n0<t: c.trk(y,p)
    cr=cross(e); c.step('A',c.x,c.y); last=None
    while True:
        c.trk(1.95,-.16,mx=60,dead=.012); n=len(c.log)-n0; it=items(e)
        if len(it)>=2 and it[-1]['pos']==last and it[-1]['pos'][1]<30 or n>t+70: break
        last=it[-1]['pos'] if len(it)>=2 else None
    sc=scene(e,0,(last[0],last[2])); nm='g%d'%j; c.keep(nm); pickle.dump(sc,open(W+nm+'.sc','wb')); print(nm,'t',t,'aim',round(float(y),3),round(float(p),3),'got',[round(q,3) for q in cr[:2]],'n',n,'rest',last,'p c',round(sc[0][0],4),round(sc[0][1],3),flush=True)
e.close()
