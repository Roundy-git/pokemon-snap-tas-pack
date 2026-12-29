from ride import *
import numpy as np
S0='/srv/bz/w/k_T20.State'
def base(e):
    """winning approach: replay recorded inputs from n900, save at T~20"""
    O=[o for w in(0,1,2) for o in pickle.load(open('/tmp/w/bz/tr2_%d.p'%w,'rb')) if o[0]==(0.8,1930,1.6,0.97)][0]
    e.load('/srv/bz/w/n900_1998.State'); k=next(i for i,s in enumerate(O[1]) if s['ls']>=2264); n0=e.n
    for b,x,y in O[2][:k]: e.step(b,x,y)
    e.save(S0); s=st(e); print('state',s['ls'],s['k']+s['p'],s['c'],e.n-n0); pickle.dump((O[2][:k],s['ls']),open('/tmp/w/bz/base.p','wb'))
def shoot(e,yaw,pit,Tph,mz=1.60,shot=None,Ki=.05,lim=55,rec=None,off=0,after=14,K=300):
    e.load(S0); n0=e.n; sk=Stick(2.0,lim); z=False; ix=iy=0.; L=[]; ph0=e.rd(PH,0x3a0*4); done=None
    for i in range(400):
        s=st(e); m=s['k']+s['p']; s['m']=m; T=s['ls']-2244; L.append(s); z=z or m>=mz; b=''
        if z:
            ey=wrap(yaw-s['yaw']); ep=pit-s['pit']
            if abs(ey)<.06: ix=max(-40,min(40,ix-ey*K*Ki))
            if abs(ep)<.06: iy=max(-40,min(40,iy+ep*K*Ki))
            wx=-ey*K+ix; wy=ep*K+iy; b='Z'
        else: wx=-h(wrap(tang(m)-s['yaw']),70,.02); wy=0
        x,y=sk.go(wx,wy); x=0 if abs(x)<7 else x; y=0 if abs(y)<7 else y
        if done is None and T>=Tph+off: done=i
        if done is not None and i<done+4: b+=' A'
        if T>=150: s['P']=poks(e,(14,101,125))
        if shot and done==i: e.shot(shot+'_a.png')
        e.step(b.strip(),x,y)
        if done is not None and i>=done+after: break
    p=e.rd(PH,0x3a0*4); new=[p[j*0x3a0:(j+1)*0x3a0] for j in range(4) if p[j*0x3a0:(j+1)*0x3a0]!=ph0[j*0x3a0:(j+1)*0x3a0]]
    return L,new,e.log[n0:]
