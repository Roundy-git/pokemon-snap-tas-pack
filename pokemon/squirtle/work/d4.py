from ride import *
g=G('d4',60); g.load('b1'); z0=cpy(g.z); T0=g.T(); L_=co.__class__.__mro__ and __import__('cart').L
rec=[]
for i in range(60):
    g.e.step(); c=g.cart(); rec.append((c['m'],c['eye'][1]))
g.e.close()
best=[]
for n in range(0,400):
    z=cpy(z0); L_.bob(C.byref(z),n); d={}
    for k in range(64):
        co.step(z,0,0,0); d[z.m]=z.eye[1]
    e=[abs(d[m]-y) for m,y in rec if m in d]; best.append((sum(e)/len(e) if e else 9,n,len(e)))
print(sorted(best)[:6])
