# play Tunnel: photograph Digletts/Dugtrios in order. args json: tag, load, dash:[[from_mt,to_mt]], end
import json
from bot import *; import shutil
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); B=Bot(e); T=T2(e);  M=0x80366BA4; Zb,Ab,Rb=0x20,0x80,0x1000
RD={0x80166b50:'rise',0x80165250:'look',0x80165f90:'turn',0x80162960:'rise',0x80161d70:'look',0x80162570:'turn',0x80167220:'unb',0x80162eb0:'unb',0x80165b30:'bur',0x801622f0:'bur'}
L=[]; st=dict(shot={},t0=time.time(),last=-99,zf=0,cb=-99); os.makedirs('/tmp/w/sh',exist_ok=True)
DYA=0
def ang(E,P): return math.atan2(P[0]-E[0],P[2]-E[2]),math.atan2(P[1]+DYA-E[1],math.hypot(P[0]-E[0],P[2]-E[2]))
I=pickle.load(open('/tmp/w/i4900t.p','rb')); INP={}; PH=0x800B0598
def cb(e):
    if e.f>=964:
        e.btn.value=I.get(e.f,0); INP[e.f]=e.btn.value; cap(e)
        if e.f==1040: st['ph']=e.rd(PH,60*0x3a0)
        if e.f==1140: S=snap(e); print(S['eye'],B.view(S),[(x['id'],round(x['t'],2)) for x in S['p'] if x['id']==51][:1])
        if e.f==1154: print('seed now',hex(e.w(0x80040F40)))
        if e.f>=1155:
            n=e.rd(PH,60*0x3a0); ch=[i for i in range(60) if n[i*0x3a0:(i+1)*0x3a0]!=st['ph'][i*0x3a0:(i+1)*0x3a0]]; pickle.dump((INP,n[ch[-1]*0x3a0:(ch[-1]+1)*0x3a0]),open('/tmp/w/final_%s.p'%tag,'wb')); e.stop()
        return
    cb0(e)
    if a.get('seed') and e.f==8: e.ww(0x80040F40,a['seed'])
    if e.f==963: e.btn.value=0
    INP[e.f]=e.btn.value; cap(e)
def cap(e):
    if a.get('mov') and e.f>=a['mov']: e.shot('/tmp/w/mov/'+tag+'_%05d.jpg'%e.f)
