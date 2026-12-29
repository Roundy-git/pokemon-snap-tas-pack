# final part from <tag>_end.State. closed-loop smooth aim. P: dict(off=[[a,b]..] R released windows, cr=[f1,f2], z=zoom frame, shot)
from snapio import *
from bot import *
SHOT=1291
def play(e,st,f0,P,shot=None,log=None,ty=2.27525,tp=-.00666):
    e.load(st); e.c={}; e.f=f0; e.log=[]; B=Bot(e); sm=Smooth(55,9); R=[]; ph=None; aim=P.get('aim',1236)
    while True:
        f=e.f; v=0x1000 if f>=P.get('r0',1123) and not any(a<=f<b for a,b in P['off']) else 0
        if any(c<=f<c+3 for c in P['cr']): v|=0x100
        if f>=P['z']: v=(v&~0x100)|0x20
        S=snap(e); E=S['eye']; y,p=B.view(S)
        if f>=aim and f<P['shot']:
            z=f>=P['z']+6; ey=wrap(ty-y); ep=tp-p; k=.12 if z else .06
            if z: x=-(ey*k)/.000625+P.get('hold',14); q=-(ep*k)/.000375
            else: x=-ey*P.get('gu',60); q=-ep*P.get('gu',60)
            x=int(max(-55,min(55,x))); q=int(max(-55,min(55,q))); q=q if abs(q)>=7 else (int(math.copysign(8,q)) if abs(ep)>.0025 else 0)
            v|=((x&255)<<16)|((q&255)<<24)
        nd=P.get('nd')
        if nd and nd[0]<=f<nd[0]+nd[1]: v=(v&0xffff)|((nd[2]&255)<<16)
        v=sm(v)
        if P['shot']<=f<P['shot']+2: v|=0x80
        if f==1240: ph=e.rd(PH,60*0x3a0)
        R.append((f,e.mt(),e.rf(M+4),E,y,p,[round(x['t'],2) for x in S['p'] if x['id']==51 and not x['flags']&1],v))
        if f>=P['shot']+9: break
        if f==P['shot'] and P.get('sub'):
            c=e.w(0x80040CF8); m=P['sub']
            for _ in range(m): e.step(*dec(v&~0x80))
            if e.w(0x80040CF8)==c: e.frame(v)
            else: e.f+=1
        else: e.frame(v)
    n=e.rd(PH,60*0x3a0); ch=[i for i in range(60) if n[i*0x3a0:(i+1)*0x3a0]!=ph[i*0x3a0:(i+1)*0x3a0]]
    if shot: e.shot(shot)
    return R,(n[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None),list(e.log)
if __name__=='__main__':
    e=Gm('f1'+sys.argv[1],secs=280)
    P=dict(off=[[1165,1166],[1188,1214]],cr=[1158,1176],z=1263,shot=1291)
    R,ph,lg=play(e,'/srv/bz/w/%s_end.State'%sys.argv[1],int(sys.argv[2]),P,'/srv/bz/w/fin.png')
    for r in R:
        if r[0]%6==0 or r[0]>1255: print(r[0],round(r[1],5),round(r[2],4),[round(q,2) for q in r[3]],round(r[4],4),round(r[5],4),r[6][:4],hex(r[7]))
    pickle.dump((R,ph,lg),open('/srv/bz/fin_%s.p'%sys.argv[1],'wb')); e.close()
