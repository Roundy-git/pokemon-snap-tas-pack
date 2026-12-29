import sys,time,pickle,os; sys.path.insert(0,'/tmp/w/emu'); sys.path.insert(1,'/tmp/w')
from emu import *
import pg
st=sys.argv[1]; N=int(sys.argv[2]); btn=int(sys.argv[3],0) if len(sys.argv)>3 else 0
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64',tag='a'); log=[]; t0=time.time()
def cb(e):
    if e.f==5: e.load(st)
    if e.f>8:
        e.btn.value=btn
        c=e.w(0x80382C30)
        if c>>24==0x80: log.append((e.f,pg.tick(e),e.rd(0x80366BA4,16).hex(),pg.cam(e),pg.pokes(e,(16,52,1006))))
    if e.f==N-60: e.save(os.environ.get('SV','end.st'))
    if e.f>=N+3 or time.time()-t0>58: pickle.dump(log,open('/tmp/w/gr_%s.p'%st,'wb')); e.stop()
e.run(cb); print(e.f,time.time()-t0)
