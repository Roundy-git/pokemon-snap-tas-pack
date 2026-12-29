import sys,time,pickle,math; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import objs,cam,cart
e=Biz('dodge',secs=100); e.step(); e.load('/srv/bz/w/bfR_b4.State'); e.step(); t0=time.time()
def bf(): return sorted([x for x in objs(e) if x['id']==12],key=lambda x:x['o'])
def yaw(): c=cam(e); return math.atan2(c[3]-c[0],c[5]-c[2]),math.asin((c[4]-c[1])/20)
def dy(a,b): return (a-b+math.pi)%(2*math.pi)-math.pi
last=-99; n=0
print('start',cart(e),[ [round(v) for v in x['p']] for x in bf()],yaw())
while n<420 and time.time()-t0<85:
    c=cam(e); B=bf(); C=min(B,key=lambda x:x['o']) if False else max(B,key=lambda x:x['p'][2]-0*x['p'][1])
    az=math.atan2(C['p'][0]-c[0],C['p'][2]-c[2]); y,p=yaw(); err=dy(az,y)
    # +x turns yaw down
    x=int(max(-60,min(60,-err*400))) ; b=''
    if abs(x)<8: x=0
    if abs(err)<.02 and n-last>60: b='B'; last=n; print('THROW',n,'err %.4f'%err,'C',[round(v) for v in C['p']])
    e.step(b,x,0); n+=1
    if n%12==0: print(n,'yaw %.3f az %.3f pit %.3f'%(y,az,p),'cart %.3f'%cart(e)[0],'heights',[(hex(q['o'])[-4:],round(q['p'][1])) for q in B])
    if n in(150,): e.shot('/srv/bz/w/dodge.png')
e.close()
