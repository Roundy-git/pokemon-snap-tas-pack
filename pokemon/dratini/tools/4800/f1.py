from g import *; from PIL import Image
P=lambda f:pickle.load(open(f,'rb')); lz,ph=P('z6.p'); A=P('y3a_0.p')+P('G.b.p')+P('G.log.p')+lz
Q=P('flog.p')[:300]+[('',0,0)]*6080+A; print(len(A),len(Q),len(P('endA.p')),len(P('endB.p')[0])); pickle.dump(Q,open('L48.p','wb'))
e=Biz('p1'); e.load('/srv/bz/w/n4.State'); t0=time.time()
for x in A: e.step(*x)
q=e.rd(0x800B0598,0x3a0); print('same photo',q==ph,time.time()-t0,flush=True)
for _ in range(30): e.step()
e.save('/srv/bz/w/f48.State'); e.log=[]
for x in P('endA.p'): e.step(*x)
for i in range(1): e.shot('/srv/bz/w/h0.png')
B,N=P('endB.p'); k=1
for i,x in enumerate(B):
    e.step(*x)
    if i+1 in N: e.shot('/srv/bz/w/h%d.png'%k); k+=1
    if time.time()-t0>95: print('stop',i); break
e.close(); print(k,time.time()-t0)
ims=[Image.open('/srv/bz/w/h%d.png'%i).convert('RGB').resize((256,192)) for i in range(k)]; W=Image.new('RGB',(1536,192*((k+5)//6))); [W.paste(m,(256*(i%6),192*(i//6))) for i,m in enumerate(ims)]; W.save('/srv/me/hc.png')
