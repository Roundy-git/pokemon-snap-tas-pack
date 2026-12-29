# no input until C-left (same frame as the Dugtrio route), C-up at frame X, hold Z, photo Diglett 1, then log the cart when Diglett 2 rises
from snapio import *
from bot import *
D1=(1299.3,455.6,-586.97); D2=(1476.84,455.6,-258.2)
def enc(x,y): return ((int(x)&255)<<16)|((int(y)&255)<<24)
def ctl(B,S,ty,tp,cap=45):
    y,p=B.view(S); ey=wrap(ty-y); ep=tp-p; f=lambda u:int(max(-cap,min(cap,u)))
    x=f(-ey*.12/.000625); q=f(-ep*.12/.000375); x=x if abs(x)>=7 else (int(math.copysign(8,-ey)) if abs(ey)>.006 else 0); q=q if abs(q)>=7 else (int(math.copysign(8,-ep)) if abs(ep)>.004 else 0)
    return enc(x,q),ey,ep
def start(e):
    import os
    if not os.path.exists('/srv/bz/w/cl.State'):
        L=pickle.load(open('/srv/bz/hum.p','rb')); e.load('/srv/bz/w/hum_28.State')
        for i in range(4914,5900): e.step(*(L[i] if i<5900 else ('',0,0)))
        e.save('/srv/bz/w/cl.State')
def run(e,X,quiet=False,stopt=16):
    """X: input frames after cl.State (index 5899) before C-up"""
    e.load('/srv/bz/w/cl.State'); e.c={}; e.log=[]; B=Bot(e); sm=Smooth(45,6); 
    for _ in range(X): e.step()
    for _ in range(6): e.step('C_Up')
    for _ in range(34): e.step()
    shot=None; O=[]; n1=0
    while True:
        S=snap(e); mt=e.mt(); d=[p for p in S['p'] if p['id']==50 and not p['flags']&1]; v=0x20; t=d[0] if d else None; isD2=bool(t and abs(t['P'][0]-D2[0])<5); st=hex(t['ud'][32]) if t else ''
        tk=e.w(0x80040CF4); E=S['eye']
        if shot is None: ty,tp=math.atan2(D1[0]-E[0],D1[2]-E[2]),-.02
        else: ty,tp=math.atan2(D2[0]-E[0],D2[2]-E[2])+.1045,.0248
        if shot is None or tk>shot+20: w,ey,ep=ctl(B,S,ty,tp); v|=w
        if tk>5700 and shot is None and t and not isD2 and st in('0x80162960','0x80161d70') and (st=='0x80161d70' or t['t']>3) and abs(ey)<.05 and e.w(0x803AE768) and e.w(0x803AE76C)==t['obj']:
            v|=0x80; n1+=1
            if n1==1: ph1=tk; print('D1 shot',tk,round(mt,4),st,t['t'],flush=True)
            if n1>=2: shot=tk
        if isD2 and st=='0x80162960': O.append((e.n,tk,mt,e.rf(M+4),round(t['t'],2),E,B.view(S),[ (round(p['P'][0]),round(p['P'][2])) for p in S['p'] if p['id']==25]))
        if isD2 and st=='0x80162960' and t['t']>7: break
        if mt>3.57 or (shot is None and mt>3.45): print('miss',mt); break
        e.frame(sm(v))
    return O
if __name__=='__main__':
    M=0x80366BA4; X=int(sys.argv[1]); 
    e=Gm('q%d'%X,secs=105); start(e) if X==0 else 0
    for x in ([0] if X==0 else [X]):
        O=run(e,x); print(X,[(o[1],round(o[2],5),o[3],o[4],[round(z,4) for z in o[6]]) for o in O],O[0][5:] if O else '')
        e.shot('/srv/bz/w/q%d.png'%X); pickle.dump((e.log,O),open('/srv/bz/q%d.pk'%X,'wb'))
    e.close()
