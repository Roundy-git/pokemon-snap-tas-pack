# Cave runner. args json: tag, load, flags(top bits poked into photo flags), R(hold dash), end, stopat{...}, saves by world position
import json,sys,pickle,time,shutil,struct
from emu import *; from c2 import pos,pokes
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/')
M=0x80366BA4; FL=0x8033E138; log=[]; seen={}; sv=list(a.get('savepos',[])); t0=time.time(); hold=dict(n=0); os.makedirs('/tmp/w/sh',exist_ok=True)
def prog():
    b=e.w(M+8); return (e.w(b) if b>>24==0x80 else -1)+e.rf(M)
def cb(e):
    if e.f==2: e.load(a['load'])
    if e.f<6: return
    p=prog(); b=0x1000 if (a.get('R') or p<a.get('Runtil',0)) else 0
    if a.get('flags') is not None and p<3: e.ww(FL,(e.w(FL)&0x3fffffff)|a['flags'])
    st=a.get('stall')
    if st and p>=st[0] and hold['n']<st[1]: hold['n']+=1; e.ww(0x80366BA4+0x24,0); e.ww(0x80366BA4+0x28,0); e.ww(0x80366BA4,hold.setdefault('t',e.w(0x80366BA4)))
    e.btn.value=b
    z=[(q['obj'],q['ud']) for q in ()]
    r=dict(f=e.f,p=p,P=[e.rf(M+12+4*i) for i in range(3)],fl=e.w(FL),z=[])
    for q in pokes(e):
        if q['id']==41:
            r['z'].append((q['obj'],q['ud'],q['P'],q['Y'],q['flags']))
    log.append(r)
    if sv and p>=sv[0][0]: e.save(sv[0][1]); print('saved',sv[0],e.f); sv.pop(0)
    if a.get('every') and e.f%a['every']==0: e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    if a.get('shotp') and p>=a['shotp'][0]: a['shotp'].pop(0); e.shot(f'/tmp/w/sh/{tag}_p{p:.4f}.png')
    if (p<0 and e.f>20) or e.f>=a.get('end',10**9) or p>=a.get('endp',99) or time.time()-t0>a.get('tmax',100): print(tag,'end f',e.f,'p',p,round(time.time()-t0)); e.stop()
e.run(cb); pickle.dump(log,open(f'/tmp/w/{tag}.cz','wb'))
