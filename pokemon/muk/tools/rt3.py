from p5 import *
c=C3('rt',{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('b2.p','rb'))); f=lambda a:(c.e.w(a)+2**31)%2**32-2**31
S=c.save('x')
for pre in (4,6,8):
  for ysg in (0,-40):
    c.load(S); x=0; L=[]
    for i in range(20): 
        if i>=20-pre: x=min(78,x+12)
        c.step('C_Right' if i<2 else '',int(x),0,raw=True)
    for i in range(20):
        x=min(78,x+12); c.step('C_Left' if i<2 else '',int(x),ysg,raw=True); L.append((i,c.T(),round(view(c.e)[1],2),round(view(c.e)[2],2),f(0x80382C14),f(0x80382C18),round(c.p(),4)))
    print(pre,ysg,L[::4]+L[-2:])
c.e.close()
