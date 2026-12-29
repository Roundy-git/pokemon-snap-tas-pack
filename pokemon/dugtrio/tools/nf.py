# full Tunnel with no turbo. args json: tag, load, f0 (frame offset of the state), fs (frame of side C-left), r1 (Diglett 1 rise frame), du, c1, sep, fin
import json; from bot import *; import shutil
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64','nb'+tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); B=Bot(e); T=T2(e); M=0x80366BA4; PH=0x800B0598; F0=a.get('f0',0)
RD={0x80166b50:'rise',0x80165250:'look',0x80165f90:'turn',0x80162960:'rise',0x80161d70:'look',0x80162570:'turn',0x80167220:'unb',0x80162eb0:'unb'}
st=dict(n=0,last=-999,t0=time.time(),B=None,cu=None); L=[]; INP={}
def ang(E,P,h): return math.atan2(P[0]-E[0],P[2]-E[2]),math.atan2(P[1]+h-E[1],math.hypot(P[0]-E[0],P[2]-E[2]))
def steer(S,y,p,g=1500):
    cy,cp=B.view(S); ey=wrap(y-cy); ep=p-cp; c=lambda v:int(max(-80,min(80,v))); return ((c(-ey*g)&255)<<16)|((c(-ep*g)&255)<<24),ey,ep
def cb(e):
    if e.f==2: e.load(a['load']); return
    if e.f<4: return
    f=e.f+F0; S=snap(e); E=S['eye']; b=e.w(M+8); mt=e.w(b)+e.rf(M); cp=e.rf(M+4); v=0; n=st['n']; R1=a['r1']
    ms=[(p['id'],p['P'],RD[p['ud'][32]],p['t'],p['obj']) for p in S['p'] if p['id'] in(50,51) and not p['flags']&1 and p['ud'][32] in RD]
    pk=[p for p in S['p'] if p['id']==25 and p['P'][0]>0]
    if a['fs']<=f<a['fs']+3: v|=0x200
    zoom=0
    if n==0 and f>=R1-a.get('zl',25): zoom=1
    elif n==1:
        k=f-st['last']
        if k<6: zoom=1
        else:
            hit=pk and pk[0]['ud'][32]==0x801161d0; cu=R1+a['cu']
            if hit and not st.get('hit'): st['hit']=f; print('pikachu hit',f)
            if f<cu-2 and k>=18 and pk and not st.get('hit'):
                q=T.solve(S,[pk[0]['P'][0],pk[0]['P'][1]+a.get('ph',30),pk[0]['P'][2]])
                if q: w,ey,ep=T.track(S,*q); v|=w; (abs(ey)<.03 and abs(ep)<.04 and f-(st['B'] or 0)>a.get('bg',22)) and (st.update(B=f),print('throw',f))
            if st['B'] and f-st['B']<3: v|=0x40
            if cu<=f<cu+3: v|=0x800; v&=0xffff
            if f>=cu+15: zoom=1
    elif 2<=n<=4: zoom=1
    elif n==5:
        k=f-st['last']
        if k<6: zoom=1
        z0=a['shot']-a.get('c1',109); z2=z0+a.get('sep',18); u0=st['last']+a.get('uo',18)
        if u0<=f<u0+3 or z2<=f<z2+3: v|=0x800
        if z0<=f<z0+3: v|=0x100
        if f>=z2+22: v|=0x20
        if f>=z2+28 and f<a['shot']:
            y=math.atan2(1137-E[0],1462.78-E[2])-.0072+a.get('ty',0); cy,cpi=B.view(S); ey=wrap(y-cy)-.00876*a.get('dr',0); ep=-.0069+a.get('tp',0)-cpi
            q=lambda u:(lambda i:0 if i==0 else (i if abs(i)>=6 else int(math.copysign(12,i))))(int(round(max(-80,min(80,u))))); v|=((q(-ey/6.25e-4)&255)<<16)|((q(-ep/3.75e-4)&255)<<24)
        if a['shot']<=f<a['shot']+2: v|=0x80
        if f==a['shot']-20: st['ph']=e.rd(PH,60*0x3a0)
    if zoom:
        v|=0x20
        if ms:
            t=min(ms,key=lambda d:math.hypot(d[1][0]-E[0],d[1][2]-E[2])); h=(5 if t[0]==50 else 60)+a.get('dh',0); ya,pa=ang(E,t[1],h); w,ey,ep=steer(S,ya+a.get('jy',0),pa); v|=w
            foc,fo=e.w(0x803AE768),e.w(0x803AE76C)
            if foc and fo in [m[4] for m in ms if m[2]!='unb'] and f-st['last']>110 and (n>0 or f>=R1-2): v|=0x80; st.update(n=n+1,last=f); print('SHOT',n+1,f,t[0],t[2],round(t[3],1),round(mt,4),round(cp,3),flush=True)
    if n<5 and f-max(st['last'],R1)>200: print('LOST at',n,f,round(mt,3),[m[:4] for m in ms]); e.stop()
    e.btn.value=v; INP[f]=v
    L.append((f,mt,cp,B.view(S)[0],E,[(round(p['P'][0]),round(p['P'][2]),hex(p['ud'][32])) for p in pk]))
    for s in a.get('save',[]):
        if s[0]==f: e.save(s[1])
    if n==5 and f==a['shot']: print('AT SHOT',f,round(mt,5),round(cp,4),[round(x,4) for x in B.view(S)],[(m[2],round(m[3],2)) for m in ms],'pika',L[-1][5])
    if f>=a['shot']+12:
        w=e.rd(PH,60*0x3a0); ch=[i for i in range(60) if w[i*0x3a0:(i+1)*0x3a0]!=st['ph'][i*0x3a0:(i+1)*0x3a0]] if 'ph' in st else []
        pickle.dump((INP,w[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0] if ch else None,L),open('/tmp/w/nb_%s.p'%tag,'wb')); e.stop()
    if time.time()-st['t0']>a.get('tmax',108): print('time',f); e.stop()
e.run(cb)
