# from a saved zoom start, land exact aims at one tick. argv tag src(z) T secs aims "[(y,p),..]"
from shot2 import *
tag,src,TT,secs,AI=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),eval(sys.argv[5]); t0=time.time(); lg0,_,_=pickle.load(open(src+'.log','rb'))
b=SB(tag,src+'.State',secs=int(secs)+25); e=b.e; out=[]; PA=lambda p:(lambda q:(math.atan2(q[3]-q[0],q[5]-q[2]),math.asin((q[4]-q[1])/20)))(struct.unpack('>6f',p[8:32]))
for Y0,P0 in AI:
    ty,tp=Y0,P0; seen=set()
    for it in range(6):
        if time.time()-t0>secs: break
        b.load(src+'.State',lg0); x=y=I=J=0.; slew,lim=3,60
        while 1:
            s=st(e); s['m']=s['k']+s['p']; ey,ep=wrap(ty-s['yaw']),tp-s['pit']; f=lambda v:max(-lim,min(lim,v))+(math.copysign(7,v) if abs(v)>1 else 0)
            I+=-ey*14 if abs(ey)<.12 else 0; J+=ep*14 if abs(ep)<.12 else 0; wx=f(-ey*200+I); wy=f(ep*260+J); x+=max(-slew,min(slew,wx-x)); y+=max(-slew,min(slew,wy-y)); X=int(round(x)) if abs(x)>=7 else 0; Y=int(round(y)) if abs(y)>=7 else 0
            if s['T']>=TT: break
            e.step('Z',X,Y)
        p0=e.rd(PH,8*0x3a0); 
        for i in range(14): e.step('Z A' if i<3 else 'Z',X if i<8 else 0,Y if i<8 else 0)
        p=newp(e,p0); 
        if p is None: break
        a=PA(p); dy,dp=wrap(a[0]-Y0),a[1]-P0; print(s['T'],round(s['m'],4),'want',Y0,P0,'got',round(a[0],5),round(a[1],5),'err',round(dy,5),round(dp,5),round(time.time()-t0),flush=True)
        out.append((s['T'],s,a,p,list(e.log))); pickle.dump(out,open(tag+'.sh','wb'))
        if abs(dy)<.0003 and abs(dp)<.0006: break
        ty-=dy*.9; tp-=dp*.9
b.e.close()
