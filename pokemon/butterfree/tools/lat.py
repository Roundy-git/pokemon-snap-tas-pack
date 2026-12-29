import sys; sys.path[:0]=['/srv/bz','/srv/bz/bfw','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']; btn=sys.argv[1]; hold=sys.argv[2]; sys.argv=['x','1','1','40','/dev/null']
from opt import *; from biz import Biz
import time
from base import cam,cart
e=Biz('lat'+btn[-1]+hold,secs=60); e.step(); e.load('/srv/bz/w/bfR_b4.State'); e.step(); t0=time.time()
def sl():
    c=np.array(cam(e)[:3])+O; return min((np.linalg.norm((eye(s,l)-c)[[0,2]]),s,l) for s in np.arange(0,1500,6) for l in range(-120,121,4))
for i in range(520):
    if time.time()-t0>45: break
    b=btn if i in(4,) else ''
    if hold=='stall' and i>=40 and (i-40)%18==0: b='C_Right' if ((i-40)//18)%2 else 'C_Left'
    e.step(b)
    if i%40==39: c=cam(e); d,s,l=sl(); print(btn,hold,i,'prog %.3f lr %.3f'%cart(e)[:2],'s',s,'lat',l,'viewyaw %.2f'%math.atan2(c[3]-c[0],c[5]-c[2]),flush=True)
e.close()
