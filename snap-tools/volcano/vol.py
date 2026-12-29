import sys,json,time,pickle; from emu import *; from c2 import pos,pokes,snap
# deterministic schedule runner that logs rng index and objects
S=0x80040F40; A,C=0x343FD,0x269EC3
class Idx:
    def __init__(s): s.v=1; s.i=0
    def to(s,x):
        n=0
        while s.v!=x and n<3000000: s.v=(s.v*A+C)&0xffffffff; n+=1
        s.i+=n; return n
def go(a):
    tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag,video=a.get('video',1)); X=Idx(); log=[]; t0=time.time(); last=[1]
    os.makedirs('/tmp/w/sh',exist_ok=True)
    if a.get('coldsave',1):
        d=np.frombuffer(open('/tmp/w/roundy_save.fla','rb').read(),'>u4').astype('<u4').tobytes()
        for n in ['Pokemon Snap (U) [!].fla','POKEMON SNAP.fla']: open(e.R+'save/'+n,'wb').write(d)
    if a.get('idx'): X.i,X.v=a['idx']; last[0]=X.v
    def cb(e):
        if e.f==2 and a.get('load'):
            import shutil; shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); e.load(a['load'])
        b=0
        for f,n,k in a['sched']:
            if f<=e.f<f+n: b|=k
        e.btn.value=b
        s=e.w(S); n=0
        if e.f>4 and s!=last[0]: n=X.to(s); last[0]=s
        r=dict(f=e.f,n=n,i=X.i,cnt=e.w(0x80000318+0) if 0 else 0)
        if a.get('objs') and e.f>a['objs']:
            r['p']=[(p['id'],p['P'],p['Y'],p['ud'][0:0]) for p in pokes(e)]
        r['eye']=[e.rf(e.w(0x80382C30)+0x3c+4*i) for i in range(3)] if e.f>500 or a.get('idx') else None
        log.append(r)
        if e.f in a.get('shots',[]) or (a.get('every') and e.f%a['every']==0 and e.f>=a.get('from',0)): e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
        if str(e.f) in a.get('save',{}): e.save(a['save'][str(e.f)])
        if e.f>=a['end']: print(tag,'idx',X.i,hex(s),round(time.time()-t0,1),flush=True); e.stop()
    e.run(cb); pickle.dump(log,open(f'/tmp/w/{tag}.vp','wb')); return log
if __name__=='__main__': go(json.loads(sys.argv[1]))
