import sys; sys.path[:0]=['/tmp/w/emu','/srv/lp']
from oracle import *; import math
D=open('/tmp/w/ph0.bin','rb').read(); G=[D[i*0x3a0:(i+1)*0x3a0] for i in range(4)]
def ents(p): return [(struct.unpack('>I',p[0x20+24*k:0x24+24*k])[0],*struct.unpack('>5f',p[0x24+24*k:0x38+24*k])) for k in range(12)]
F5=None
LP={}
for i in (2,3):
    E=[x for x in ents(G[i]) if x[0]>>19==131]; LP[5+(i-2)]=E   # block5 / block6 coords
END=ents(G[3])[4]
def mk(blk,eye,at,ls):
    """ls: list of (index of lapras: 0 front,1 right(3),2 left(4), t)"""
    p=G[blk-3]; p=setf(p,8,*eye,*at); q=p[:0x20]; n=0
    for k,t in ls: e=LP[blk][k]; q+=struct.pack('>I5f',e[0],t,*e[2:]); n+=1
    q+=struct.pack('>i5f',-1,0,0,0,0,0)*(12-n); return q+p[0x20+24*12:]
def aim(eye,yaw,pit): return (eye[0]+20*math.cos(pit)*math.sin(yaw),eye[1]+20*math.sin(pit),eye[2]+20*math.cos(pit)*math.cos(yaw))
