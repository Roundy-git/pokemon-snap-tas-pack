from ai import *
K,PH=pickle.load(open('q6_0.p','rb')); p=PH[8]; q=p[:0x20]+p[0x38:0x50]+p[0x20:0x38]+p[0x50:]
E,y,pt=look(p)
syn=photo(E,y,pt,(-5280.6,-189.,-419.4,4.15),1.48,ki(0,56.5),ki(2,24.8))
def noslot(p,i): return p[:0x20+24*i]+syn[0x20+24*i:0x38+24*i]+p[0x38+24*i:]
def y2(p,a): return p[:0x20+44]+struct.pack('>f',a)+p[0x20+48:]
V=dict(real=q,syn=syn,hdr=syn[:8]+q[8:],tail=q[:0x50]+syn[0x50:],y261=y2(syn,math.radians(261)),no2=noslot(q,2))
for k,r in zip(V,prun(list(V.values()),n=3)): print(k,r)
for fy in (1.48,math.radians(261)): print(sc(E,y,pt,(-5280.6,-189.,-419.4,4.15),fy,ki(0,56.5),ki(2,24.8)))
