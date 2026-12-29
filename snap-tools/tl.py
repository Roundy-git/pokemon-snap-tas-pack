# timeline from course start. args: tag, list of [f_after_start, button] C presses
from c2 import *; import json
tag=sys.argv[1]; ev=json.loads(sys.argv[2]); A=0x80
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); L=[]; st=dict(f0=None,sp=None); t0=time.time()
def cb(e):
    e.btn.value=0
    if e.f==5: e.load('oak.st')
    for f in(20,170,320,420):
        if f<=e.f<f+4: e.btn.value=A
    if e.f<450: return
    c=e.w(0x80382C30)
    if c>>24!=0x80: return
    x=e.rf(c+0x3c); z=e.rf(c+0x44)
    if st['f0'] is None:
        if L and x!=L[-1][1]: st['f0']=e.f; print('start moving f',e.f,x,z)
    else:
        k=e.f-st['f0']
        for f,b in ev:
            if f<=k<f+3: e.btn.value=b
    ps=pokes(e); m=[p for p in ps if p['P'] and p['id']==52]
    m2=[p for p in m if hex(p['obj'])[-5:]=='04830']
    L.append((e.f,x,z,[(hex(p['obj'])[-5:],[round(q) for q in p['P']],round(p['t'],2)) for p in m]))
    if m and st['sp'] is None or (m2 and not st.get('m2')):
        if m2: st['m2']=1
        st['sp']=1; print('spawn k',e.f-(st['f0'] or 0),round(x),round(z),L[-1][3])
    if time.time()-t0>70 or e.f>2600: pickle.dump((st,L),open(f'/tmp/w/tl_{tag}.p','wb')); e.stop()
e.run(cb); print(len(L),L[-1][:3],L[-1][3])
