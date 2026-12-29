import json; from bot import *; import shutil
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/')
M=0x80366BA4; L=[]; B=Bot(e)
def cb(e):
    if e.f==2: e.load(a['load']); return
    if e.f<5: return
    S=snap(e); v=0; yaw=a['yaw']
    for f,n,k in a.get('sched',[]):
        if f<=e.f<f+n: v|=k
    if e.f>a['from']: w,ey,ep=B.aim(S,yaw,0.0); v|=w
    e.btn.value=v; b=e.w(M+8); k=e.w(b) if b>>24==0x80 else -1
    L.append((e.f,k,e.rf(M),e.rf(M+4),S['eye'],B.view(S)))
    if e.f>=a['end']: e.stop()
e.run(cb); pickle.dump(L,open('/tmp/w/%s.lk'%tag,'wb'))
for l in L[::25]: print(l[0],l[1],round(l[2],3),round(l[3],3),[round(x) for x in l[4]],[round(x,2) for x in l[5]])
