import sys; sys.path.insert(0,'/tmp/w/emu')
import struct,math,numpy as np
from oracle import prun
B0=open('/tmp/w/bz/ph0.bin','rb').read()
AI=dict(move=0,idle=1,pulse=2,run=3,hit=4,react=5); PID=dict(hit=33,react=34)
def photo(eye,yaw,pit,M,hdr=None,extra=()):
    """M: list of (anim,t,x,y,z,yaw)"""
    at=[eye[0]+20*math.cos(pit)*math.sin(yaw),eye[1]+20*math.sin(pit),eye[2]+20*math.cos(pit)*math.cos(yaw)]
    b=bytearray(B0); b[8:32]=struct.pack('>6f',*eye,*at)
    ent=[struct.pack('>I5f',(81<<19)|(AI[a]<<13)|(PID.get(a,0)),t,x,y,z,w) for a,t,x,y,z,w in M]+list(extra)
    ent+=[bytes.fromhex('fff82000')+struct.pack('>5f',100,0,0,0,0)]*(12-len(ent)); b[0x20:0x140]=b''.join(ent)
    for i in range(6): b[0x140+16*i:0x150+16*i]=bytes.fromhex('ff00000000000000')+bytes(8)
    return bytes(b)
