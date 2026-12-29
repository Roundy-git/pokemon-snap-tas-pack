from c2 import *; import math,json
# argv: tag state list of flute frames, end
tag,st,fl,end=sys.argv[1],sys.argv[2],eval(sys.argv[3]),int(sys.argv[4])
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); prev=[None]; log=[]
def cb(e):
    if e.f==5: e.load(st)
    if e.f<10: return
    e.btn.value=0x400 if any(k<=e.f<k+4 for k in fl) else 0
    s=snap(e); q=[q for q in s['p'] if q['id']==143]
    if not q: return
    q=q[0]; E=s['eye']; an=hex(q['ud'][32]); log.append((e.f,E,q['P'],q['Y'],q['t'],an,q['ud']))
    if an!=prev[0] or e.f%40==0: print(e.f,round(s['T']),[round(x) for x in E],'P',[round(x) for x in q['P']],'yaw',round(q['Y'],3),'t',round(q['t'],2),an,flush=True)
    prev[0]=an
    if e.f>=end: pickle.dump(log,open(f'/tmp/w/fl_{tag}.p','wb')); e.stop()
e.run(cb)
