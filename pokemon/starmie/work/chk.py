import sys; sys.path[:0]=['/srv/bz','/srv/star']; import os,time
os.environ['BZAPP']=os.environ.get('BZAPP','/srv/bz/fast')
from biz import Biz
n=int(sys.argv[1]); mv=sys.argv[2]; shots=len(sys.argv)>3; t=time.time(); e=Biz('chk_'+os.path.basename(mv)[:8],movie=mv,stop=False,secs=560); rec=open('/srv/star/rec5110.bin','rb').read(); os.system('mkdir -p /srv/bz/w/shc; chown ubuntu /srv/bz/w/shc'); done=0
for i in range(n):
    e.q('A'); e.c={}
    if i>8690 and not done and i%5==0:
        r=bytes(e.rd(0x800B0598+3*0x3a0,0x3a0))
        if r[:32]==rec[:32]: print('photo at frame',i,'identical',r==rec,flush=True); done=1
    if shots and (i in(8000,8300,8500,8640,8684) or i>8700 and i%40==0): e.shot('/srv/bz/w/shc/%05d.png'%i)
print('frames',n,'done',done,time.time()-t); e.close()
