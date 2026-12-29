from b import *; import pickle
mode,ph=sys.argv[1:3]; d=pickle.load(open(ph,'rb')); I=d['inp']; e=Biz('chk'+mode,secs=300)
if mode=='s': e.load(st('start'))
else:
    e.step(); menu(e)
    while e.n<420:
        e.step()
        if e.n%6==0 and e.n>200 and cart(e)['m']>0.0: break
print(mode,e.n,cart(e),flush=True)
for i,u in enumerate(I):
    e.step(*u)
    if i in (0,5,50,200,500,1000,1500): print(mode,i,u,cart(e)['blk'],round(cart(e)['m'],5),cart(e)['T'],flush=True)
b=bytes(e.rd(0x800B0598,0x3a0)); print(mode,'same',b==d['b'],cart(e)['m']); e.close()
