from ctl import *; import ctl; from nt import inv,trace
k=int(sys.argv[1]); TC,TJ,TM,yt,pt,X2=eval(sys.argv[2])[k]; e=Biz('p%d'%k); f='/srv/bz/w/y6b_%d.State'%TC
if not os.path.exists(f):
    e.load('/srv/bz/w/y3a_0.State'); n0=len(e.log); trace(e,[(TC,'C_Right')],7470); e.save(f); pickle.dump(e.log[n0:],open('y6b_%d.p'%TC,'wb'))
e.load(f); n1=len(e.log); e.step(); ctl.OB=[p['obj'] for p in pokes(e) if p['id']==147 and abs(p['P'][0]+5568.9)<2][0]
v0=view(st(e))[0]; YJ=yt; PJ=eval(sys.argv[3])[k] if len(sys.argv)>3 else -.06
KN=[(7472,v0),(TJ-6,YJ),(TJ+4,YJ),(TM-14,yt),(TM+4,yt+.1),(TM+84,-.14)]; KP=[(7472,0.),(TJ-8,PJ),(TJ+4,PJ),(TM-14,pt),(TM+4,pt),(TM+70,.1)]
import numpy as np
yw=lambda T: None if T<7472 or TJ-4<T<TM+6 else float(np.interp(T,*zip(*KN)))
pi=lambda T: None if T<7472 else float(np.interp(T,*zip(*KP)))
ctl.GN=900; ctl.XO=(TJ-1,TM+6,X2); ctl.KD=2.5e-4/8*1.0; LL=[lite(e)]
def its():
    r=[]; p=e.w(0x803AF0A8); n=0
    while p>>24==0x80 and n<12:
        t=e.w(p+0x4c) if 0 else 0; w=e.w(p+0x48); tr=e.w(w+0x4c) if w>>24==0x80 else 0
        r.append((hex(p),e.w(p),[round(e.rf(tr+8+4*i),1) for i in range(3)] if tr>>24==0x80 else None)); p=e.w(p+4); n+=1
    return r
def cl(a): return [(y['T'],inv(x['s'],y['s'])) for x,y in zip(a,a[1:]) if x['s']!=y['s']]
LL+=drive(e,[(TJ,'A'),(TM,'A')],TM+8,yw,pi,cap=60,logfull=(7470,TM+6))
IT=[]
while e.w(0x80040CF4)<TM+36: LL+=drive(e,[],e.w(0x80040CF4)+2,None,None); IT.append((e.w(0x80040CF4),its()))

for x in LL:
    if 'eye' in x and x['T']<TM+2 and x['T']>=TM: print(k,'x',e.log[-1],'throw',x['T'],[round(q,1) for q in x['eye']],[round(q,3) for q in x['v']])
print(k,[(x['T'],round(x['v'][0],2)) for x in LL if 'v' in x and x['T']%6<2]); S=full(e); print(k,'calls',cl(LL),[d[1:] for d in S['dr']],S['oth'],flush=True)
print(k,"seedjunk",[hex(x["s"]) for x in LL if x["T"]>7580][:1])
if len(S['dr'])>1: pickle.dump(e.log[n1:],open('y6log_%d.p'%k,'wb')); e.save('/srv/bz/w/y6c_%d.State'%k)
L2=[LL[-1]]+drive(e,[],7732,yw,pi,cap=60); S=full(e); print(k,S['T'],'p%.4f'%(S['p']-6),[round(x,1) for x in S['eye']],[round(x,3) for x in view(S)],'n',sum(c[1] for c in cl(L2)),[d[1:] for d in S['dr']],S['oth'],'YAW',[round(math.degrees(e.rf(e.w(e.w(d[0]+0x48)+0x4c)+0x20))%360,1) for d in S['dr']]); e.close()
