from b import *
e=Biz('t0',secs=170); e.step(); menu(e)
last=None
while e.n<420:
    e.step()
    if e.n%6==0:
        c=cart(e)
        if c['m']>0.0 and e.n>200: break
print(e.n,cart(e),hex(e.w(0x80366BAC)))
a=0x800AD4B8
for i in range(105):
    pid=struct.unpack('>h',e.rd(a+12*i,2))[0]; sub=e.w(a+12*i+4); n=e.w(a+12*i+8)
    if pid==37 or e.w(a+12*i)==37:
        for j in range(n): po=e.rf(sub+8*j); print(j,hex(e.w(sub+8*j+4)),hex(e.w(sub+8*j)),po)
        break
b=e.rd(0x800ad000,0x3000); k=b.find(struct.pack('>6h',0,1250,1300,1250,1000,1200)); T=struct.unpack('>164h',b[k:k+328])
for j in range(n):
    po=int(e.rf(sub+8*j)); print(j,po,T[po] if 0<=po<164 else None)
    # keep anim ptr -> index
# object list
l=e.w(0x8004A9F4); print(hex(l))
o=l
for i in range(20):
    if not o>>31: break
    print(hex(o),[hex(e.w(o+4*k)) for k in range(0,24)]); o=e.w(o+4)
e.save(st('start')); e.close()
