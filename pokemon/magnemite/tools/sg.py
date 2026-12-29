import sys; sys.path[:0]=['/tmp/w/bz','/tmp/mg']
from ctl import *
import o7
from o7 import Scene,go7,show,ev7,fly
o7.terrain(False)
def scene(e,lead=-1,rate=None):
    s=st(e); it=items(e); A=[q['pos'] for q in it if (q['w'][0]>>16)&0xff!=0xff]
    r=raw(e); S0=[]
    pos={i:getpos(e,m) for i,m in r.items()}; an={i:AN.get(e.w(m['ud']+128),'?') for i,m in r.items()}
    for i in(1,2,3):
        m=r[i]; x,y,z=pos[i]; yw=e.rf(m['rot']+12); a=an[i]; t=e.rf(m['o']+0x4c); stt={'idle':0,'move':1,'run':2,'react':3,'hit':0}.get(a,0); ax=az=0
        if A and stt in(1,2,3): ax,az=A[-1][0],A[-1][2]
        if a=='pulse' and lead>=0 and i-1!=lead: stt=4
        if lead>=0 and i-1!=lead:
            L=pos[lead+1]
            if math.hypot(x-L[0],z-L[2])<3 and y>L[1]+60: stt=5
        S0.append([x,z,yw,{'move':0,'idle':1,'pulse':2,'run':3,'hit':4,'react':5}.get(a,1),t,stt,ax,az])
    return Scene(s['p'],S0,lead,rate=rate or o7.RT),S0,s
