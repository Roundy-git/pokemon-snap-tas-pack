# no-stick knock: C-left at cl, B at T, from v600.st
from lt import *
cl,T,bt=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3],0); tag='kc%d_%d'%(cl,T); e=mk(tag,'v600.st'); R=dict(d='-',ev=0)
def cb(e):
    if e.f==2: e.load('v600.st')
    if e.f<8: return
    S=lsnap(e); c=S['p'].get(5); b=0
    if cl<=e.f<cl+2: b|=0x200
    if T<=e.f<T+3: b|=bt
    if e.f==T: R['v']=[round(x) for x in view(S)]; R['c']=c and [round(x) for x in c['P']]; R['eye']=[round(x) for x in S['eye']]
    if c and hex(c['an'])[-4:]=='2130' and R['d']=='-': R['d']=(e.f,[round(x) for x in c['P']])
    if 6 in S['p'] and not R['ev']: R['ev']=e.f; e.save('/tmp/w/%s.st'%tag) if 0 else None
    e.btn.value=b
    if e.f>T+110: e.stop()
e.run(cb); print('KC',cl,T,hex(bt),R)
