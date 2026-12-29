# per C-up frame X: ride, hold the aim, then try every A press step around the pop-up. saves state + photos
from q1 import *
TY,TP=2.1395,.0248
import sys
def ride(e,X,base='A20',sh=33,tkstop=6203,dly=0,off=0.):
    e.load('/srv/bz/w/%s.State'%base); e.c={}; e.log=[]; B=Bot(e); sm=Smooth(45,6); I=[0,0]
    while e.w(0x80040CF4)<X: e.step()
    for _ in range(6): e.step('C_Up')
    for _ in range(34): e.step()
    shot=None; v2=0; n1=0
    while True:
        S=snap(e); mt=e.mt(); d=[p for p in S['p'] if p['id']==50 and not p['flags']&1]; v=0x20; t=d[0] if d else None; isD2=bool(t and abs(t['P'][0]-D2[0])<5); st=hex(t['ud'][32]) if t else ''; tk=e.w(0x80040CF4); E=S['eye']
        if tk>=tkstop: return v2
        if shot is None: ty,tp=math.atan2(D1[0]-E[0],D1[2]-E[2])+off,-.02; w,ey,ep=ctl(B,S,ty,tp); v|=w
        elif tk>shot+20:
            y,p=B.view(S); ey=wrap(TY-y); ep=TP-p; cl=lambda u:int(max(-45,min(45,u)))
            if abs(ey)<.12: I[0]=max(-40,min(40,I[0]-ey*30))
            x=cl(-ey*130+I[0]); q=cl(-ep*250); q=q if abs(q)>=7 else (int(math.copysign(7,-ep)) if abs(ep)>.0025 else 0); x=x if abs(x)>=7 else 0; v|=enc(x,q)
        if tk>5733 and shot is None and t and not isD2 and tk>=5919+dly and abs(ey)<.08 and e.w(0x803AE768) and e.w(0x803AE76C)==t['obj']:
            v|=0x80; n1+=1
            if n1>=2: shot=tk
        if mt>3.57 or (shot is None and mt>3.45): print('miss',mt); return None
        v2=sm(v); e.frame(v2)
def shoot(e,s2,v2,k,corr=None):
    """from the saved state: hold the last stick, A at input k. corr: list of (dx,dy) added per input"""
    e.load(s2); e.c={}; b,x,y=dec(v2&~0x80); ph0=e.rd(PH,8*0x3a0)
    for i in range(k+8):
        a=corr[i] if corr and i<len(corr) else (0,0); e.step('Z A' if k<=i<k+2 else 'Z',x+a[0],y+a[1])
    n=e.rd(PH,8*0x3a0); ch=[i for i in range(8) if n[i*0x3a0:(i+1)*0x3a0]!=ph0[i*0x3a0:(i+1)*0x3a0]]
    return n[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None
def info(p): q=struct.unpack('>6f',p[8:0x20]); d=[q[i+3]-q[i] for i in range(3)]; return q[:3],math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20)))
def d2(p):
    for i in range(12):
        w,t,x=struct.unpack('>I2f',p[0x20+24*i:0x2c+24*i])
        if w>>19==50 and abs(x-D2[0])<3: return i,(w>>13)&15,round(t,2)
def trial(e,X,dly,off,tag):
    v2=ride(e,X,dly=dly,off=off)
    if v2 is None: return
    s2='/srv/bz/w/x%s.State'%tag; e.save(s2); pre=list(e.log); R=[]; o=[]
    for k in range(21,28):
        p=shoot(e,s2,v2,k)
        if p is None or not d2(p): continue
        E,y,pt=info(p); r=d2(p); R.append((k,r,E,y,pt,p))
        if r[1]==3 and 3.5<r[2]<6.1 and r[2] not in o: o.append(r[2]); print(tag,k,r,[round(z,2) for z in E],round(y,4),round(pt,4),flush=True)
        if r[1]==3 and r[2]>4.5: break
    pickle.dump((pre,v2,R),open('/srv/bz/x%s.pk'%tag,'wb'))
if __name__=='__main__':
    X=int(sys.argv[1]); base=sys.argv[2]; e=Gm('t4_%d'%X,secs=114); v2=ride(e,X,base); tag='n%s_%d'%(base,X)
    if v2 is not None:
        s2='/srv/bz/w/%s.State'%tag; e.save(s2); pre=list(e.log); R=[]; print(tag,'ready',e.w(0x80040CF4),round(e.mt(),4),flush=True)
        for k in range(21,28):
            p=shoot(e,s2,v2,k)
            if p is None or not d2(p): continue
            E,y,pt=info(p); r=d2(p); R.append((k,r,E,y,pt,p)); print(tag,k,r,[round(z,2) for z in E],round(y,4),round(pt,4),flush=True)
            if r[1]==3 and r[2]>4.5: break
        pickle.dump((pre,v2,R),open('/srv/bz/%s.pk'%tag,'wb'))
    e.close()
