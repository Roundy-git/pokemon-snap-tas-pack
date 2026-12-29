from ch import *
import subprocess,re
sys.path.insert(0,'/tmp/w'); from lup import walk as mwalk,SH
RIM=lambda x,z:math.hypot(x-E2[0],z-E2[2])-474.34
def plans(S,K,M=6000,seed=1):
    o=subprocess.run(['/tmp/w/beam2','57','0.5',str(K),str(M),str(seed),*map(str,S)],capture_output=True,text=True).stdout; r=[]
    for l in o.splitlines():
        a=re.match(r'(\d+) apples: crosses ([-\d.]+) \| last apple \(([-\d.]+),([-\d.]+)\)(.*)',l); q=[(float(a[3]),float(a[4]))]
        for t in re.findall(r'by \(([-\d.]+),([-\d.]+)\)',a[5]): q.insert(0,(float(t[0]),float(t[1])))
        r.append((int(a[1]),float(a[2]),q))
    return r
class SB(Bot):
    def s2(b,s=None):
        s=s or b.st(); p=b.slow(s,b.last); b.last=(p['x'],p['z']); return p
    def fine(b,T,tol=.0035,nmax=140,minT=0):
        """aim, let the stick settle to zero, recheck"""
        for i in range(nmax):
            s=b.st(); w=solve(b.e,s,T); cy,cp=cur(b.e,s['E']); up=w[1] if w[1] is not None else .75; ey,ep=wrap(w[0]-cy),up-cp
            if abs(ey)<tol and abs(ep)<tol and b.x==0 and b.y==0 and s['T']>=minT: return True
            f=lambda e,g,on: 0 if abs(e)<on else max(-60,min(60,e*g))+math.copysign(8,e)
            wx,wy=f(-ey,130,tol*.7),f(ep,130,tol*.7)
            if abs(ey)<.03 and wx==0: b.x=0 if abs(b.x)<14 else b.x
            if abs(ep)<.03 and wy==0: b.y=0 if abs(b.y)<14 else b.y
            b.step('',wx,wy)
        return False
    def water(b,n0,nmax=110):
        """run until a new apple is in the water/at rest; returns landing (x,z), tick"""
        known=set(n0); prev={}; hy={}; b.imp=None
        for i in range(nmax):
            b.step(); s=b.st(); 
            for o,P in items(b.e):
                q=(P[0]+s['W'][0],P[2]+s['W'][2])
                if o not in known:
                    h=hy.setdefault(o,[]); h.append((P[1]+s['W'][1],q))
                    if b.imp is None and len(h)>3 and h[-3][0]>h[-2][0]+1 and (h[-1][0]>=h[-2][0]+.5): b.imp=h[-2][1]
                if o in known or any(math.hypot(q[0]-a[0],q[1]-a[1])<1.5 for a in b.old): continue
                c=prev[o][1]+1 if o in prev and math.hypot(q[0]-prev[o][0][0],q[1]-prev[o][0][1])<.01 else 0
                if c>=5: return q,s['T']-3,o
                prev[o]=(q,c)
        return None,None,None
