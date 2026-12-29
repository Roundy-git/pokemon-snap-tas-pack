# 5 apples, with a choice of early view (E) and a C_Left between apples 3 and 4
from ph import *; from shm import plan
BP=dict(E='R',Ek=52,Rk=136,k2=137,a2=(-.076,.1276),kM=183,aM=(-.03,-.03),CL=1,k3=230,a3=(.98,-.142),k4=278,a4=(.5715,-.2144),r3=2,ya=.46,KA=(314,316,318),pic=1,L3=0,C2=0,r2=0)
def go(d,tag,p):
    p=dict(BP,**p); d.load('S0'); d.sx=d.sy=0; d.ev=[]; w=lambda k,b='':[d.step(b,0,0) for _ in range(max(0,k-d.k))]; am=[]; la=[]
    def to(k,a,b=''):
        while d.k<k: d.steer(a[0],a[1],b,mx=78,sl=30,gain=900)
    def thr(): am.append((d.k,round(d.aim[0],3),round(d.aim[1],3))); la.append((d.k,round(d.c['lat'],2),round(d.c['p'],3))); d.step('A',0,0); d.step('A',0,0)
    for i in range(7): d.step('',0,60)
    thr()
    if p['E'] in 'RL':
        o={'R':'C_Right','L':'C_Left'}; f=o[p['E']]; g=o['L' if p['E']=='R' else 'R']
        for i in range(3): d.step(f+' R',0,0)
        w(p['Ek'],'R')
        for i in range(3): d.step(g+' R',0,0)
    w(100,'R')
    by=.84
    while d.k<p['k2']:
        u=[v for v in d.P if v['o']&0xfffff==0x8d30]; by=math.atan2(u[0]['x']-d.E[0],u[0]['z']-d.E[2]) if u else by; d.steer(by+p['a2'][0],p['a2'][1],'R' if d.k<p['Rk'] else '',mx=60,sl=10,gain=300)
    thr()
    if p['C2']:
        for i in range(3): d.step('C_Right R' if p['r2'] else 'C_Right',0,0)
        w(min(p['k2']+18,p['k2']+2+p['r2']),'R'); w(p['k2']+18)
    to(min(p['kM'],p['k2']+2+p['r2']),p['aM'],'R'); to(p['kM'],p['aM']); thr()
    if p['CL']:
        for i in range(3): d.step('C_Left',0,0)
        w(p['kM']+19)
    to(p['k3'],p['a3']); thr(); w(p['k3']+2+p['r3'],'R')
    if p['L3']:
        for i in range(3): d.step('C_Left',0,0)
        w(d.k+15); w(d.k+p['L3']-1)
        for i in range(3): d.step('C_Right',0,0)
        w(d.k+15)
    to(p['k4'],p['a4']); thr(); d.save('F5'+tag); e0=list(d.ev); R=[]; ev=None; ks=d.k
    for kA in (p['KA'] if p['pic'] else p['KA'][1:2]):
        d.load('F5'+tag); d.sx=d.sy=0; d.ev=list(e0)
        while d.k<kA-17: d.steer(p['ya'],-.03,'',mx=75,sl=12,gain=420)
        while d.k<kA: d.step('Z',0,0)
        if ev is None: ev=list(d.ev); s=snap(d); la.append((d.k,round(d.c['lat'],2),round(s['p'],4)))
        if not p['pic']: break
        d.step('Z A',0,0); d.step('Z A',0,0)
        for i in range(6): d.step('Z',0,0)
        R.append((kA,p['ya'],bytes(d.e.rd(0x800B0598,0x3a0))))
    g=lambda o,lo=235:[e[0] for e in ev if e[1]&0xfffff==o and e[2]=='3810' and e[0]>lo]
    return dict(p=p,am=am,la=la,M=g(0x6030),R=g(0xba30),L=g(0x8d30,50),hit=[e[0] for e in ev if e[1]&0xfffff==0x8d30 and e[2]=='53e0'],ks=ks,ev=ev,s=s,rec=R)
def show(q,r): print(q,'\n   aims',r['am'],'hit',r['hit'],'M',r['M'],'R',r['R'],'L',r['L'],'\n   (step,side,p)',r['la'],flush=True)
if __name__=='__main__':
    tag=sys.argv[1]; d=D('f5'+tag,'S0',secs=112); T=time.time(); W=[]
    for p in eval(sys.argv[2]):
        if time.time()-T>64: print('skip',p); continue
        r=go(d,tag,p); pickle.dump(list(d.inp),open('base_%s%d.k'%(tag,len(W)),'wb')); W.append((dict(p) and {str(p):0},r['ks'],r['ev'],r['s'],r['rec'])); pickle.dump(W,open('shm_f%s.p'%tag,'wb')); show(p,r)
    d.e.close()
