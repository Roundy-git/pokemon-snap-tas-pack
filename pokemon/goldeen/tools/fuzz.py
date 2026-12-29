import sys,random; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
tag=sys.argv[1]; which=int(sys.argv[2]); fid=[0x76,0x93,0x81][which]; states=[int(q) for q in sys.argv[3].split(',')]; N=int(sys.argv[4]); random.seed(tag)
import time; t0=time.time(); e=Biz('f'+tag,secs=290); e.step()
def pk8(a,v): e.ev('memory.write_u8(0x%x,%d)'%(a&0x7fffff,v)); e.c={}
P=0x802D2980
def fish():
    r=[];o=e.w(0x8004A9F4)
    while 0x80000000<=o<0x80800000 and len(r)<40:
        u=e.w(o+0x58)
        if 0x80000000<=u<0x80800000 and e.w(u) in(fid,fid<<16): r.append((o,e.w(o+0x50)&3))
        o=e.w(o+4)
    return r
tot=0
for s in states:
    if time.time()-t0>255: print('time up before',s); break
    e.load('/srv/bz/w/r%d.st'%s)
    for i in range(4): pk8(0x802D29B4+8*i,100 if i==which else 0)
    base={q[0] for q in fish()}; sp=0;pp=e.w(P);mx=0;mv=0;leak=0;stuck=0;run=0;dash=0;cb='';px=py=0;pauses=0;shots=0;ev=[]
    k=0
    while k<N:
        if k%40==0:
            dash=random.random()<.35; cb=random.choice(['','','','C_Left','C_Right','C_Down']) ; px=random.randint(-40,40)*(random.random()<.5); py=random.randint(-30,40)
        b=[]
        if dash: b.append('R')
        if cb and k%40<3: b.append(cb)
        if k%16<3: b.append('A')
        elif 8<=k%16<11: b.append('B')
        seq=[(' '.join(b),px if k%40<20 else 0,py if k%40<20 else 0)]
        r=random.random()
        if r<.004: seq=[('Start',0,0)]*2+[('',0,0)]*random.randint(8,30)+[('Start',0,0)]*2+[('',0,0)]*2; pauses+=1
        elif r<.007: seq=[('Z',0,0)]*20+[('Z A',0,0)]*3+[('Z',0,0)]*12+[('',0,0)]*8; shots+=1
        for q in seq:
            e.step(*q); k+=1; f=fish(); p=e.w(P)
            if p and p!=pp: sp+=1
            pp=p; it=[x for x in f if x[0] not in base]; vis=[x for x in f if not x[1]&1]
            if len(f)>mx: mx=len(f)
            if len(vis)>mv: mv=len(vis); 
            if which and len(vis)>1 and len(ev)<2 and run%20==5: ev.append(k); e.shot('/srv/bz/w/f%s_%d_%d.png'%(tag,s,k))
            if which==0 and len(f)>1: ev.append((k,f))
            run=run+1 if len(vis)>1 else 0
            if not p and any(not x[1]&1 for x in it): leak+=1
            if p and not f: stuck+=1
    tot+=sp
    print(hex(fid),'state',s,'spawned',sp,'placed',len(base),'max',mx,'max shown',mv,'shown w/o lock',leak,'lock but no fish',stuck,'pauses',pauses,'photos',shots,ev[:3],hex(e.w(0x80366BAC)),round(e.rf(0x80366BA4),2),flush=True)
print('total spawned',tot); e.close()