def go(b,tag,K,cool=46,tend=0,maxtry=14,log=print,stop=.85):
    """leads S2 with water apples. bot must be loaded; state right after last throw"""
    b.old=getattr(b,'old',[]); base='sb_%s'%tag; b.save(base+'_0'); s=b.st(); p=b.s2(s); S=(p['x'],p['z'],p['yaw']); tthrow=tend; k=0; fl=45
    while K>0:
        R=[r for r in plans(S,K)]; good=[r for r in R if r[1]<stop] or R[-1:]; pl=min(good,key=lambda r:(r[0] if r[1]<stop else 99,r[1])); tgt=pl[2][0]; want,cr=mwalk(S,tgt); log('stage',k,'left',K,'plan',pl[0],'cross',pl[1],'target',tgt,'S',[round(v,2) for v in S],'d',round(S[0]-SH(S[1]),2),flush=True)
        corr=[0,0]; best=None; mt=tthrow
        for t in range(maxtry):
            L=pickle.load(open('/srv/bz/s/%s_%d.log'%(base,k),'rb')); b.load('%s_%d.State'%(base,k),L[0]); b.x,b.y=L[1],L[2]; n0=[o for o,_ in items(b.e)]
            ok=b.fine((tgt[0]+corr[0],0,tgt[1]+corr[1]),minT=mt+(t%3)); s=b.st(); T0=s['T']; b.press('A'); b.save('sb_%s_try'%tag); log2=(list(b.e.log),b.x,b.y)
            land,tl,o=b.water(n0)
            if land is None: log('  no landing',ok); corr=[random.uniform(-20,20),random.uniform(-20,20)]; continue
            if tl<tend+1: mt+=tend+2-tl; log('  too early',tl,tend); continue
            fl=tl-T0; Sm,cm=mwalk(S,land); dm=Sm[0]-SH(Sm[1]); err=(land[0]-tgt[0],land[1]-tgt[1])
            # value: best crossing still possible with what is left, judged by the model
            if cm is not None: v=abs(cm-.4) if cm<.85 else 5+cm
            else: v=None
            inw=land[0]<SH(land[1])-.2
            sc=(0 if inw else 50)+(v if v is not None else (dm-(want[0]-SH(want[1])))+abs(Sm[1]-want[1])*.03+ (9 if cr is not None else 0))
            log('   try',t,ok,'m',round(s['m'],3),'land',[round(q,2) for q in land],'err',[round(q,1) for q in err],'t',tl,'model S',[round(q,2) for q in Sm[:2]],'d',round(dm,2),'cross',cm and round(cm,2),'score',round(sc,2),flush=True)
            if best is None or sc<best[0]: best=(sc,log2,tl,land); os.system('cp /srv/bz/w/sb_%s_try.State /srv/bz/w/sb_%s_best.State'%(tag,tag))
            if (cr is None and sc<.35+.04*dm) or (cr is not None and v is not None and v<.35): break
            corr=[corr[0]-err[0]*.8,corr[1]-err[1]*.8] if inw or abs(err[0])<60 else [corr[0]-err[0]*.8-2,corr[1]-err[1]*.8]
        if best is None: log('stage failed'); return None
        sc,lg,tl,land=best; k+=1; b.old.append(land); os.system('mv /srv/bz/w/sb_%s_best.State /srv/bz/w/%s_%d.State'%(tag,base,k)); pickle.dump(lg,open('/srv/bz/s/%s_%d.log'%(base,k),'wb')); T_th=None
        b.load('%s_%d.State'%(base,k),lg[0]); b.x,b.y=lg[1],lg[2]; T_th=b.st()['T']
        # watch where Slowpoke really stops
        moved=False; tr=[]
        for i in range(260):
            b.step(); s=b.st(); 
            if s['T']<tl+3: continue
            p=b.s2(s); tr.append((s['T'],round(p['x'],2),round(p['z'],1),hex(p['k'])[-5:]))
            if p['k'] in(0x80186880,0x801870c0): moved=True
            if moved and p['k'] in(0x80188e10,0x80189a90): break
            if p['k'] in(0x8018df00,): break
            if RIM(p['x'],p['z'])<0 and i>200: break
        S=(p['x'],p['z'],p['yaw']); tend=s['T']; K-=1; tthrow=T_th+cool-3
        log('  REAL stage',k,'S',[round(v,2) for v in S],'d',round(S[0]-SH(S[1]),2),'rim',round(RIM(*S[:2]),1),'end T',tend,'m',round(s['m'],3),hex(p['k'])[-5:],flush=True)
        if RIM(*S[:2])<2: log('CROSSED d',round(S[0]-SH(S[1]),2),tr[-1]); b.save(base+'_cross'); return S
    return S
if __name__=='__main__':
    tag,src=sys.argv[1:3]; L=pickle.load(open('/srv/bz/s/%s.log'%src,'rb')); b=SB(tag,src+'.State',L[0],secs=1500); b.last=(5631.6,-2260.9); go(b,tag,int(sys.argv[3])); b.e.close()
