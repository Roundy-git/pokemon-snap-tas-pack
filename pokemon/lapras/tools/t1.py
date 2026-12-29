import sys,time; sys.path[:0]=['/tmp/w/emu','/srv/lp']
import shutil,os
if len(sys.argv)>2: os.environ['NULLV']='1'
from emun import *
tag=sys.argv[1]; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/lab.st',e.R+'state/'); t0=time.time(); A=0x80
d=np.frombuffer(open('/tmp/w/save.fla','rb').read(),'>u4').astype('<u4').tobytes()
for n in ['Pokemon Snap (U) [!].fla','POKEMON SNAP.fla']: open(e.R+'save/'+n,'wb').write(d)
def cb(e):
    if e.f==2: e.load('lab.st')
    b=0
    if e.f>20 and e.f%30<3 and e.f<700: b=A
    e.btn.value=b
    if e.f%60==0: print(e.f,round(time.time()-t0,2),hex(e.w(0x80040F40)),e.w(0x80040CF4),e.w(0x80040CF8),hex(e.w(0x80366BAC)),flush=True); 
    if e.f%60==0 and not os.environ.get('NULLV'): e.shot('/tmp/w/sh/t_%d.png'%e.f)
    if e.f>1000: e.stop()
e.run(cb)
