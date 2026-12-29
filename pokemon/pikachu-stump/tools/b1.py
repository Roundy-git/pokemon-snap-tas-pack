from lib import *
tag,m0,who=sys.argv[1],float(sys.argv[2]),int(sys.argv[3])
e=Biz('b'+tag,secs=100); t0=time.time(); e.step(); e.load('/srv/bz/w/a5043.State'); fl=0; z=0; ph=None
for i,q in enumerate(movie('/mnt/project-files/pokemon/scyther/Scyther4460_low_input.bk2')[5043:5044]): e.step(*q)
def stick(tg):
    y,p,E=ang(e); c=[tg[i]-E[i] for i in range(3)]; L=math.sqrt(sum(v*v for v in c)); ey=wrap(math.atan2(c[0],c[2])-y); ep=math.asin(c[1]/L)-p
    f=lambda v,k:0 if abs(v)<.0015 else int(max(-60,min(60,v*k+(8 if v>0 else -8)))); return -f(ey,400),f(ep,400),ey,ep
while time.time()-t0<90:
    c=cart(e); m=c[0]+c[1]; P=pk(e); b='';x=y=0
    if m>m0-.08 and not fl: b='C_Down'; fl=1
    if m>m0-.05: b='Z'; z+=1
    if z>20 and cam(e):
        tg=P[who]['p']; x,y,ey,ep=stick([tg[0],tg[1]+60,tg[2]])
        if m>m0 and abs(ey)<.01: b='Z A'; x=y=0; e.step(b); e.shot('/srv/bz/w/b1%s.png'%tag); [e.step('Z') for _ in range(9)]; ph=e.rd(0x800B0598,0x3a0); break
    e.step(b,x,y)
pickle.dump(ph,open('b1%s.p'%tag,'wb')); print(tag,m,T(e),[d(q) for q in pk(e)],ang(e)); 
f=struct.unpack('>6f',ph[8:32]); print(ph[:8].hex(),f)
for i in range(12):
    w,t,x,y,z,yw=struct.unpack('>I5f',ph[0x20+24*i:0x38+24*i]); 
    if w>>19<1100: print(' ',w>>19,(w>>13)&63,(w>>8)&31,w&255,round(t,2),round(x,1),round(y,1),round(z,1),round(yw,3))
e.close()
