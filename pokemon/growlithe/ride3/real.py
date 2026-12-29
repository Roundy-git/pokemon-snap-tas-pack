from sr import *; from lib import *; from search import *
import math
STEP={0:7,1:3,2:4,3:4,4:3,5:3,6:2,7:3}; LEN={0:140,1:36,2:24,3:40,4:90,5:120,6:90,7:55}; FINE=False
def rt(an,t): st=STEP[an]; return min(LEN[an]//st*st,int(round(max(t,0)/st))*st)
def scene(z,dt=0): return [dict(id=58,anim=v.an,time=float(rt(v.an,v.at)),pose=7 if v.an==6 else 0,pos=(v.x,v.y,v.z),yaw=v.yaw) for v in z.v]
def at_of(e,y,p): c=math.cos(p); return (e[0]+20*math.sin(y)*c,e[1]+20*math.sin(p),e[2]+20*math.cos(y)*c)
def pic(z,floor=0):
    M=scene(z)
    if M is None: return (0,)
    e=tuple(z.c.eye); b=(0,)
    for k in range(3):
        m_=[M[k]]+[M[j] for j in range(3) if j!=k]; s,m=compose('volcano',z.c.blk,m_,e); r=best_aim(s,m,e,top=1,floor=b[0])
        if r[0]>b[0]: b=tuple(r)+(k,)
    return b
