# seef.py ph out : from power on in the normal emulator, pictures around the photo
from b import *; import pickle
ph,out=sys.argv[1:3]; os.environ['BZAPP']='/srv/bz/app'; d=pickle.load(open(ph,'rb')); e=Biz('see'+out,secs=560); 
for u in pickle.load(open('/srv/v/root.p','rb')): e.step(*u)
I=d['inp']; k=max(i for i,u in enumerate(I) if 'A' in u[0]); print(len(I),k,flush=True)
for i,u in enumerate(I):
    e.step(*u)
    if k-5<=i<=k+8: e.shot('/tmp/%s_%02d.png'%(out,i-k+5))
from b import *
b=bytes(e.rd(0x800B0598,0x3a0)); print('same photo',b==d['b'],sum(x!=y for x,y in zip(b,d['b'])),cart(e)); e.close()
