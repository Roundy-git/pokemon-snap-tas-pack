# both Slowpokes in one ride. usage: duo.py tag src order seed secs [start stage]
from snipe import *
import random,traceback,numpy as np
tag,src,order,seed,secs=sys.argv[1:6]; random.seed(int(seed)); TC=int(__import__('os').environ['TC']); K=int(order); t00=time.time()
A1=[(4430,-4380,3405),(4930,-4650,3600),(5440,-4680,3780),(5880,-4560,4150),(0,0,0),(5785,-4585,int(sys.argv[7]))]
b=SB(tag,src+'.State',secs=int(secs)); b.old=[]; b.press('C_Left'); b.wait(16)
def save(n,**k): b.save(n); L=dict(log=list(b.e.log),**k); pickle.dump(L,open('/srv/bz/s/%s.pk'%n,'wb')); return L
def load(n): L=pickle.load(open('/srv/bz/s/%s.pk'%n,'rb')); b.load(n+'.State',L['log']); return L
resume=sys.argv[6] if len(sys.argv)>6 else None
s=b.st(); D=dict(face='1',S=(5631.6,-2260.9,b.slow(s,(5631,-2261))['yaw']),tend=0,old=[],i1=0,p2=(5631.6,-2260.9),p1=(4138,-4154),tA=0,cards=[])
if resume: D=load(resume)['D']
save('%s_s%d'%(tag,0 if len(sys.argv)<9 else 1),D=D)
done6=False; k=-1 if len(sys.argv)<9 else 0
while K>0 and k<12:
    k+=1; RR=[r for r in plans(D['S'],K,M=5000,seed=7) if r[1]<.8]; nmin=min([r[0] for r in RR],default=9); o='1' if k==0 else '2'; done6=done6 or o=='1'
    base='%s_s%d'%(tag,k); best=None
    if o=='2':
        R=[]
        for kk in ([K] if K<5 else [K]): R+=plans(D['S'],kk,M=5000,seed=random.randint(1,99)); R=R or [(1,.68,[(5489.75,-1800.)])]; good=[r for r in R if r[1]<.8] or R[-1:]; pl=min(good,key=lambda r:(r[0]*(.1 if D['S'][0]-SH(D['S'][1])>1.05 else 1)+r[1] if r[1]<.8 else 99,r[1])); tgt=pl[2][0]; want,cr=mwalk(D['S'],tgt); print('stage',k,'S2, left',K,'plan',pl[0],pl[1],'target',tgt,'d',round(D['S'][0]-SH(D['S'][1]),2),flush=True)
    else: tgt=A1[D['i1']]; print('stage',k,'S1 target',tgt,flush=True)
    fl=45; co=[0,0]; bi=[]; mshift=None
    for t in range((10 if pl[0]>1 else 45) if o=='2' else 9):
        load(base); s=b.st()
        if D['face']!=o: b.press('C_Right' if o=='2' else 'C_Left'); b.wait(15)
        b.wait(random.randint(0,3)); n0=[a for a,_ in items(b.e)]; b.old=[]
        if o=='2' and pl[0]==1 and mshift is None:
            wk=-RIM(*D['S'][:2])*-1/3.3+9; tc=max(D['tA']+46+22,D['tend']+3)+wk; mshift=TC-tc
            print('   crossing would be',round(tc),'wait',round(mshift))
        G=s['G']; fl=math.hypot(G[0]-tgt[0],G[2]-tgt[1])/22-2
        mt=max(D['tA']+46,(D['tend']+3-fl) if o=='2' else tgt[2])
        if mshift: mt+=mshift-12
        while mt-s['T']>(90 if not mshift else 62+random.choice((0,8,16))):
            b.press('C_Left' if o=='2' else 'C_Right',2); b.wait(15); b.press('C_Right' if o=='2' else 'C_Left',2); b.wait(15); s=b.st()
        face(b,tgt); used=list(co); ok,er,s=snipe(b,(tgt[0]+co[0],tgt[1]+co[1]),minT=mt,ld=random.choice((9,12,15,20)),nmax=(200 if not mshift else 38)+max(0,int(mt-s['T'])),**({} if o=='2' else dict(tolx=9,toly=16)))
        if not ok: print('   miss',t,[round(v,1) for v in er]); continue
        n0=[a for a,_ in items(b.e)]; b.press('A'); L=save('%s_try'%tag); land,tl,ob=b.water(n0,nmax=180)
        if land is None: print('   no landing'); continue
        if o=='1':
            p1=D['p1']; h=None
            for i in range(300):
                b.step()
                if i%4==0:
                    q=b.slow(b.st(),p1)
                    if q and q['z']<-3500:
                        if math.hypot(q['x']-p1[0],q['z']-p1[1])>3: h=math.atan2(q['x']-p1[0],q['z']-p1[1])%(2*math.pi)
                        p1=(q['x'],q['z'])
            sc=math.hypot(p1[0]-5828,(p1[1]+4485)/1.8)*.1+(s['T']-mt)*.01; dt=0; P1n=p1
            if h is None or not 3.45<h<5.1: sc+=100
            print('   try',t,'T',s['T'],'m',round(s['m'],3),'rest',[round(v) for v in land],'S1 ends',[round(v) for v in p1],'heading',h and round(h,2),flush=True)
            co=[used[0]+5740-land[0],used[1]-4500-land[1]]
        else:
            fl=tl-s['T']; inw0=land[0]<SH(land[1])-.2; hit=land if inw0 else (b.imp or land)
            bi.append((hit[0]-used[0]-tgt[0],hit[1]-used[1]-tgt[1])); co=[-float(np.median([q[j] for q in bi[-7:]]))+random.uniform(-.6,.6) for j in(0,1)]
            print('      hit',[round(q,1) for q in hit],'corr',[round(q,1) for q in co])
            if tl<D['tend']+1: print('   early',tl,D['tend']); D['tend']+=2; continue
            Sm,cm=mwalk(D['S'],land); dm=Sm[0]-SH(Sm[1]); inw=land[0]<SH(land[1])-.2
            if K>1:
                if cm is not None and cm>.85: v=99
                elif cm is not None: v=cm-1
                else:
                    P2=plans(Sm,K-1,M=5000); v=min((r[1] if r[1]>.8 else .1*max(r[1],0))+.2*r[0]+(3 if r[1]>.8 else 0) for r in P2) if P2 else Sm[0]-SH(Sm[1])+5
                    if math.dist(Sm[:2],D['S'][:2])<.5: v+=.5
            else: v=99 if cm is None else max(0,cm)
            ph=0
            if mshift is not None and cm is not None: ph=(tl+(-RIM(*D['S'][:2])*-1)/3.3+9-TC); print('      phase',round(ph))
            sc=(0 if inw else 200)+v+max(0,s['T']-mt)*.004+max(0,abs(ph)-12)*.05
            print('   try',t,'T',s['T'],'m',round(s['m'],3),'land',[round(land[0]-tgt[0],1),round(land[1]-tgt[1],1)],'model d',round(dm,2),'cross',cm and round(cm,2),'best after',round(v,2),'score',round(sc,2),flush=True)
        if best is None or sc<best[0]: best=(sc,land,tl,L,s['T']); [os.system('cp %s_try.%s %s_best.%s'%(q+tag,x,q+tag,x)) for q,x in(('/srv/bz/w/','State'),('/srv/bz/s/','pk'))]
        if o=='2' and v<(.3 if K==1 else .15+.2*(pl[0]-1)) and s['T']-mt<25 or o=='1' and sc<2.2: break
    if best is None: print('FAILED stage',k); break
    sc,land,tl,L,tA=best; load('%s_best'%tag); D=dict(D); D['face']=o; D['tA']=tA; D['old']=D['old']+([land] if o=='2' else [])
    if o=='1': D['i1']+=1
    save('%s_s%d'%(tag,k+1),D=D)
    if o=='2':
        K-=1; mv=False; still=0; lp=None
        for i in range(330):
            b.step(); s=b.st(); b.last=D['p2']; p=b.slow(s,D['p2'])
            if p is None or math.hypot(p['x']-D['p2'][0],p['z']-D['p2'][1])>40: continue
            D['p2']=(p['x'],p['z'])
            if s['T']<=tl+2: continue
            if p['k'] in(0x80186880,0x801870c0): mv=True
            if RIM(p['x'],p['z'])<0: break
            if mv and p['k'] in(0x80188e10,0x80189a90): break
        D['S']=(p['x'],p['z'],p['yaw']); D['tend']=s['T']
        print('  REAL S2',[round(v,2) for v in D['S']],'d',round(p['x']-SH(p['z']),2),'rim',round(RIM(p['x'],p['z']),1),'T',s['T'],'m',round(s['m'],3),'t',round(time.time()-t00),flush=True)
        load('%s_s%d'%(tag,k+1)); 
        if RIM(*D['S'][:2])<2: print('CROSSED at',s['T'],'phase',s['T']-TC); D['done']=1; K=0
    else:
        b.wait(170); s=b.st(); p=b.slow(s,D['p1']); D['p1']=(p['x'],p['z']); print('  S1 170 later',[round(v) for v in D['p1']],hex(p['k'])[-5:],flush=True); load('%s_s%d'%(tag,k+1))
    save('%s_s%d'%(tag,k+1),D=D)
b.e.close()
