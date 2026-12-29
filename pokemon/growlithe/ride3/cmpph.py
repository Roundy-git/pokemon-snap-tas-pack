from aim import *
from ph import meta
tag=sys.argv[1]; X=pickle.load(open('PH_%s.p'%tag,'rb')); w=wb(open('st/w_%s.wb'%tag,'rb').read()); back=int(open('st/back_%s'%tag).read()); w.nrand=0
rec=X[0][0]; e,at,*_=view_of(rec); print('game eye',e,'aim',at-e)
for m in mons_of(rec): print('  ',m['anim'],round(m['time'],1),[round(q,1) for q in m['pos']],round(m['yaw'],2),m['pose'])
z=cpw(w)
for t in range(back+1):
    if t>=back-3: print(t,[round(q,1) for q in z.c.eye],[(v.an,round(v.at,1),round(v.x,1),round(v.z,1),round(v.yaw,2)) for v in z.v])
    wstep(z,0x2000 if t>5 else 0,0,0)
# simulator on the game's own record
M=mons_of(rec); s,m=compose('volcano',5,[dict(id=58,anim=q['anim'],time=float(rt(q['anim'],q['time'])),pose=q['pose'],pos=q['pos'],yaw=q['yaw']) for q in M],tuple(map(float,e))); r=fast(s,e,at,m); print('sim on the record',r.total,r.clr[:3],r.tot[:3])
