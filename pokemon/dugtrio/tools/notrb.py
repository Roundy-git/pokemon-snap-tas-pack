# ride with no turbo. args tag, C button, mt to press it
from bot import *; import shutil
tag,cb_,pm,TL=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); e=Emu('/tmp/w/snap.z64','nt'+tag); shutil.copy('/tmp/w/tn14.st',e.R+'state/'); M=0x80366BA4; L=[]; st=dict(p=None,t0=time.time()); b=Bot(e)
def cb(e):
    if e.f==2: e.load('tn14.st')
    if e.f<6: return
    k=e.w(M+8); mt=(e.w(k) if k>>24==0x80 else -9)+e.rf(M); v=0; S=snap(e)
    if cb_ and st['p'] is None and mt>pm: st['p']=e.f
    if st['p'] and e.f<st['p']+3: v=cb_
    e.btn.value=v; d=[(x['t'],hex(x['ud'][32])) for x in S['p'] if x['id']==50 and not x['flags']&1]
    L.append((e.f,mt,e.rf(M+4),b.view(S)[0],S['eye'],d))
    if e.f in(700,1100) : e.save('nt%s_%d.st'%(tag,e.f))
    if mt>=3.95 or time.time()-st['t0']>TL: e.stop()
e.run(cb); pickle.dump(L,open('/tmp/w/nt%s.p'%tag,'wb'))
last=0
for l in L:
    if int(l[1]*10)!=last: last=int(l[1]*10); print(l[0],round(l[1],3),round(l[2],3),round(l[3],2),[round(x) for x in l[4]],l[5])
