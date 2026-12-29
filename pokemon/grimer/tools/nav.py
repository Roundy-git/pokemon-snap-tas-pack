import sys,json; from emu import *; from c2 import *
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag)
import shutil
d=np.frombuffer(open('/tmp/w/roundy_save.fla','rb').read(),'>u4').astype('<u4').tobytes()
for n in ['Pokemon Snap (U) [!].fla','POKEMON SNAP.fla']: open(e.R+'save/'+n,'wb').write(d)
os.makedirs('/tmp/w/sh',exist_ok=True)
def cb(e):
    if e.f==2 and a.get('load'):
        shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); e.load(a['load'])
    b=0
    for f,n,k in a['sched']:
        if f<=e.f<f+n: b|=k
    e.btn.value=b
    if e.f in a.get('shots',[]) or (a.get('every') and e.f%a['every']==0): e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    if str(e.f) in a.get('save',{}): e.save(a['save'][str(e.f)])
    if e.f>=a['end']: e.stop()
e.run(cb)
