from lib import *
e=open_('s1'); e.load(W+'st_917.State')
for f in range(917,1368): 
    e.step(*I0[f])
    if f==1340: e.save(W+'k1340.State')
d=25
for f in range(1368,1375+0): pass
e.load(W+'k1340.State')
for f in range(1341,1393-d): e.step(*I0[f])
for f in range(1393,1470): 
    e.step(*I0[f])
last={}
for k in range(330):
    m=mons(e)
    for b,q in m.items():
        if last.get(b)!=q['anim']: last[b]=q['anim']; print(desc(e))
    e.step()
e.close()
