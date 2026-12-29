import sys,json,shutil
from emu import *
a=json.loads(sys.argv[1]); t=a['tag']; os.makedirs(E+f'run_{t}/state',exist_ok=True); shutil.copy(f'/tmp/w/rep.st',E+f'run_{t}/state/')
for f in ['Pokemon Snap (U) [!].fla','POKEMON SNAP.fla']: 
    os.makedirs(E+f'run_{t}/save',exist_ok=True); open(E+f'run_{t}/save/'+f,'wb').write(np.frombuffer(open('/tmp/w/roundy_save.fla','rb').read(),'>u4').astype('<u4').tobytes())
e=Emu('/tmp/w/snap.z64',t)
def cb(e):
    if e.f==4: e.load('rep.st')
    if e.f<10: return
    if e.f==a.get('patch'):
        s=open('/tmp/w/stub.bin','rb').read(); s+=b'\0'*(-len(s)%4); e.wr(0x80480000,s); e.wr(0x80500000,b'\0'*64)
        for x in(0x801dd404,0x801e22e0): print(hex(e.w(x))); e.ww(x,0x0c120000)
        e.save('p.st')
    if e.f==a.get('patch',-9)+3: e.load('p.st')
    v=0
    for f,k in a['s']:
        if f<=e.f<f+4: v|=k
    e.btn.value=v
    if e.f in a['shots']: e.shot(f'/tmp/w/sh/{t}_{e.f:05d}.png')
    if e.f==a['end']: print('flag',hex(e.w(0x80500000))); e.save(t+'.st')
    if e.f==a['end']+90: e.stop()
e.run(cb)
