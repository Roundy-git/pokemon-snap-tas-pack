# rd.py STATE OUT cmds... : ride step by step.  A:x,z,wmin,wmax  B:mon,wmin,wmax  H:mon(apple hit) W:n   S:C,n,x,y,k,r,w (given action) c: camera only
from take2 import *
from ss import *
def ldb(b): w=W3(); C.memmove(C.byref(w),b,len(b)); return w
def sync(w,g,pr=1):
    of=OFFW[g.z.blk]; I=[t for t in g.items() if t['st']==1]; out=[]
    for x in range(8):
        t=w.it[x]
        if t.state!=1: continue
        c=[(sum(abs(p-q_) for p,q_ in zip((i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]),t.pos)),k) for k,i in enumerate(I) if i['id']==t.kind]
        if c and min(c)[0]<40:
            d,k=min(c); i=I[k]; dv=sum(abs(p-q_) for p,q_ in zip(i['v'],t.vel))
            if d>.05 and dv<8: t.pos[:]=(i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]); t.vel[:]=i['v']; out.append(('item',round(d,1),round(dv,2)))
    for i,(m,v) in enumerate(zip(g.mons((27,74)),w.v)):
        if i<3: ok=GA.get(m['ma'],-1)==v.an
        else: ok=m['an']==v.an
        if ok and abs(m['at']-v.at)<.02 or v.st==HID:
            d=math.hypot(m['x']-of[0]-v.x,m['z']-of[1]-v.z)
            if .02<d<30: out.append((NMN[i],round(d,2)))
            if d<30 and v.st!=HID: v.x=m['x']-of[0]; v.z=m['z']-of[1]; v.y=m['loc'][1]
            if d<30: v.yaw=m['yaw']
    if pr: print('   sync',out,flush=True)
    return w
GA={0x80141f80:10,0x80141060:11,0x80141660:12,0x80140ce0:13,0x80140720:14}
def hook(g):
    REC={}; f0=g.step
    def step(*a,**k):
        n=f0(*a,**k); REC[g.z.blk*100000+g.z.t]=(g.z.t,g.last,[(m['id'],m['an'],m['at'],m['loc'],m['yaw'],m['cx'],m['pd'],m['it'],m['tg'],m['hid'],m['ma']) for m in g.mons((27,74))],[(t['id'],t['st'],t['p']) for t in g.items()],g.shk); return n
    g.step=step; return REC
def dv(g,w):
    of=OFFW[g.z.blk]; o=[]
    for i,(m,v) in enumerate(zip(g.mons((27,74)),w.v)):
        a=GA.get(m['ma'],-1) if i<3 else m['an']; o.append('%s %s/%s at%.1f/%.1f d(%.1f,%.1f)'%(NMN[i],a,v.an,m['at'],v.at,m['x']-of[0]-v.x,m['z']-of[1]-v.z))
    return ' | '.join(o)
if __name__=='__main__':
    a,o=sys.argv[1:3]; g=G('rd'+o,300); g.load(a)
    try: w=ldb(open('st/%s.wb'%a,'rb').read())
    except FileNotFoundError: w=world(g.z)
    REC=hook(g); acts=[]
    for c in sys.argv[3:]:
        k,_,v=c.partition(':'); v=[float(x) for x in v.split(',')] if v and k!='Q' else v; z=cpw(w)
        if k=='A': d=thr(z,0xA3,tx=v[0],tz=v[1],wmin=int(v[2]),wmax=int(v[3]),cm=15,secs=4); print(d); a_=d[1]
        elif k=='B': d=thr(z,0xA2,mon=int(v[0]),wmin=int(v[1]),wmax=int(v[2]),cm=15,secs=4); print(d); a_=d[1]
        elif k=='W': a_=(0,0,0,0,0,0,int(v[0]))
        elif k=='Q': a_=None
        else: a_=tuple(int(x) for x in v)
        L=[tuple(u) for u in pickle.load(open(v,'rb'))] if k=='Q' else lst(w,[a_])[0]; t0=time.time(); ZE,i,note=feed(g,w,L,'rd'+o,25); acts.append(a_); w=ZE[i]; print(c,'steps',i,'of',len(L),'%.1fs'%(time.time()-t0),show(w)); print('   ',dv(g,w)); sync(w,g)
        if i<len(L): print(note[:40]); break
    g.save(o); open('st/%s.wb'%o,'wb').write(bytes(w)); pickle.dump((REC,acts),open(o+'.rec','wb')); g.e.close()
