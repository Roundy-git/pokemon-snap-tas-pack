from mem import *
R=Ram(open('ram_riv.bin','rb').read())
for i in range(13):
    w=0x800F5A40+0x1c*i; idx,d=R.u(w,2)
    if not 0x80000000<d<0x80800000: break
    pos=R.f(d+4,3); print('BLOCK',i,'pos',[round(x*100,1) for x in pos],'yaw',R.f(d+16),'rev',R.u(d+20))
    s=R.u(d+0x1c)
    if not s: continue
    for k in range(60):
        id_,beh=R.u(s,2)
        if id_==0xffffffff or id_>2000: break
        t=R.f(s+8,3); e=R.f(s+0x14,3); sc=R.f(s+0x20,3); p=R.u(s+0x2c)
        l='   id %d beh %d pos %s abs %s yaw %.2f'%(id_,beh,[round(x*100,1) for x in t],[round((x+y)*100) for x,y in zip(t,pos)],e[1])
        if id_==137 and p:
            n=R.h(p+2); pts=R.u(p+8); l+=' PATH type %d n %d dur %.2f '%(R.b[p&0x7fffff],n,R.f(p+12))+str([[round(100*q) for q in R.f(pts+12*j,3)] for j in range(n)])
        print(l); s+=0x30
