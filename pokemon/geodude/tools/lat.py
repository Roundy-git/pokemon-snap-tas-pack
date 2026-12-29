from bot import *
import shutil
c=float(sys.argv[1]); e=Emu('/tmp/w/snap.z64','l%d'%int(c*100)); shutil.copy('/tmp/w/emu/run_ra/state/r01600.st',e.R+'state/'); L=[]; M=0x80366BA4
def cb(e):
    if e.f==4: e.load('r01600.st'); return
    if e.f<8: return
    e.wr(M+4,struct.pack('>f',c)); S=snap(e); bi=e.w(0x80366BAC); L.append((e.w(0x80040CF4),e.w(bi),e.rf(M),e.rf(M+4),S['eye'],b.view(S)))
    if e.f>=640: e.stop()
b=Bot(e)
e.run(cb); pickle.dump(L,open('/tmp/w/lat_%d.p'%int(c*100),'wb'))
for l in L[250::25]: print(l[0],l[1],round(l[2],4),round(l[3],3),[round(x,1) for x in l[4]],[round(x,3) for x in l[5]])
