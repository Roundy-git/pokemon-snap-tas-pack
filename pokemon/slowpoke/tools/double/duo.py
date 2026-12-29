# both Slowpokes in one ride. usage: duo.py tag src order seed secs [start stage]
from snipe import *
import random,traceback
tag,src,order,seed,secs=sys.argv[1:6]; random.seed(int(seed)); K=order.count('2'); t00=time.time()
A1=[(4430,-4380,3405),(4930,-4650,3600),(5440,-4680,3780),(5880,-4560,4150)]
b=SB(tag,src+'.State',secs=int(secs)); b.old=[]; b.press('C_Left'); b.wait(16)
def save(n,**k): b.save(n); L=dict(log=list(b.e.log),**k); pickle.dump(L,open('/srv/bz/s/%s.pk'%n,'wb')); return L
def load(n): L=pickle.load(open('/srv/bz/s/%s.pk'%n,'rb')); b.load(n+'.State',L['log']); return L
resume=sys.argv[6] if len(sys.argv)>6 else None
s=b.st(); D=dict(face='1',S=(5631.6,-2260.9,b.slow(s,(5631,-2261))['yaw']),tend=0,old=[],i1=0,p2=(5631.6,-2260.9),p1=(4138,-4154),tA=0,cards=[])
if resume: D=load(resume)['D']
save('%s_s0'%tag,D=D)
for k,o in enumerate(order):
    base='%s_s%d'%(tag,k); best=None
    if o=='2':
        R=[]
        for kk in ([K] if K<5 else [K]): R+=plans(D['S'],kk,M=5000,seed=random.randint(1,99)); R=R or [(9,9.,[(5492.,-1900.)])]; good=[r for r in R if r[1]<.8] or R[-1:]; pl=min(good,key=lambda r:(r[0]*.1+r[1] if r[1]<.8 else 99,r[1])); tgt=pl[2][0]; want,cr=mwalk(D['S'],tgt); print('stage',k,'S2, left',K,'plan',pl[0],pl[1],'target',tgt,'d',round(D['S'][0]-SH(D['S'][1]),2),flush=True)
    else: tgt=A1[D['i1']]; print('stage',k,'S1 target',tgt,flush=True)
    fl=45; co=[0,0]
    for t in range(10 if o=='2' else 3):
        load(base); s=b.st()
        if D['face']!=o: b.press('C_Right' if o=='2' else 'C_Left'); b.wait(15)
        b.wait(random.randint(0,3)); n0=[a for a,_ in items(b.e)]; b.old=[]
        G=s['G']; fl=math.hypot(G[0]-tgt[0],G[2]-tgt[1])/22-2
        mt=max(D['tA']+46,(D['tend']+3-fl) if o=='2' else tgt[2])
        while mt-s['T']>95:
            b.press('C_Left'); b.wait(16); b.press('C_Right'); b.wait(16); s=b.st()
        used=list(co); ok,er,s=snipe(b,(tgt[0]+co[0],tgt[1]+co[1]),minT=mt,ld=random.choice((9,12,15,20)),nmax=200+max(0,int(mt-s['T'])),**({} if o=='2' else dict(tolx=9,toly=16)))
        if not ok: print('   miss',t,[round(v,1) for v in er]); continue
        n0=[a for a,_ in items(b.e)]; b.press('A'); L=save('%s_try'%tag); land,tl,ob=b.water(n0,nmax=180)
        if land is None: print('   no landing'); continue
        if o=='1':
            sc=math.hypot(land[0]-tgt[0]-0,land[1]-tgt[1])*.05+(s['T']-mt)*.1; dt=0
            print('   try',t,'T',s['T'],'m',round(s['m'],3),'rest',[round(v) for v in land],flush=True)
        else:
            fl=tl-s['T']; inw0=land[0]<SH(land[1])-.2; hit=land if inw0 else (b.imp or land)
            co=[used[0]+tgt[0]-hit[0],used[1]+tgt[1]-hit[1]] if math.hypot(tgt[0]-hit[0],tgt[1]-hit[1])<150 else [0,0]
            print('      hit',[round(q,1) for q in hit],'corr',[round(q,1) for q in co])
            if tl<D['tend']+1: print('   early',tl,D['tend']); D['tend']+=2; continue
            Sm,cm=mwalk(D['S'],land); dm=Sm[0]-SH(Sm[1]); inw=land[0]<SH(land[1])-.2
            if K>1:
                if cm is not None and cm>.85: v=99
                elif cm is not None: v=cm-1
                else:
                    P2=plans(Sm,K-1,M=5000); v=min(max(r[1],0)+(r[0]*0) for r in P2) if P2 else Sm[0]-SH(Sm[1])+1
                    v=v if v>.8 else .1*v
            else: v=99 if cm is None else max(0,cm)
            sc=(0 if inw else 200)+v+max(0,s['T']-mt)*.004
            print('   try',t,'T',s['T'],'m',round(s['m'],3),'land',[round(land[0]-tgt[0],1),round(land[1]-tgt[1],1)],'model d',round(dm,2),'cross',cm and round(cm,2),'best after',round(v,2),'score',round(sc,2),flush=True)
        if best is None or sc<best[0]: best=(sc,land,tl,L,s['T']); [os.system('cp %s_try.%s %s_best.%s'%(q+tag,x,q+tag,x)) for q,x in(('/srv/bz/w/','State'),('/srv/bz/s/','pk'))]
        if o=='2' and v<.3 and s['T']-mt<25 or o=='1' and sc<11: break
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
        if RIM(*D['S'][:2])<2: print('CROSSED'); D['done']=1
    else:
        b.wait(170); s=b.st(); p=b.slow(s,D['p1']); D['p1']=(p['x'],p['z']); print('  S1 170 later',[round(v) for v in D['p1']],hex(p['k'])[-5:],flush=True); load('%s_s%d'%(tag,k+1))
    save('%s_s%d'%(tag,k+1),D=D)
b.e.close()
