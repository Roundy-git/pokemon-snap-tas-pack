import sys; sys.path[:0]=['/tmp/w/bz','/tmp/mg']; import os; os.chdir('/tmp/mg')
from ctl import *
import o9
from o9 import Sc,anneal,show,ev,OP
o9.terrain(False); W='/tmp/w/bz/'
def scene(e,lead,tgt=None):
    s=st(e); r=raw(e); S0=[]; cr=cross(e)
    pos={i:getpos(e,m) for i,m in r.items()}
    for i in(1,2,3):
        m=r[i]; x,y,z=pos[i]; a=AN.get(e.w(m['ud']+128),'?'); t=e.rf(m['o']+0x4c); stt={'idle':0,'move':1,'run':2,'react':3,'hit':0}.get(a,0); ax=az=0
        if tgt and stt in(1,2,3): ax,az=tgt
        if a=='pulse' and lead>=0 and i-1!=lead: stt=4
        if lead>=0 and i-1!=lead:
            L=pos[lead+1]
            if math.hypot(x-L[0],z-L[2])<8 and y>L[1]+60: stt=5
        S0.append([x,z,e.rf(m['rot']+12),{'move':0,'idle':1,'pulse':2,'run':3,'hit':4,'react':5}.get(a,1),t,stt,ax,az])
    return ((s['p'],s['c'],s['yaw'],wrap(cr[0]-s['yaw'])),S0,lead)
class Run(Ctl):
    def __init__(s,tag,name):
        e=Biz(tag); e.load(S+name+'.State'); super().__init__(e); s.log=pickle.load(open(W+name+'.log','rb')); s.x,s.y=s.log[-1][1:]
    def keep(s,name): s.e.save(S+name+'.State'); pickle.dump(s.log,open(W+name+'.log','wb'))