def cb0(e):
    if e.f==2: e.load(a['load'])
    if e.f<6: return
    b=e.w(M+8); k=e.w(b) if b>>24==0x80 else -1; mt=k+e.rf(M); cp=e.rf(M+4); S=snap(e); E=S['eye']; v=0
    D=[(p['id'],p['P'],p['Y'],RD.get(p['ud'][32],hex(p['ud'][32])),round(p['t'],2),p['flags'],p['obj'],p['ud']) for p in S['p'] if p['id'] in(50,51)]
    for f,t in a.get('dash',[]): 
        if f<=mt<t: v|=Rb
    act=[d for d in D if not d[5]&1 and d[3] in('unb','rise','look','turn')]
    zoom=e.w(0x80382C30) and e.w(0x80382C4C) is not None; di=e.w(0x80382C30-0)*0
    tgt=None
    if act and mt<a.get('stopmt',9): tgt=min(act,key=lambda d:math.hypot(d[1][0]-E[0],d[1][2]-E[2]))
    if tgt and mt>a.get('go',2.98):
        globals().__setitem__("DYA",(a.get("d1",5) if mt<3.05 else 5) if tgt[0]==50 else a.get("dya",60)); yaw,pit=ang(E,tgt[1]); cy,cp_=B.view(S); ey=wrap(yaw-cy); ep=pit-cp_
        if abs(ey)>.9 and st['zf']==0 and e.f-st['cb']>25: v|=(0x200 if ey>0 else 0x100); st['cb']=e.f
        elif e.f-st['cb']>=12 or st['zf']:
            if abs(ey)<.5 or st['zf']: v|=Zb; st['zf']+=1
            g=1500 if st['zf']>14 else 170; x=int(max(-80,min(80,-ey*g))); y=int(max(-80,min(80,-ep*g))); v|=((x&255)<<16)|((y&255)<<24)
        if st['zf']>14 and not a.get('fs') and (tgt[3] in('look','turn') or tgt[3]=='rise' and (tgt[0]==50 or tgt[4]>14)) and abs(ey)<.03 and abs(ep)<.05 and e.f-st['last']>45 and e.f-st['last']>100:
            if e.w(0x80000000)is not None: v|=Ab; st['last']=e.f; st['shot'][(tgt[6],tgt[0])]=st['shot'].get((tgt[6],tgt[0]),0)+1; print('shot',e.f,hex(tgt[6])[-5:],[round(x) for x in tgt[1]],'focus',e.rd(0x80000000,0).hex(),round(mt,4),round(cp,3),tgt[0],tgt[3],tgt[4],flush=True)
    else: st['zf']=0
    pk=[p for p in S['p'] if p['id']==25 and p['P'][0]>0]
    if len(st['shot'])>=2 and not st.get('done') and pk and e.f>st['last']+a.get('w',6):
        # throw at Pikachu: no zoom, no camera button, aim, then B
        st['th']=st.get('th',0)+1; v=(Rb if v&Rb else 0); P=pk[0]['P']; q=T.solve(S,[P[0],P[1]+a.get('ph',30),P[2]])
        if q and st['th']>8:
            w_,ey,ep=T.track(S,*q); v|=w_
            if abs(ey)<.02 and abs(ep)<.03 and not st.get('B'): st['B']=e.f; print('throw',e.f,P,q,ey,ep)
        if st.get('B') and e.f<st['B']+3: v|=0x40
        if st.get('B') and e.f>=st['B']+3 or st['th']>70: st['done']=1; st['zf']=0; st['cb']=e.f-13
    if st.get('B') and e.f<st['B']+60 and e.f%3==0: print(e.f,[(round(p['P'][0]),round(p['P'][2]),hex(p['ud'][32])) for p in pk],items(e)[-2:])
    foc=e.w(0x803AE768); fo=e.w(0x803AE76C)
    if a.get('fs'):
        v&=~Ab
        if foc and st['zf']>5 and tgt and fo==tgt[6] and tgt[3] in('rise','look','turn') and e.f-st['last']>45 and e.f-st['last']>a.get('gap',100):
            v|=Ab; st['last']=e.f; st['shot'][(tgt[6],e.f)]=1; print('SHOT',e.f,tgt[0],tgt[3],tgt[4],hex(tgt[6])[-5:],round(mt,4),round(cp,3))
    if a.get('dbg') and a['dbg'][0]<=e.f<=a['dbg'][1]: print(e.f,'foc',foc,hex(fo)[-5:],'zf',st['zf'],[round(x) for x in E],tgt and (tgt[1],tgt[3:5]),tgt and [round(x,3) for x in (ang(E,tgt[1])[0]-B.view(S)[0],ang(E,tgt[1])[1]-B.view(S)[1])])
    e.btn.value=v; L.append((e.f,[(p['P'],p['Y'],hex(p['ud'][32]),round(p['t'],1)) for p in S['p'] if p['id']==25],mt,cp,E,[(d[0],d[3],d[4],d[5]&1,d[6]) for d in D]))
    if a.get('sv') and len(st['shot'])==5 and e.f==st['last']+6: e.save(tag+'_s5.st'); print('saved',e.f)
    if str(e.f) in a.get('savef',{}): e.save(a['savef'][str(e.f)])
    if a.get('every') and e.f%a['every']==0: e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    for q in a.get('savemt',[]):
        if mt>=q[0] and not q[-1]=='x': e.save(q[1]); print('save',q,e.f); q.append('x')
    if len(L)>2 and int(L[-1][2]*20)!=int(L[-2][2]*20): print(e.f,round(mt,3),round(cp,2),[(d[0],d[3],d[4]) for d in D if not d[5]&1],flush=True)
    if e.f>=a['end'] or time.time()-st['t0']>a.get('tmax',90) or mt>a.get('endmt',4.4): e.stop()
e.run(cb); pickle.dump(L,open(f'/tmp/w/{tag}.rl','wb'))
