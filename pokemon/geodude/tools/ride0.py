from bot import *
import shutil,json
tag=sys.argv[1]; st0=sys.argv[2]; end=int(sys.argv[3])
e=Emu('/tmp/w/snap.z64','r'+tag); shutil.copy('/tmp/w/'+st0,e.R+'state/'); M=0x80366BA4; L=[]
def cb(e):
    if e.f==4: e.load(st0); return
    if e.f<8: return
    if e.f%30==0:
        S=snap(e); bi=e.w(0x80366BAC)
        g=[(hex(p['obj'])[-5:],[round(x) for x in p['P']],round(p['Y'] or 0,2),round(p['t'],1),hex(p['ud'][1])) for p in S['p'] if p['id']==74 and p['P']]
        print(e.f,hex(bi),e.w(bi) if bi>>24==0x80 else bi,round(e.rf(M),3),round(e.rf(M+4),3),[round(x) for x in S['eye']],g,flush=True)
    if e.f%400==0: e.save('r%05d.st'%e.f)
    if e.f>=end: e.stop()
e.run(cb)
