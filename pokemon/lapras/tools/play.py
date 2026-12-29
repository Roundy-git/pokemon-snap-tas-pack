# replay candidates from p3.State with R tap + smooth aim. args: candidate pickle [(key,yaw,pitch,predicted)], tag
from ride import *
W='/srv/bz/w/'; C,out=pickle.load(open(sys.argv[1],'rb')),sys.argv[2]; O={}
for f in __import__('glob').glob('/srv/lp/rt2_t[0-9].p'): O.update(pickle.load(open(f,'rb')))
def base(rec): v=struct.unpack('>6f',rec[8:32]); d=[v[3+i]-v[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
def t5(p): return min(struct.unpack('>f',p[0x24+24*i:0x28+24*i])[0] for i in range(12) if struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19==131)
r=Ride('p'+out,W+'p3.State'); e=r.e; Z=[]; NC={}
def split(n):
    if n==0: return 0,0
    if abs(n)>=30: a=n//2; return a,n-a
    return (16 if n>0 else -16)+n,(-16 if n>0 else 16)
cam=lambda: dict(eye=[e.rf(e.w(0x80382C30)+0x3c+4*i) for i in range(3)],at=[e.rf(e.w(0x80382C30)+0x48+4*i) for i in range(3)])
def ride(key,N,T):
    s0,n,d,j=key; e.load(W+'p3.State'); e.c={}; r.X=None; r.idx(); r.sx=r.sy=0; r.log=[]; trim=0
    def st(x=0,y=0,tg=None):
        l=r.ls(); b='Z R' if s0<=l<s0+n else 'Z'
        if tg: r.step(b,tg,vmax=40,slew=2)
        else: e.step(b,x,y); r.log.append((b,x,y)); r.idx(); r.sx=r.sy=0
    while len(r.log)<N:
        l=r.ls()
        if T is None or l<6460 or 6690<=l<6700: st()
        elif l<6690: r.S=cam(); st(tg=T)
        elif trim<4:
            r.S=cam(); cy,cp=r.B.view(r.S); a=split(round(-wrap(T[0]-cy)/KY)); b=split(round((T[1]-cp)/KP)); trim+=1
            st(a[0],b[0]); st(a[1],b[1]); [st() for _ in range(5)]
        else: st()
    for _ in range(3): r.step('Z A')
    for _ in range(6): r.step('Z')
    return e.rd(0x800B0598+0x3a0*2,0x3a0)
for key,yaw,pit,pred in C:
    ref=O[key[:3]][key[3]]
    if key not in NC:
        N=318
        for _ in range(12):
            p=ride(key,N,None); dt=t5(ref)-t5(p); same=p[8:20]==ref[8:20]
            if dt==0 and same: NC[key]=N; break
            N+=round(dt*2*1.02) if abs(dt)>=1 else (1 if dt>0 or (dt==0 and struct.unpack('>f',ref[8:12])[0]>struct.unpack('>f',p[8:12])[0]) else -1)
        print('N',key,N,key in NC,flush=True)
        if key not in NC: continue
    G=(yaw,pit); T=G
    N=NC[key]; good=0
    for ps in range(12):
        rec=ride(key,N,T); f=base(rec); er=(wrap(G[0]-f[0]),G[1]-f[1]); ok=rec[8:20]==ref[8:20] and t5(rec)==t5(ref)
        x=[struct.unpack('>f',p[8:12])[0] for p in (rec,ref)]; Z.append((key,rec,list(r.log),list(r.X),er,pred,ok)); print(key,pred,N,[round(v,5) for v in er],ok,[round(v,1) for v in x],t5(rec),t5(ref),flush=True); pickle.dump(Z,open('/srv/lp/play_%s.p'%out,'wb'))
        if ok and abs(er[0])<.0001 and abs(er[1])<.00006: break
        T=(T[0]+er[0],T[1]+er[1])
        if not ok: N+= -1 if (x[0]>x[1] or t5(rec)>t5(ref)) else 1
e.close()
