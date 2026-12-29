import sys; sys.path.insert(0,'/tmp/w/emu')
from bot import *; import shutil
e=Emu('/tmp/w/snap.z64','ud'); shutil.copy('/tmp/w/t820.st',e.R+'state/')
def cb(e):
    if e.f==2: e.load('t820.st'); return
    if e.f<6: return
    for p in pokes(e):
        if p['id']==14:
            f=[struct.unpack('>f',struct.pack('>I',w))[0] for w in p['ud']]; print([round(x,2) for x in p['P']],p['Y'],{i:round(v,3) for i,v in enumerate(f) if .5<abs(v)<3000})
    e.stop()
e.run(cb)
