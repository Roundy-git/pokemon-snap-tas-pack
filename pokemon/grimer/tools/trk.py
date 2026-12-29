import sys,json,shutil,pickle; from emu import *; from c2 import *
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); log=[]
def cb(e):
    if e.f==2: shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); e.load(a['load'])
    b=0
    for f,n,k in a.get('sched',[]):
        if f<=e.f<f+n: b|=k
    e.btn.value=b
    if e.f>5 and e.f%2==0: log.append(snap(e))
    if e.f in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    if e.f>=a['end']: e.stop()
e.run(cb); pickle.dump(log,open(f'/tmp/w/{tag}.lg','wb'))
last=None
for s in log:
    g=[(p['id'],p['obj'],[round(v) for v in p['P']],p['flags']&1) for p in s['p'] if p['id'] in(88,89)]
    if s['f']%120==0 or s['blk']!=last: print(s['f'],s['blk'],[round(x) for x in s['eye']],g)
    last=s['blk']
