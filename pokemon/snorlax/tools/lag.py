# argv: tag cpo mode(vi|upd) seedxor ; replays run 1 from s4.st
from c2 import *; import math,pickle
tag,cpo,mode,seed=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]) if len(sys.argv)>4 else 0
import emu
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64',tag='a')
h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(cpo)))
REC='/tmp/w/rec.p'; rec=None if mode=='rec' else pickle.load(open(REC,'rb')); inp=dict((f,v) for f,v in pickle.load(open('/tmp/w/inp_v1.p','rb')))
base=[None]; log=[]; out=[]; u0=[None]
CNT=0x80040CF4
def cb(e):
    if e.f==5: e.load('s4.st')
    if e.f<8: return
    u=e.w(CNT)
    if u0[0] is None:
        u0[0]=u
        if seed: e.ww(0x80040F40,e.w(0x80040F40)^seed)
    r=u-u0[0]
    if mode in('rec','vi'): v=inp.get(e.f,0)
    else: 
        k=[x for x in rec if x<=r]; v=rec[max(k)] if k else 0
        if r>max(rec): v=0
    out.append((r,v)); e.btn.value=v
    S=snap(e); q=[q for q in S['p'] if q['id']==143]
    log.append((e.f,r,S['eye'][0],q[0]['t'] if q else None,q and hex(q[0]['ud'][32]),e.w(0x80040CF8)))
    if r>2*192 or e.f>900:
        ph=[p for p in[e.rd(0x800B0598+i*0x3a0,0x3a0) for i in range(2)] if 0<struct.unpack('>f',p[4:8])[0]<9000]
        if mode=='rec': pickle.dump(dict(out),open(REC,'wb'))
        pickle.dump((ph,log),open(f'/tmp/w/lag_{tag}.p','wb')); e.stop()
e.run(cb)
