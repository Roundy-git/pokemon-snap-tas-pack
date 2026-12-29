import sys; sys.path.insert(0,'/tmp/w/bz'); from biz import *; import math
e=Biz('t1')
def view():
    c=e.w(0x80382C30); E=[e.rf(c+0x3c+4*i) for i in range(3)]; A=[e.rf(c+0x48+4*i) for i in range(3)]; d=[A[i]-E[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(d[1]/20)
for z in(0,1):
  for x,y in((60,0),(-60,0),(30,0),(0,40),(0,-40),(8,0)):
    e.load('/srv/bz/w/tun700.State')
    for i in range(6): e.step('')
    for i in range(50): e.step('Z' if z else '')
    v0=view(); V=[]
    for i in range(30): e.step('Z' if z else '',x,y); V.append(view())
    for i in range(12): e.step('Z' if z else ''); 
    V.append(view())
    print(z,x,y,[tuple(round(v[k]-v0[k],4) for k in(0,1)) for v in V[4::6]],'end',[round(V[-1][k]-v0[k],4) for k in(0,1)])
e.close()
