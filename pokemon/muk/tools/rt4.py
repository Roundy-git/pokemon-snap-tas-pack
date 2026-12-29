from p5 import *
c=C3('rt',{1:(930,-220,260),2:(800,1380,75),3:(-253.5,2920,50,-.3,.55)}); c.load(pickle.load(open('b2.p','rb'))); f=lambda a:(c.e.w(a)+2**31)%2**32-2**31
S=c.save('x')
def go(name,pre,idle,sx,hold=2,first=0):
    c.load(S)
    for i in range(pre+idle): c.step('C_Right' if i<2 else '',0,0,raw=True)
    L=[]
    for i in range(22): c.step('C_Left' if i<hold else '',sx(i),0,raw=True); L.append((i,c.T(),round(view(c.e)[1],2),f(0x80382C14)))
    print(name,'p%.4f'%c.p(),L[1::4]+L[-1:],flush=True)
full=lambda i:78
for pre in (17,18,19,20): go('pre%d full'%pre,pre,0,full)
go('ramp big',18,0,lambda i:min(78,30+24*i)); go('ramp12',18,0,lambda i:min(78,12+12*i)); go('ramp20',18,0,lambda i:min(78,20+12*i)); go('hold3',18,0,full,3); go('hold1',19,0,full,1)
c.e.close()
