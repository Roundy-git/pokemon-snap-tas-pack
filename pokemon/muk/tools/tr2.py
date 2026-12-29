from p5 import *; import inspect
s=inspect.getsource(shoot).replace("near=abs(ex)","print(i,c.T(),'v %.2f %.2f'%(yw,pt),'ex %.2f ey %.2f'%(ex,ey),'x %d y %d'%(x,y),'rx',srx(),sry(),end=' | '); near=abs(ex)",1); exec(s)
c=C3('tr',{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('b2.p','rb'))); p=P5(c); x0=0; f=lambda a:(c.e.w(a)+2**31)%2**32-2**31
for b in('C_Right','C_Left'):
    for i in range(20):
        if b=='C_Left': x0+=max(-12,min(12,78-x0))
        c.step(b if i<2 else '',int(x0),0,raw=True); print(i,round(view(c.e)[1],2),f(0x80382C14),end=' ; ')
print(); print(shoot(c,p,3,verbose=0,x0=x0)); c.e.close()
