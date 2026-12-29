from p3 import *
import pickle
# photos at several moments from a zoom state, raw bytes kept
v=sys.argv[1]; Y,Pi=float(sys.argv[2]),float(sys.argv[3]); ts=eval(sys.argv[4]); e=Biz('f1'+v,secs=68); r=R(e,'Q'+v); am=Aim(sl=10,lim=70); k=0
def adv(t):
    global k
    while r.t()<t:
        aa=ang(e); k+=1; x=y=0
        if k>10: x,y=am.go(wrap(Y-aa[0]),Pi-aa[1],True)
        r.st('Z',x,y)
adv(ts[0]); out=[]
e.save('/srv/bz/w/F%s.State'%v); lg=list(e.log)
for t in ts:
    e.load('/srv/bz/w/F%s.State'%v); e.c={}; e.log=list(lg); 
    while r.t()<t: r.st('Z')
    r.st('Z A'); r.st('Z A'); [r.st('Z') for _ in range(14)]; ph=e.rd(0x800B0598,0x3a0); i=photo_info(ph); out.append((t,ph,list(e.log))); print(v,t,round(i['yaw'],3),round(i['pit'],3),[round(q,1) for q in i['E']],i['g'],flush=True)
pickle.dump(out,open('/srv/bz/j/f1%s.p'%v,'wb')); e.close()
