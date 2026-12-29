from bz1 import *
g=G.__new__(G); g.e=e=Biz('fin',movie='/srv/bz/w/n49.bk2',stop=False,secs=900)
SH={4800,4891,5000,5280,5400,5500,5560,5640,5680,5700,5720,5740,5760,5780,5800,5820,5840,5849}
for i in range(5851):
    e.q('A'); e.c={}
    if i in SH: e.shot('/srv/bz/w/fin_%d.png'%i)
    if i%500==0: print(i,flush=True)
    if i==4900: open('fin_photo.bin','wb').write(e.rd(0x800B0598,0x3a0*2)); print('photo',flush=True)
e.close(); print('done',flush=True)
