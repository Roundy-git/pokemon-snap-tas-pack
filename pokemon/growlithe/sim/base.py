import sys,os; sys.path[:0]=['/srv/sim/s','/srv/bz/score']
from cart import *; from lib import *; from search import *
import numpy as np
NAME={0:'idle',1:'roar',2:'walk',3:'run',4:'hit',5:'eat',6:'shake',7:'jump'}
LEN={0:140,1:36,2:24,3:40,4:90,5:120,6:90,7:55}
G=lambda an,t,pos,yaw:dict(id=58,anim=an,time=float(t),pos=tuple(pos),yaw=float(yaw),pose=7 if an==6 else 0,spec=0)
_g=C.CDLL('/srv/g/gr.so')
BAD={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
_co=None
def gnd(xz,b=5):
    global _co
    if _co is None: _co=course('volcano'); _co.start()
    xz=np.ascontiguousarray(xz,np.float32).reshape(-1,2); h=np.zeros(len(xz),np.float32); t=np.zeros(len(xz),np.uint32); _g.gmap(_co.c,b,len(xz),xz.ctypes.data_as(C.c_void_p),h.ctypes.data_as(C.c_void_p),t.ctypes.data_as(C.c_void_p)); return h,t
