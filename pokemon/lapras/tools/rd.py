# rd.py json: nullv ride. a: tag, load, sched [[f0,n,btn(+stick)]], holdR, end, cpo, save{f:name}
import sys,time,json,pickle,shutil,os; sys.path[:0]=['/tmp/w/emu','/srv/lp']
a=json.loads(sys.argv[1])
if not a.get('gfx'): os.environ['NULLV']='1'
from emun import *; from c2 import pokes; from idx import *; import ctypes as C
tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); t0=time.time(); M=0x80366BA4
if a.get('cpo'): h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(a['cpo'])))
X=dict(s=1,i=0); 
if a.get('idx'): X['i'],X['s']=a['idx']
MP={}; L=[]; pb=[None]; lap={}; ev=[]
def cb(e):
    if e.f==2: e.load(a['load'])
    if e.f<4: return
    if e.f==5 and a.get('seed'): e.ww(0x80040F40,a['seed']); X['s']=a['seed']; X['i']=a.get('i0',0)
    b=a.get('hold',0)
    for f,n,k in a.get('sched',[]):
        if f<=e.f<f+n: b|=k
    q0=e.w(M+8); mm=(e.w(q0)+e.rf(M)) if q0>>24==0x80 else 0
    for i,(m0,dl,n,k) in enumerate(a.get('mp',[])):
        if mm>=m0 and i not in MP: MP[i]=e.f+dl
        if i in MP and MP[i]<=e.f<MP[i]+n: b|=k
    for l0,ad,vl in a.get('poke',[]):
        if e.w(0x80040CF4)>=l0 and e.f>12: e.ww(ad,vl)
    for l0,l1,k in a.get('lb',[]):
        if l0<=e.w(0x80040CF4)<l1: b|=k
    e.btn.value=b
    s=e.w(0x80040F40)
    if s!=X['s']:
        k=walk(X['s'],s)
        X['i']=X['i']+k if k is not None else -10**9; X['s']=s
    q=e.w(M+8); blk=e.w(q) if q>>24==0x80 else None; ls=e.w(0x80040CF4)
    r=dict(hid=e.rf(0x803AE478),f=e.f,ls=ls,i=X['i'],s=s,mt=(blk or 0)+e.rf(M) if blk is not None else None)
    if blk is not None and blk!=pb[0]: ev.append(('blk',blk,e.f,ls,X['i'])); pb[0]=blk
    if blk is not None and (a.get('full') or e.f%3==0 or 1):
        o=e.w(0x8004A9E8+12); n=0
        while o and n<40:
            ud=e.w(o+0x58)
            if ud>>24==0x80 and e.w(ud)==131:
                bh=e.w(ud+0x88); vis=e.w(o+0x50)==0; cnt=e.w(ud+0x90); t=e.rf(o+0x4c)
                st=(vis,cnt>lap.get(bh,(0,0))[1])
                if bh not in lap or lap[bh][0]!=vis or cnt>lap[bh][1]: ev.append(('lap',bh,'vis' if vis else 'hid',e.f,ls,round((blk or 0)+e.rf(M),3),cnt))
                lap[bh]=(vis,cnt)
            o=e.w(o+4); n+=1
    if a.get('cam'): c=e.w(0x80382C30); r['cam']=[e.rf(c+0x3c+4*i) for i in range(6)]
    L.append(r)
    if str(e.f) in a.get('save',{}): e.save(a["save"][str(e.f)])
    if e.f in a.get('shots',[]) or (a.get('every') and e.f%a['every']==0): e.shot('/tmp/w/sh/%s_%05d.png'%(tag,e.f))
    for m0,ad,vl in a.get('mpoke',[]):
        if mm>=m0 and e.f>12: e.ww(ad,vl)
    if e.f>=a['end'] or (blk is None and e.f>600) or (blk or 0)>=a.get('blkend',7): e.stop()
e.run(cb); pickle.dump((L,ev),open('/tmp/w/rt/%s.p'%tag,'wb'))
if not a.get('quiet'):
    print('time',time.time()-t0,'frames',e.f)
    for x in ev: print(x)
