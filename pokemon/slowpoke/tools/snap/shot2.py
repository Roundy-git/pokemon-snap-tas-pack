from snipe import *
from sh import newp,PH
def ride(b,src,Tz,Tp,mp,rz,log=print,face_final=None):
    """stall with C turns so that the cart is at mp at tick Tp, then hold Z from Tz"""
    L=pickle.load(open(src+'.pk','rb')); b.load(src+'.State',L['log']); n=0; last=None; s=b.st(); hist=[]
    seq=__import__('os').environ.get('SEQ','C_Left,C_Right').split(','); XT=int(__import__('os').environ.get('XT','0')); b.wait(XT)
    while True:
        s=b.st(); left=mp-s['m']; need=rz*(Tp-Tz+20)+RW*(Tz-40-s['T'])
        if s['T']>=Tz-40 and n%2==0: break
        if (left<need and Tz-40-s['T']>40) or n%2==1: turn(b,seq[n%2],n); n+=1
        else: b.step()
    for _ in range(4):
        s=b.st(); e_=wrap(2.58-s['yaw'])
        if abs(e_)<.8: break
        b.press('C_Left' if e_>0 else 'C_Right',2); b.wait(15)
    s=b.st()
    log('turns',n,'at Tz',s['T'],round(s['m'],4),'lat',round(s['lat'],3),'yaw',round(s['yaw'],3),'pit',round(s['pit'],3))
    return s
BN=int(__import__('os').environ.get('BN','-1')); BA=int(__import__('os').environ.get('BA','2'))
def turn(b,q,n):
    b.press(q,2)
    if n==BN: b.wait(BA); b.press('B',2); b.wait(13-BA)
    else: b.wait(15)
RW=.0006; BACK=__import__('os').environ.get('BACK','C_Left')
if __name__=='__main__':
    tag=sys.argv[1]; Tz,Tp,mp,rz,ty,tp=[float(a) for a in sys.argv[2:8]]; tas=list(range(*map(int,sys.argv[8].split(':')))); SRC=sys.argv[9]; b=SB(tag,SRC+'.State',secs=int(__import__("os").environ.get("SECS","112"))); e=b.e
    s=ride(b,SRC,Tz,Tp,mp,rz); b.save('%s_z'%tag); x=y=I=J=0.; out=[]; slew,lim=3,60; pm=None
    while tas:
        s=st(e); s['m']=s['k']+s['p']; ey,ep=wrap(ty-s['yaw']),tp-s['pit']; f=lambda v:max(-lim,min(lim,v))+(math.copysign(7,v) if abs(v)>1 else 0)
        I+=-ey*14 if abs(ey)<.12 else 0; J+=ep*14 if abs(ep)<.12 else 0; wx=f(-ey*200+I); wy=f(ep*260+J); x+=max(-slew,min(slew,wx-x)); y+=max(-slew,min(slew,wy-y)); X=int(round(x)) if abs(x)>=7 else 0; Y=int(round(y)) if abs(y)>=7 else 0
        if int(s['T'])%16<2: print(s['T'],round(s['m'],4),'lat',round(s['lat'],3),'err',round(ey,3),round(ep,3),X,Y)
        if s['T']>=tas[0]:
            tas=[t for t in tas if t>s['T']]; lg=list(e.log); b.save(tag+'_b'); p0=e.rd(PH,8*0x3a0)
            for i in range(14): e.step('Z A' if i<3 else 'Z',X if i<8 else 0,Y if i<8 else 0)
            p=newp(e,p0); s['bob']=s['E'][1]+s['W'][1]; out.append((s['T'],s,(ey,ep),p,lg+e.log[len(lg):])); b.load(tag+'_b.State',lg)
        e.step('Z',X,Y)
    pickle.dump(out,open(tag+'.sh','wb')); e.close()
    for t,s,er,p,l in out: print(t,round(s['m'],4),round(s['bob'],1),[round(v,3) for v in er],p is not None)
