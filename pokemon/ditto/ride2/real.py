from sr import *; from lib import *; from search import *
import math
def scene(z,dt=0):
    M=[]
    for v in z.v:
        if v.st!=EAT or not v.ty or not 56<=v.at<=67: return None
        M.append(dict(id=132,anim=7,time=round(round(v.at*5)/5,1),pose=14,pos=(v.x,v.y,v.z),yaw=v.yaw))
    return M
def at_of(e,y,p): c=math.cos(p); return (e[0]+20*math.sin(y)*c,e[1]+20*math.sin(p),e[2]+20*math.cos(y)*c)
def pic(z,floor=0):
    M=scene(z)
    if M is None: return (0,)
    e=tuple(z.c.eye); b=(0,)
    for k in range(3):
        m_=[M[k]]+[M[j] for j in range(3) if j!=k]; s,m=compose('cave',z.c.blk,m_,e); r=best_aim(s,m,e,top=1,floor=b[0])
        if r[0]>b[0]: b=tuple(r)+(k,)
    return b
