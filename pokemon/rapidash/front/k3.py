import sys; A=sys.argv; sys.argv=['x','c']
from pt import *
sys.argv=A
d=D('k3','Wi212',secs=60); y3,p3=1.2,-.285; OK={(249,297),(249,298)}
def fine(y,p): dy=y-d.aim[0]; dp=p-d.aim[1]; d.step('',-math.copysign(17,dy) if abs(dy)>.0035 else 0,math.copysign(8,dp) if abs(dp)>.002 else 0)
while d.k<240:
    q=pattern(pcur(d))
    if d.k>=220 and q and q[:2] in OK and q[4]<583: break
    if abs(y3-d.aim[0])>.05: d.steer(y3,p3,'',mx=60,gain=250)
    else: fine(y3,p3)
print(d.k,d.aim,q); d.sx=d.sy=0; d.step('A',0,0); d.step('A',0,0); d.save('K3'); d.e.close()
