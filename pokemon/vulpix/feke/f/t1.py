from b import *
e=Biz('t1',secs=60); e.step(); e.load(st('start')); e.c={}
a=0x800AD4B8
b=e.rd(0x800ad000,0x3000); k=b.find(struct.pack('>6h',0,1250,1300,1250,1000,1200)); T=struct.unpack('>164h',b[k:k+328])
for i in range(105):
    if e.w(a+12*i)==37:
        sub=e.w(a+12*i+4)
        for j in range(e.w(a+12*i+8)): po=e.rf(sub+12*j); print(j,hex(e.w(sub+12*j+4)),hex(e.w(sub+12*j+8)),po,T[int(po)])
e.close()
