import sys; sys.path.insert(0,'/root/w/t'); from lib import *
import time
e=B('g',secs=580); e.step(); e.load(O+'r1.st'); t=time.time(); last=None; z=0; i=0
# idle, unzoomed, until gate is near its trigger
while time.time()-t<540:
    e.step(); i+=1
    if i%10==0:
        g=e.w(0x8034AF2C)
        if g>0x80000000:
            s=e.w(e.w(g+0x58)+0x80)
            if s!=last: print(i,int(time.time()-t),hex(s),flush=True); last=s; e.save(O+'g_%x.st'%s)
            if s==0x800f20d0: break
print(i,time.time()-t); e.close()
