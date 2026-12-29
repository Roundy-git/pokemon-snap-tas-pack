import sys; sys.path[:0]=['/srv/bz']
from biz import *
def menu(e,n):
    for i in range(6): e.step()
    for i in range(n):
        for j in range(2): e.step('',0,-80)
        for j in range(4): e.step()
    for i in range(10): e.step()
    e.step('A'); e.step(); e.step('A')
if __name__=='__main__':
    e=Biz('nav'); menu(e,4)
    for i in range(1200):
        e.step()
        if i%60==0: print(i,hex(e.w(0x80366BAC)),e.rf(0x80366BA4),e.w(0x80040CF4),flush=True)
        if i in(150,250,350,500): e.shot('/srv/bz/w/n%d.png'%i)
        if i in(200,1100): e.save('/srv/bz/w/n%d.State'%i)
    open('/tmp/m/ram.bin','wb').write(b''.join(e.rd(0x80000000+k*256,256) for k in range(0x8000)))
    e.close()
