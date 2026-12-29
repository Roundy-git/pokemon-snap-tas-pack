import sys,os,math,pickle,time; sys.path[:0]=['/srv/sim/s','/srv/bz/score']; os.environ.setdefault('SNAPSIM_CACHE','/srv/sim/cache')
from cart import *; import lib; from lib import *; from search import *
co=course('river'); GL=C.CDLL('/srv/bu/gr.so'); GL.grd.argtypes=[C.c_void_p,C.c_int,C.c_float,C.c_float,C.c_void_p]
co.start()
def grd(b,x,z): h=F(); r=GL.grd(co.c,b,x,z,C.byref(h)); return r,h.value
import re
EY=eval('['+re.search(r'\{(.*)\}',open('/srv/bb/ey.h').read()).group(1)+']')
if not os.path.exists('/srv/bu/road.npy'): np.save('/srv/bu/road.npy',co.road(1,7,2))
RD=np.load('/srv/bu/road.npy')
CELLS=[]
_T={}; _ter=lib.terrain
def setcells(L):
    CELLS[:]=[tuple(c) for c in L]; lib.terrains([('river',1,c) for c in CELLS])
def ter(l,b,e):
    c=min(CELLS,key=lambda c:math.dist(c,e))
    if c not in _T: _T[c]=_ter(l,b,c)
    return _T[c]
lib.terrain=ter
