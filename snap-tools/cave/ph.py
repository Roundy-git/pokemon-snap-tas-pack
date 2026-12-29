import sys,json,time,shutil,math; from emu import *; from c2 import pokes; from bot import Bot
a=json.loads(sys.argv[1]); e=Emu('/tmp/w/snap.z64',a['tag']); shutil.copy('/tmp/w/cv24.st',e.R+'state/'); B=Bot(e); t0=time.time(); g=[None]; n=[0]; L=[-99]; O=[None]
def cb(e):
    if e.f==2: e.load('cv24.st')
    if e.f<8: return
    c=e.w(0x80382C30); S=dict(eye=[e.rf(c+0x3c+4*i) for i in range(3)],at=[e.rf(c+0x48+4*i) for i in range(3)])
    b=0; fl=e.w(0x8033E138)
    if g[0]!=fl: print('FLAGS',hex(fl),'f',e.f,'A presses so far',n[0]); g[0]=fl; 
    if fl and n[0]: e.shot('/tmp/w/sh/'+a['tag']+'.png'); e.stop()
    q=[p for p in pokes(e) if p['id']==41 and p['ud'][34]==a['beh']]
    if q:
        P=q[0]['P']; d=[P[i]-S['eye'][i] for i in range(3)]; V=[P[i]-O[0][i] for i in range(3)] if O[0] else [0]*3; O[0]=P; V=V if math.hypot(*V)<200 else [0]*3; d=[d[i]+a.get('lead',4)*V[i] for i in range(3)]; d[1]+=a.get('dy',0); h=math.hypot(d[0],d[2])
        b,ey,ep=B.aim(S,math.atan2(d[0],d[2]),math.atan2(d[1],h),a.get('gain',120))
        if e.f>20: b|=0x20
        er=math.hypot(ey*math.cos(ep),ep); lim=max(.03,60/h)
        if e.f>40 and er<lim and e.f-L[0]>6: L[0]=e.f; n[0]+=1; L.append(e.f); print('shot',e.f,'err',round(er,3),'dist',round(h))
        if e.f-L[0]<3: b|=0x80
    e.btn.value=b
    if len(L)>1 and e.f==L[-1]+1 and a.get('pics'): e.shot(f"/tmp/w/sh/{a['tag']}_s{e.f:04d}.png")
    if e.f%150==0 and a.get('v'): e.shot(f"/tmp/w/sh/{a['tag']}_{e.f}.png")
    if time.time()-t0>50 or e.f>900: print('timeout',e.f,n); e.stop()
e.run(cb)
