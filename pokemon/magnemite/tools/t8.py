from lib2 import *
e=Biz('t8'); e.load(S+'fwd.State')
def cross(e):
    t=[e.rf(0x80382C1C+4*i) for i in range(3)]; s=st(e); d=[t[i]-s['eye'][i] for i in range(3)]; h=math.hypot(d[0],d[2]); return round(math.atan2(d[0],d[2]),3),round(math.atan2(d[1],h),3),round(s['yaw'],3),round(s['pit'],3)
for i in range(4): e.step()
print(cross(e)); 
import inspect; print(inspect.signature(e.step))
for name,sx,sy,n in(('down',0,-80,50),('rel',0,0,40),('right',80,0,50),('rel',0,0,40)):
    L=[]
    for i in range(n):
        e.step('',sx,sy); L.append(cross(e))
    print(name,L[::3])
e.close()
