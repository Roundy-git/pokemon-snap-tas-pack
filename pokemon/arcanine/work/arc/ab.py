import sys,os; os.environ.setdefault('SNAPSIM_CACHE','/srv/sim/s/cache'); sys.path[:0]=['/srv/sim/s','/srv/bz/score','/srv/arc']
from cart import *; from lib import *; from search import *
import numpy as np,math,random,pickle,time
NAME={0:'idle',1:'roar',2:'walk',3:'run',4:'hit',5:'eat',6:'shake',7:'jump'}
LEN={0:135,1:135,2:40,3:20,4:40,5:90,6:55,7:85}; STEP={0:5,1:5,2:4,3:2,4:2,5:3,6:1,7:5}
_g=C.CDLL('/srv/g/gr.so')
BAD={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
_co=None
def gnd(xz,b=5):
    global _co
    if _co is None: _co=course('volcano'); _co.start()
    xz=np.ascontiguousarray(xz,np.float32).reshape(-1,2); h=np.zeros(len(xz),np.float32); t=np.zeros(len(xz),np.uint32); _g.gmap(_co.c,b,len(xz),xz.ctypes.data_as(C.c_void_p),h.ctypes.data_as(C.c_void_p),t.ctypes.data_as(C.c_void_p)); return h,t
