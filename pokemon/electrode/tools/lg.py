import json; from bot import *; import shutil
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/')
M=0x80366BA4; L=[]; BL=[0]; st={}
def cb(e):
    if e.f==2: e.load(a['load']); return
    if e.f<5: return
    v=0
    for f,n,k in a.get('sched',[]):
        if f<=e.f<f+n: v|=k
    e.btn.value=v
    for k,n in a.get('save',{}).items():
        if e.f==int(k): e.save(n)
    if a.get('shot') and e.f%a['shot']==0: e.shot('/tmp/w/sh/%s_%05d.png'%(tag,e.f))
    S=snap(e); b=e.w(M+8); k=e.w(b) if b>>24==0x80 else -1
    L.append((e.f,k,e.rf(M),e.rf(M+4),S['eye'],S['at'],[(p['id'],hex(p['obj']),[round(x,2) for x in p['P']],round(p['Y'] or 0,3),hex(p['ud'][32]),round(p['t'],2),p['flags']) for p in S['p'] if p['id'] in(101,14,125,25)],[e.w(M+4*i) for i in range(16)]))
    if e.f>=a['end']: e.stop()
e.run(cb); pickle.dump(L,open('/tmp/w/%s.lg'%tag,'wb'))
