# menu driver: python3 men.py json{load,sched,end,every,gfx,save}
import sys,json,shutil,os; sys.path[:0]=['/tmp/w/emu','/srv/lp']
a=json.loads(sys.argv[1])
if not a.get('gfx'): os.environ['NULLV']='1'
from emun import *; from idx import *
e=Emu('/tmp/w/snap.z64',a['tag'])
if a.get('load'): shutil.copy('/tmp/w/'+a['load'],e.R+'state/')
import ctypes as C
if a.get('cpo'): h=C.c_void_p(); e.core.ConfigOpenSection(b'Core',C.byref(h)); e.core.ConfigSetParameter(h,b'CountPerOp',1,C.byref(C.c_int(a['cpo'])))
X=dict(s=None,i=0); M=0x80366BA4
def cb(e):
    if a.get('load') and e.f==2: e.load(a['load'])
    if e.f<(4 if a.get('load') else 2): return
    if e.f==10 and a.get('i0'): e.ww(0x80040F40,adv(1,a['i0'])); X['s']=adv(1,a['i0']); X['i']=a['i0']
    b=0
    for f,n,k in a['sched']:
        if f<=e.f<f+n: b|=k
    e.btn.value=b; s=e.w(0x80040F40)
    if X['s'] is None: X['s']=s; X['i']=walk(1,s) if walk(1,s) is not None else -1; print('start',X['i'])
    if s!=X['s']:
        k=walk(X['s'],s); X['s']=s; X['i']=X['i']+k if k is not None else -10**9; print((e.f,e.w(0x80040CF4),X['i']),end=' ')
    if a.get('every') and e.f%a['every']==0: os.environ.get("NULLV") or e.shot('/tmp/w/sh/%s_%05d.png'%(a['tag'],e.f)); print('\n@%d ls%d'%(e.f,e.w(0x80040CF4)))
    if e.f in a.get('shots',[]): os.environ.get("NULLV") or e.shot('/tmp/w/sh/%s_%05d.png'%(a['tag'],e.f))
    if str(e.f) in a.get('save',{}): e.save(a['save'][str(e.f)])
    if e.f>=a['end']: e.stop()
e.run(cb)
