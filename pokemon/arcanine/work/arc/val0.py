from ab import *
b=open('icy_ph.bin','rb').read()[:0x3a0]; e,at,l,bl,lk=view_of(b); M=mons_of(b); e=tuple(map(float,e))
t=time.time(); s,m=compose('volcano',5,M,e); r=fast(s,e,at,m); print('exact poses',r.total,list(r.clr)[:3],list(r.tot)[:3],round(time.time()-t))
m.lock=1; r=fast(s,e,at,m); print('lock',r.total)
M2=[dict(q,time=float(round(q['time']/STEP[q['anim']])*STEP[q['anim']])) for q in M]; s,m=compose('volcano',5,M2,e); r=fast(s,e,at,m); print('grid poses',r.total,list(r.clr)[:3],list(r.tot)[:3]); print('best aim same places',best_aim(s,m,e))
import math
for q in M: print(NAME[q['anim']],round(math.dist(q['pos'],e)), 'facing rel cam',round(math.degrees((q['yaw']-math.atan2(e[0]-q['pos'][0],e[2]-q['pos'][2])+math.pi)%(2*math.pi)-math.pi)))
s,m=compose('volcano',5,M,e); r=fast(s,e,at,m); print({k:(list(getattr(r,k))[:3] if hasattr(getattr(r,k),'__len__') else getattr(r,k)) for k,_ in r._fields_})
