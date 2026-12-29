from p5 import *
c=C3('rt',{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('b2.p','rb'))); f=lambda a:(c.e.w(a)+2**31)%2**32-2**31
print('ev',c.ev[-6:]); d=c.e.w(0x80382BFC); print('dir',d,view(c.e)[1:],c.T(),c.p())
b='C_Right' if d in(0,) else 'C_Left'; k=0
S=c.save('x')
for mode in (0,1):
    c.load(S); k=0; L=[]
    b='C_Right' if c.e.w(0x80382BFC)==0 else 'C_Left'
    for i in range(48):
        if i in(17,34): b='C_Right' if c.e.w(0x80382BFC)==0 else 'C_Left'
        c.step(b if i in(0,1,17,18) else '',78 if mode and i>=20 else 0,0,raw=True)
        L.append((i,c.T(),round(view(c.e)[1],2),f(0x80382C14),round(c.p(),4)))
    print(mode,L[::3])
c.e.close()
