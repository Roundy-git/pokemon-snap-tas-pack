from look import *
import pickle
e=Biz('m0',secs=100); t=time.time() if 0 else None
import time; t=time.time(); e.step(); e.load('/srv/bz/w/k3a.State'); e.step(); W=lambda a,v: e.ev('memory.writefloat(%d,%r,true)'%(a&0x7fffff,v))
while 1:
    c=cart(e)
    if c[2]==0x800f5a78 and c[0]<.95: W(0x80366BA4,.955)
    if c[2]==0x800f5a94 and c[0]<.4: W(0x80366BA4,.41)
    e.step()
    if c[2]==0x800f5a94 and c[0]>.42: break
e.save('/srv/bz/w/A42.State'); print(e.n,cart(e),[ (x['p'],x['path'],x['rad'],x['fl']) for x in objs(e) if x['id']==123][:1],time.time()-t)
last=None; n0=e.n
for i in range(1100):
    s=scy(e,0); x,y,ey,ep,L=stick(e,[s['p'][0],s['p'][1]+150,s['p'][2]]); b=''
    # throw ball when path param near target
    if i in(200,260,320,380,440,500): b='B'
    e.step(b,x,y); s=scy(e,0)
    if s and (s['an']!=last or i%60==0): last=s['an']; print(i,e.w(0x80040CF4),round(cart(e)[0],3),[round(v) for v in s['p']],round(s['path'],3),round(s['t'],1),hex(last),round(s['rad']),flush=True)
    if i%50==0: e.shot('/srv/bz/w/n%d.png'%(i//50))
    if time.time()-t>90: break
e.close()
