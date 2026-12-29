from bot import *
e=Biz('t2',secs=100); e.step(); e.load('/srv/bz/w/R_b3.State'); e.step(); t0=time.time(); n=0; k=0
while time.time()-t0<40 and k<8:
    c=st(e); q=star(e,3); y,p,d=ang(c,mid(q)); x,yy=stick(c,y,p); n+=1; b='Z'
    if n>60 and n%40==0: b='Z A'; k+=1; e.shot('/srv/bz/w/t2_%d.png'%k)
    e.step(b,x,yy)
    if n%40==4 and n>60: print(c['T'],c['p'],'d%.0f'%d,hex(q['st']),e.rf(q['u']+0x6c),'film',e.w(0x803AE51C)&0xffff, struct.unpack('>I',e.rd(0x800B0598+0x3a0*(k-1)+0x20,4))[0]>>19)
e.close()
