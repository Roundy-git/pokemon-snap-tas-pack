from pg import *
import re
tag=sys.argv[1]; e=Biz('p_'+tag,secs=60); e.load('/srv/bz/w/%s_1380.State'%tag); e.c={}; n=1380
ph0=e.rd(PH,20*0x3a0); ty,tp=2.978,.365; sx=sy=0; V=[]
while n<1500:
    n+=1; y,p=view(e); b='Z'; x=yy=0
    if n>1400:
        ey=(ty-y+math.pi)%(2*math.pi)-math.pi; ep=tp-p; x=max(-50,min(50,-ey/.0003125*.25)); yy=max(-50,min(50,ep/.0001875*.25))
        x=0 if abs(x)<7 else x; yy=0 if abs(yy)<7 else yy
        sx+=max(-6,min(6,x-sx)); sy+=max(-6,min(6,yy-sy))
    if n>=1465 and (n-1465)%15<3: b='Z A'
    e.step(b,int(sx),int(sy)); V.append((n,view(e),cam(e)[0][2]))
    if n in(1395,1440,1470): e.shot('/srv/bz/w/p2_%d.png'%n); print(n,view(e))
ph=e.rd(PH,20*0x3a0)
for i in range(20):
    r=ph[i*0x3a0:(i+1)*0x3a0]
    if r==ph0[i*0x3a0:(i+1)*0x3a0]: continue
    q=struct.unpack('>6f',r[8:0x20]); print(i,[round(x,2) for x in q],round(math.atan2(q[3]-q[0],q[5]-q[2]),4),round(math.asin((q[4]-q[1])/20),4))
    for j in range(4):
        w=struct.unpack('>I5f',r[0x20+24*j:0x38+24*j]); print('   ',hex(w[0]),[round(z,3) for z in w[1:]])
pickle.dump((V,ph),open('p2_%s.p'%tag,'wb')); e.close()
