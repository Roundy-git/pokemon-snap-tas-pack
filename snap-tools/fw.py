from c2 import *
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); st={}
def cb(e):
    e.btn.value=0
    if e.f==5: e.load('prespawn.st')
    if e.f<8: return
    m=[p for p in pokes(e) if p['id']==52 and p['P']]
    if 'n' not in st:
        if any(abs(p['P'][1]-323)<2 for p in m): st['n']=e.f
        return
    n=e.f-st['n']; c=e.w(0x80382C30)
    if n%4==0 and n>=8: e.shot(f'/tmp/w/fw/{n:03d}.png'); st.setdefault('x',{})[n]=(e.rf(c+0x3c),e.rf(c+0x44))
    if n>400: pickle.dump(st,open('/tmp/w/fw/x.p','wb')); e.stop()
e.run(cb)
