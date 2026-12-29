from t1 import *
PH=0x800B0598
def newp(e,p0): 
    p=e.rd(PH,8*0x3a0); ch=[i for i in range(8) if p[i*0x3a0:(i+1)*0x3a0]!=p0[i*0x3a0:(i+1)*0x3a0]]; return p[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None
def aimrun(e,src,tz,tas,off=(0,60),slew=2.5,lim=45,pre=()):
    """hold Z from tick tz, track E2 with a smooth stick, photo at each tick in tas (branching)"""
    e.load(src); e.c={}; e.log=[]; x=y=0.; out=[]; tas=list(tas); I=J=0.
    while tas:
        s=st(e); 
        if s['T']<tz: e.step(); continue
        G_=[s['E'][i]+s['W'][i] for i in range(3)]; d=[E2[0]-G_[0],E2[1]+off[1]-G_[1],E2[2]-G_[2]]; ty=math.atan2(d[0],d[2])+off[0]; tp=math.atan2(d[1],math.hypot(d[0],d[2]))
        ey,ep=wrap(ty-s['yaw']),tp-s['pit']; f=lambda v,c:max(-lim,min(lim,v))+(math.copysign(7,v) if abs(v)>1 else 0)
        I+=-ey*14 if abs(ey)<.12 else 0; J+=ep*14 if abs(ep)<.12 else 0; wx=f(-ey*200+I,0); wy=f(ep*260+J,0); x+=max(-slew,min(slew,wx-x)); y+=max(-slew,min(slew,wy-y)); X=int(round(x)) if abs(x)>=7 else 0; Y=int(round(y)) if abs(y)>=7 else 0
        if s['T']>=tas[0]:
            tas.pop(0); lg=list(e.log); e.save(src+'.b'); p0=e.rd(PH,8*0x3a0)
            for i in range(14): e.step('Z A' if i<3 else 'Z',X if i<8 else 0,Y if i<8 else 0)
            p=newp(e,p0); out.append((s['T'],s,(ey,ep),p,lg+e.log[len(lg):])); e.load(src+'.b'); e.c={}; e.log=lg
        e.step('Z',X,Y)
    return out
if __name__=='__main__':
    tag,src,tz=sys.argv[1],sys.argv[2],int(sys.argv[3]); e=Biz(tag,secs=100); e.step(); O=aimrun(e,'/srv/bz/w/'+src,tz,range(*map(int,sys.argv[4].split(':')))); e.close(); pickle.dump(O,open('/srv/bz/s/%s.sh'%tag,'wb'))
    for t,s,er,p,l in O: print(t,round(s['k']+s['p'],4),[round(v,1) for v in s['E']],'aim err',[round(v,3) for v in er],p is not None)
