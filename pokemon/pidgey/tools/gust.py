import sys,time,pickle,os,math; sys.path.insert(0,'/tmp/w/emu'); sys.path.insert(1,'/tmp/w')
from emu import *; import pg; from bot import Bot,wrap
from c2 import snap
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64',tag='a'); B=Bot(e); out=[]; st={}
def cb(e):
    if e.f==5: e.load('g1.st'); st['ph']=None
    if e.f<760: return
    if e.f==770: st['ph']=e.rd(pg.PH,6*0x3a0)
    S=snap(e); P=[p for p in S['p'] if p['id']==16 and p['ud'][0x22]==1]; v=0
    T=P[0]['P'] if P else None
    tgt=[(-611,690,722),(-640,755,600)][int(sys.argv[1])]
    E=S['eye']; d=[tgt[i]-E[i] for i in range(3)]
    ty=math.atan2(d[0],d[2]); tp=math.atan2(d[1],math.hypot(d[0],d[2]))
    v,ey,ep=B.aim(S,ty,tp,gain=170 if e.f<855 else 60)
    if e.f>845: v|=0x20
    if e.f in (875,885,889,890,894,895,900,901,905,906,912,913): v|=0x80
    e.btn.value=v
    out.append((e.f,E,ey,ep,[(p['P'],p['t'],hex(p['ud'][0xf4//4]),p['ud'][0x10c//4]&0xffff) for p in P]))
    if e.f in(860,890,900): e.shot('/tmp/w/gu%d_%s.png'%(e.f,sys.argv[1]))
    if e.f==935: st['ph2']=e.rd(pg.PH,14*0x3a0); pickle.dump((out,st),open('/tmp/w/gust%s.p'%sys.argv[1],'wb')); e.stop()
e.run(cb)
